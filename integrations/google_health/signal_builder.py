"""
Build derived wellness signals from daily summaries.

Rule-based baselines and confidence — no medical inference.
"""

from __future__ import annotations

import statistics
from datetime import timedelta
from typing import Any

from core.error_handling import handle_errors
from core.logger import get_component_logger
from core.time_utilities import now_timestamp_full, parse_timestamp_full, parse_date_only
from core.config import GOOGLE_HEALTH_BASELINE_WINDOW_DAYS
from integrations.google_health.personalization_rules import apply_personalization_rules
from integrations.google_health.schemas import (
    DailySummaryModel,
    HealthSignalModel,
    SleepStagesSummaryModel,
)

logger = get_component_logger("google_health")

BASELINE_WINDOW_DAYS = GOOGLE_HEALTH_BASELINE_WINDOW_DAYS
MIN_BASELINE_DAYS_MEDIUM = 7
MIN_BASELINE_DAYS_HIGH = 14

SLEEP_LOW_HOURS = 6.0
SLEEP_HIGH_HOURS = 8.0
SLEEP_BELOW_BASELINE_RATIO = 0.90
SLEEP_ABOVE_BASELINE_RATIO = 1.10
STEPS_LOW_RATIO = 0.8
STEPS_HIGH_RATIO = 1.2
HR_ELEVATED_DELTA_BPM = 5.0
HRV_LOW_RATIO = 0.85

EFFICIENCY_LOW_PCT = 75.0
EFFICIENCY_HIGH_PCT = 90.0
RESTORATIVE_SHARE_LOW = 0.25
RESTORATIVE_SHARE_HIGH = 0.40
ACTIVE_MINUTES_LOW = 20
ACTIVE_MINUTES_HIGH = 60

_BAND_RANK = {"low": 0, "normal": 1, "high": 2}


@handle_errors("computing median", default_return=None)
def _median(values: list[float]) -> float | None:
    """Return the statistical median or None when values is empty."""
    if not values:
        return None
    return float(statistics.median(values))


@handle_errors("computing restorative sleep minutes", default_return=None)
def _restorative_minutes(stages: SleepStagesSummaryModel | None) -> float | None:
    """Sum deep + REM minutes when at least one stage value is present."""
    if stages is None:
        return None
    if stages.deep_minutes is None and stages.rem_minutes is None:
        return None
    return float((stages.deep_minutes or 0) + (stages.rem_minutes or 0))


@handle_errors("computing restorative sleep share", default_return=None)
def _restorative_share(
    sleep_duration_minutes: int | None,
    stages: SleepStagesSummaryModel | None,
) -> float | None:
    """Fraction of sleep that is deep + REM."""
    restorative = _restorative_minutes(stages)
    if restorative is None or sleep_duration_minutes is None or sleep_duration_minutes <= 0:
        return None
    return restorative / float(sleep_duration_minutes)


@handle_errors("picking more cautious sleep quality band", default_return="unknown")
def _more_cautious_band(left: str, right: str) -> str:
    """Return the lower of two low/normal/high bands; unknown yields to the other."""
    if left == "unknown":
        return right
    if right == "unknown":
        return left
    left_rank = _BAND_RANK.get(left)
    right_rank = _BAND_RANK.get(right)
    if left_rank is None:
        return right
    if right_rank is None:
        return left
    return left if left_rank <= right_rank else right


@handle_errors("banding value vs median ratio", default_return="unknown")
def _band_vs_median_ratio(
    value: float,
    median: float,
    *,
    low_ratio: float,
    high_ratio: float,
) -> str:
    """Map a value to low/normal/high by ratio against a median baseline."""
    if median <= 0:
        return "unknown"
    ratio = value / median
    if ratio < low_ratio:
        return "low"
    if ratio > high_ratio:
        return "high"
    return "normal"


@handle_errors("computing baseline stats", default_return={})
def compute_baseline_stats(
    summaries: list[dict[str, Any]],
    *,
    exclude_date: str | None = None,
) -> dict[str, Any]:
    """Rolling median baselines from prior daily summaries."""
    sleep_minutes: list[float] = []
    steps: list[float] = []
    resting_hr: list[float] = []
    hrv: list[float] = []
    efficiency: list[float] = []
    restorative_shares: list[float] = []
    active_minutes: list[float] = []
    valid_days: set[str] = set()

    for item in summaries:
        day = item.get("date")
        if not day or day == exclude_date or day in valid_days:
            continue
        try:
            model = DailySummaryModel.model_validate(item)
        except Exception:
            continue
        if day and any(value is not None for value in (
            model.sleep_duration_minutes, model.steps, model.resting_hr_bpm,
            model.hrv_rmssd_ms, model.sleep_efficiency_pct, model.active_minutes,
        )):
            valid_days.add(str(day))
        if model.sleep_duration_minutes is not None:
            sleep_minutes.append(float(model.sleep_duration_minutes))
        if model.steps is not None:
            steps.append(float(model.steps))
        if model.resting_hr_bpm is not None:
            resting_hr.append(float(model.resting_hr_bpm))
        if model.hrv_rmssd_ms is not None:
            hrv.append(float(model.hrv_rmssd_ms))
        if model.sleep_efficiency_pct is not None:
            efficiency.append(float(model.sleep_efficiency_pct))
        share = _restorative_share(model.sleep_duration_minutes, model.sleep_stages)
        if share is not None:
            restorative_shares.append(share)
        if model.active_minutes is not None:
            active_minutes.append(float(model.active_minutes))

    days_used = len(valid_days)
    return {
        "days_used": days_used,
        "sleep_days": len(sleep_minutes),
        "step_days": len(steps),
        "active_days": len(active_minutes),
        "sleep_minutes_median": _median(sleep_minutes),
        "steps_median": _median(steps),
        "resting_hr_median": _median(resting_hr),
        "hrv_median": _median(hrv),
        "sleep_efficiency_median": _median(efficiency),
        "restorative_share_median": _median(restorative_shares),
        "active_minutes_median": _median(active_minutes),
    }


