"""Read-only aggregate desktop metrics for the local pilot installation."""

from collections import Counter
from datetime import timedelta
from pathlib import Path

from core import config
from core.error_handling import DataError, FileOperationError, handle_errors
from core.file_operations import load_json_data
from core.time_utilities import (
    DATE_ONLY,
    format_timestamp,
    now_datetime_full,
    parse_timestamp_full,
)


def _read_object(path: Path) -> dict:
    """Treat missing feature history as empty and surface unreadable data."""
    try:
        path.stat()
    except FileNotFoundError:
        return {}
    data = load_json_data(str(path), recover=False)
    if not isinstance(data, dict):
        raise DataError("Unreadable activity record")
    return data


def _timing_bucket(sample, start, end):
    """Classify one recorded occurrence by original host-local due time."""
    # error_handling_exclude: account-level reader handles malformed activity.
    due = parse_timestamp_full(sample.get("scheduled_for") or "")
    updated = parse_timestamp_full(sample.get("updated_at") or "")
    if due is None:
        return "untimed" if updated and start <= updated < end else None
    if not start <= due < end:
        return None
    status = sample.get("status")
    if status == "sent":
        if not updated or updated < due:
            return "invalid"
        return "timely" if updated - due <= timedelta(minutes=2) else "late"
    if status in {"failed", "skipped"}:
        return status
    return "uncertain"


def _account_counts(root: Path, start, middle, end) -> Counter:
    """Read existing feature records without invoking first-use initialization."""
    # error_handling_exclude: malformed accounts are excluded as a unit by pilot_activity.
    counts = Counter()
    checkins = _read_object(root / "checkins.json").get("checkins", [])
    tasks = _read_object(root / "tasks" / "tasks.json").get("tasks", [])
    if not isinstance(checkins, list) or not isinstance(tasks, list):
        raise DataError("Invalid activity collection")
    for key, events in (
        ("checkins", (item.get("submitted_at") for item in checkins)),
        (
            "tasks",
            (
                (item.get("completion") or {}).get("completed_at")
                for item in tasks
                if item.get("status") == "completed"
                and item.get("kind", "task") == "task"
            ),
        ),
    ):
        for stamp in events:
            event = parse_timestamp_full(stamp or "")
            if event is None:
                counts["undated"] += 1
            elif start <= event < end:
                counts[key] += 1
                counts["first" if event < middle else "second"] = 1
    counts["returning"] = int(bool(counts["first"] and counts["second"]))
    deliveries = _read_object(root / "tasks" / "reminder_delivery.json")
    for task in deliveries.values():
        for record in task.values():
            for sample in [*record.get("timing_history", []), record]:
                bucket = _timing_bucket(sample, start, end)
                if bucket:
                    counts[bucket] += 1
    return counts


@handle_errors("summarizing pilot activity", default_return=None, user_friendly=False)
def pilot_activity(user_ids: list[str]) -> tuple[str, str, Counter] | None:
    """Count unique accounts across consecutive seven-day windows without exposing IDs."""
    end = now_datetime_full().replace(hour=0, minute=0, second=0, microsecond=0)
    start, middle = end - timedelta(days=14), end - timedelta(days=7)
    totals = Counter()
    for user_id in set(user_ids):
        try:
            directory = config.get_user_data_dir(user_id)
            if not directory or not Path(directory).is_dir():
                raise FileOperationError("Missing account directory")
            totals.update(_account_counts(Path(directory), start, middle, end))
            totals["accounts"] += 1
        except (DataError, AttributeError, OSError, TypeError, ValueError):
            totals["excluded"] += 1
    return (
        format_timestamp(start, DATE_ONLY),
        format_timestamp(end - timedelta(days=1), DATE_ONLY),
        totals,
    )
