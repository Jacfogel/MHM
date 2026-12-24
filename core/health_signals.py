"""
Public API for health-derived wellness signals.

Channel-agnostic — used by scheduler, AI context, and message orchestration.
"""

from __future__ import annotations

from datetime import timedelta
from typing import Any

from core import get_user_data
from core.error_handling import handle_errors
from core.logger import get_component_logger
from core.time_utilities import DATE_ONLY, format_timestamp, now_datetime_full, parse_timestamp_full
from integrations.google_health.data_handlers import load_health_signals

logger = get_component_logger("google_health")


@handle_errors("parsing health signal date", default_return=None)
def _parse_signal_date(date_value: str | None):
    if not date_value:
        return None
    return parse_timestamp_full(f"{date_value} 00:00:00")


@handle_errors("getting google health feature state", default_return="disabled")
def get_google_health_feature_state(user_id: str) -> str:
    account = get_user_data(user_id, "account").get("account") or {}
    features = account.get("features") or {}
    return features.get("google_health") or "disabled"


@handle_errors("checking health personalization active", default_return=False)
def is_personalization_active(user_id: str) -> bool:
    return get_google_health_feature_state(user_id) == "enabled"


@handle_errors("checking health personalization preference", default_return=False)
def health_personalization_allowed(user_id: str, *, surface: str) -> bool:
    """Read fresh per-surface permission without overriding the account flag."""
    if surface not in {"messages", "chat"} or not is_personalization_active(user_id):
        return False
    preferences = get_user_data(user_id, "preferences").get("preferences") or {}
    settings = preferences.get("health_personalization") or {}
    return settings.get(f"use_in_{surface}", True) is True


@handle_errors("getting today health signal", default_return=None)
def get_today_signal(user_id: str) -> dict[str, Any] | None:
    if not is_personalization_active(user_id):
        return None
    today = format_timestamp(now_datetime_full(), DATE_ONLY)
    doc = load_health_signals(user_id)
    if not doc:
        return None
    for signal in doc.get("signals") or []:
        if signal.get("date") == today:
            return signal
    return None


@handle_errors("getting latest usable health signal", default_return=None)
def get_latest_usable_signal(
    user_id: str, *, max_age_days: int = 2
) -> dict[str, Any] | None:
    """Return the newest non-low-confidence signal from the cutoff through today."""
    if not is_personalization_active(user_id):
        return None
    doc = load_health_signals(user_id)
    if not doc:
        return None

    today = now_datetime_full().date()
    cutoff = today - timedelta(days=max_age_days)
    candidates: list[tuple[Any, dict[str, Any]]] = []

    for signal in doc.get("signals") or []:
        if not isinstance(signal, dict):
            continue
        if signal.get("confidence") == "low":
            continue
        signal_date = _parse_signal_date(str(signal.get("date") or ""))
        if signal_date is None:
            continue
        if not cutoff <= signal_date.date() <= today:
            continue
        candidates.append((signal_date, signal))

    if not candidates:
        return None

    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


@handle_errors("resolving active health signal", default_return=None)
def resolve_active_health_signal(user_id: str) -> dict[str, Any] | None:
    """Combine current sleep with completed activity without changing stored signals."""
    from integrations.google_health.personalization_rules import apply_personalization_rules

    today = get_today_signal(user_id)
    if not today or today.get("confidence") == "low":
        return get_latest_usable_signal(user_id)

    day = _parse_signal_date(today["date"])
    if day is None:
        return None
    yesterday = format_timestamp(day - timedelta(days=1), DATE_ONLY)
    history = load_health_signals(user_id) or {}
    previous = next(
        (row for row in history.get("signals", [])
         if row.get("date") == yesterday and row.get("confidence") != "low"),
        {},
    )
    combined: dict[str, Any] = {**today, "activity_date": yesterday}
    for key in (
        "steps", "steps_change_pct", "active_minutes", "active_minutes_comparable",
        "activity_level", "active_intensity",
    ):
        combined[key] = previous.get(key)
    combined["message_guidance"] = apply_personalization_rules(combined)
    return combined


@handle_errors("getting message guidance for user", default_return=[])
def get_message_guidance(user_id: str) -> list[str]:
    if not health_personalization_allowed(user_id, surface="messages"):
        return []
    signal = resolve_active_health_signal(user_id)
    if not signal:
        return []
    if signal.get("confidence") == "low":
        return []
    return list(signal.get("message_guidance") or [])


@handle_errors("checking avoid productivity pressure", default_return=False)
def should_avoid_productivity_pressure(user_id: str) -> bool:
    guidance = get_message_guidance(user_id)
    return "avoid_high_pressure_productivity_prompt" in guidance