@handle_errors("mapping baseline days to confidence", default_return="low")
def _confidence_from_baseline_days(days_used: int) -> str:
    """Map baseline history length to signal confidence tier."""
    if days_used >= MIN_BASELINE_DAYS_HIGH:
        return "high"
    if days_used >= MIN_BASELINE_DAYS_MEDIUM:
        return "medium"
    return "low"


@handle_errors("deriving sleep efficiency band", default_return="unknown")
def _derive_efficiency_band(
    efficiency_pct: float | None,
    baselines: dict[str, Any],
    days_used: int,
) -> str:
    """Band sleep efficiency as low/normal/high via baseline or absolute thresholds."""
    if efficiency_pct is None:
        return "unknown"
    efficiency_median = baselines.get("sleep_efficiency_median")
    if efficiency_median and days_used >= MIN_BASELINE_DAYS_MEDIUM:
        return _band_vs_median_ratio(
            float(efficiency_pct),
            float(efficiency_median),
            low_ratio=SLEEP_BELOW_BASELINE_RATIO,
            high_ratio=SLEEP_ABOVE_BASELINE_RATIO,
        )
    if efficiency_pct < EFFICIENCY_LOW_PCT:
        return "low"
    if efficiency_pct >= EFFICIENCY_HIGH_PCT:
        return "high"
    return "normal"


@handle_errors("deriving restorative sleep band", default_return="unknown")
def _derive_restorative_band(
    sleep_duration_minutes: int | None,
    stages: SleepStagesSummaryModel | None,
    baselines: dict[str, Any],
    days_used: int,
) -> str:
    """Band deep+REM sleep share as low/normal/high via baseline or absolute thresholds."""
    share = _restorative_share(sleep_duration_minutes, stages)
    if share is None:
        return "unknown"
    share_median = baselines.get("restorative_share_median")
    if share_median and days_used >= MIN_BASELINE_DAYS_MEDIUM:
        return _band_vs_median_ratio(
            share,
            float(share_median),
            low_ratio=SLEEP_BELOW_BASELINE_RATIO,
            high_ratio=SLEEP_ABOVE_BASELINE_RATIO,
        )
    if share < RESTORATIVE_SHARE_LOW:
        return "low"
    if share >= RESTORATIVE_SHARE_HIGH:
        return "high"
    return "normal"


@handle_errors("deriving sleep quality band", default_return="unknown")
def _derive_sleep_quality(
    today: DailySummaryModel,
    baselines: dict[str, Any],
    days_used: int,
) -> str:
    """Combine efficiency and restorative-stage share; take the more cautious band."""
    efficiency_band = _derive_efficiency_band(
        today.sleep_efficiency_pct, baselines, days_used
    )
    restorative_band = _derive_restorative_band(
        today.sleep_duration_minutes, today.sleep_stages, baselines, days_used
    )
    return _more_cautious_band(efficiency_band, restorative_band)


@handle_errors("deriving active intensity band", default_return="unknown")
def _derive_active_intensity(
    active_minutes: int | None,
    baselines: dict[str, Any],
    days_used: int,
) -> str:
    """Band active zone minutes as low/normal/high via baseline or absolute thresholds."""
    if active_minutes is None:
        return "unknown"
    active_median = baselines.get("active_minutes_median")
    if active_median and days_used >= MIN_BASELINE_DAYS_MEDIUM:
        return _band_vs_median_ratio(
            float(active_minutes),
            float(active_median),
            low_ratio=0.6,
            high_ratio=1.4,
        )
    if active_minutes < ACTIVE_MINUTES_LOW:
        return "low"
    if active_minutes > ACTIVE_MINUTES_HIGH:
        return "high"
    return "normal"


@handle_errors("building signal for date", default_return=None)
def build_signal_for_date(
    target_date: str,
    summaries: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """Build derived health signal for one calendar date."""
    today_summary: dict[str, Any] | None = None
    for item in summaries:
        if item.get("date") == target_date:
            today_summary = item
            break

    if not today_summary:
        return None

    try:
        today = DailySummaryModel.model_validate(today_summary)
    except Exception:
        return None

    target = parse_timestamp_full(f"{target_date} 00:00:00")
    if target is None:
        return None
    cutoff = (target - timedelta(days=max(7, min(BASELINE_WINDOW_DAYS, 90)))).date().isoformat()
    history = [
        item for item in summaries
        if cutoff <= str(item.get("date") or "") < target_date
        and parse_date_only(str(item.get("date") or "")) is not None
    ]
    baselines = compute_baseline_stats(history, exclude_date=target_date)
    days_used = baselines.get("days_used") or 0
    confidence = _confidence_from_baseline_days(days_used)

    sleep_hours = (
        round(today.sleep_duration_minutes / 60.0, 2)
        if today.sleep_duration_minutes is not None
        else None
    )

    sleep_recovery = "unknown"
    if sleep_hours is not None:
        if sleep_hours < SLEEP_LOW_HOURS:
            sleep_recovery = "low"
        elif sleep_hours >= SLEEP_HIGH_HOURS:
            sleep_recovery = "high"
        else:
            sleep_recovery = "normal"

    sleep_change_pct = steps_change_pct = None
    sleep_vs_baseline = "unknown"
    sleep_median = baselines.get("sleep_minutes_median")
    if (
        sleep_median
        and today.sleep_duration_minutes is not None
        and baselines["sleep_days"] >= MIN_BASELINE_DAYS_MEDIUM
    ):
        ratio = today.sleep_duration_minutes / sleep_median
        sleep_change_pct = round((ratio - 1) * 100)
        if ratio < SLEEP_BELOW_BASELINE_RATIO:
            sleep_vs_baseline = "below"
        elif ratio > SLEEP_ABOVE_BASELINE_RATIO:
            sleep_vs_baseline = "above"
        else:
            sleep_vs_baseline = "normal"

    activity_level = "unknown"
    steps_median = baselines.get("steps_median")
    if today.steps is not None:
        if steps_median and baselines["step_days"] >= MIN_BASELINE_DAYS_MEDIUM:
            ratio = today.steps / steps_median
            steps_change_pct = round((ratio - 1) * 100)
            if ratio < STEPS_LOW_RATIO:
                activity_level = "low"
            elif ratio > STEPS_HIGH_RATIO:
                activity_level = "high"
            else:
                activity_level = "normal"

    resting_hr_signal = "unknown"
    hr_median = baselines.get("resting_hr_median")
    if today.resting_hr_bpm is not None and hr_median and days_used >= MIN_BASELINE_DAYS_MEDIUM:
        if today.resting_hr_bpm > hr_median + HR_ELEVATED_DELTA_BPM:
            resting_hr_signal = "elevated"
        else:
            resting_hr_signal = "normal"

    hrv_signal = "unknown"
    hrv_median = baselines.get("hrv_median")
    if today.hrv_rmssd_ms is not None and hrv_median and days_used >= MIN_BASELINE_DAYS_MEDIUM:
        if today.hrv_rmssd_ms < hrv_median * HRV_LOW_RATIO:
            hrv_signal = "low"
        else:
            hrv_signal = "normal"

    sleep_quality = _derive_sleep_quality(today, baselines, days_used)
    active_intensity = _derive_active_intensity(
        today.active_minutes, baselines, baselines["active_days"]
    )

    partial = {
        "date": target_date,
        "sleep_recovery": sleep_recovery,
        "sleep_hours": sleep_hours,
        "sleep_vs_baseline": sleep_vs_baseline,
        "sleep_change_pct": sleep_change_pct,
        "steps_change_pct": steps_change_pct,
        "sleep_quality": sleep_quality,
        "steps": today.steps,
        "activity_level": activity_level,
        "active_minutes": today.active_minutes,
        "active_intensity": active_intensity,
        "active_minutes_comparable": bool(
            baselines["active_minutes_median"]
            and baselines["active_days"] >= MIN_BASELINE_DAYS_MEDIUM
        ),
        "resting_hr_signal": resting_hr_signal,
        "hrv_signal": hrv_signal,
        "confidence": confidence,
        "baseline_days_used": days_used,
        "computed_at": now_timestamp_full(),
    }
    partial["message_guidance"] = apply_personalization_rules(partial)

    # A neutral day can have strong evidence and need no coaching.
    if all(value is None for value in (
        sleep_hours, today.steps, today.active_minutes, today.sleep_efficiency_pct,
        today.resting_hr_bpm, today.hrv_rmssd_ms,
    )):
        partial["confidence"] = "low"

    model = HealthSignalModel.model_validate(partial)
    return model.model_dump()


@handle_errors("rebuilding health signals", default_return=[])
def rebuild_signals_for_summaries(
    summaries: list[dict[str, Any]],
    *,
    dates: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Rebuild signals for given dates (or all summary dates)."""
    target_dates = dates or sorted(
        str(summary["date"])
        for summary in summaries
        if summary.get("date")
    )
    signals: list[dict[str, Any]] = []
    for day in target_dates:
        if not day:
            continue
        signal = build_signal_for_date(day, summaries)
        if signal:
            signals.append(signal)
    return signals
