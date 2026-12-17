"""Pilot aggregate boundaries and reminder occurrence accounting."""

import json
from datetime import datetime, timedelta
from unittest.mock import Mock

import pytest
import schedule

from core.time_utilities import TIMESTAMP_FULL, format_timestamp
from scheduler import task_reminders
from scheduler.manager import SchedulerManager
from storage import pilot_activity as metrics
from tasks import task_reminder_delivery as records

pytestmark = [pytest.mark.unit, pytest.mark.scheduler]


def test_daily_callback_reads_each_new_job_deadline(monkeypatch):
    local = schedule.Scheduler()
    monkeypatch.setattr(task_reminders.schedule, "every", local.every)
    monkeypatch.setattr("tasks.get_task_by_id", lambda *_: {"id": "task"})
    monkeypatch.setattr(
        task_reminders, "resolve_user_timezone_str", lambda _: "America/Regina"
    )
    monkeypatch.setattr(
        task_reminders,
        "localized_now_for_user",
        lambda _: task_reminders.pytz.UTC.localize(datetime(2026, 5, 1)),
    )
    manager = SchedulerManager.__new__(SchedulerManager)
    monkeypatch.setattr(manager, "set_wake_timer", Mock())
    handler = Mock()
    monkeypatch.setattr(task_reminders, "handle_task_reminder", handler)
    assert task_reminders.schedule_task_reminder_at_time(
        manager, "one", "task", "12:00"
    )
    (job,) = local.jobs
    assert job.job_func is not None
    for day in (1, 2):
        job.next_run = datetime(2026, 5, day, 12)
        job.job_func()
        assert handler.call_args.kwargs["scheduled_for"] == job.next_run


def test_retry_rollover_and_timing_boundaries(monkeypatch, tmp_path):
    root = tmp_path / "one"
    directory = root / "tasks"
    directory.mkdir(parents=True)
    end = datetime(2026, 6, 15)
    monkeypatch.setattr(metrics.config, "get_user_data_dir", lambda _: str(root))
    monkeypatch.setattr(metrics, "now_datetime_full", lambda: end)
    monkeypatch.setattr(records, "get_user_subdir_path", lambda *_: directory)
    monkeypatch.setattr(records, "now_datetime_full", lambda: end)

    for day, delay, status in [
        (1, 20, "failed"),
        (1, 120, "sent"),
        (2, 121, "sent"),
        (3, 0, "unconfirmed"),
        (4, 0, "skipped"),
        (5, 0, "failed"),
        (6, -1, "sent"),
        (7, 0, "sent"),
        (15, 0, "sent"),
    ]:
        due = datetime(2026, 6, day, 10)
        stamp = format_timestamp(due + timedelta(seconds=delay), TIMESTAMP_FULL)
        monkeypatch.setattr(records, "now_timestamp_full", lambda t=stamp: t)
        args = ("one", "private-task", "daily", str(day))
        claim = records.record_reminder_attempt(
            *args, scheduled_for=None if day == 7 else due
        )
        assert claim and claim["claimed"]
        assert records.record_reminder_attempt(
            *args, outcome=status, attempt_id=claim["attempt_id"]
        )
    result = metrics.pilot_activity(["one"])
    assert result is not None
    start, last, totals = result
    assert (start, last) == ("2026-06-01", "2026-06-14")
    for bucket in (
        "timely",
        "late",
        "uncertain",
        "skipped",
        "failed",
        "invalid",
        "untimed",
    ):
        assert totals[bucket] == 1


def test_activity_is_aggregate_read_only_and_counts_returning_accounts(
    tmp_path, monkeypatch
):
    from ui.pilot_scorecard import activity_report

    monkeypatch.setattr(metrics, "now_datetime_full", lambda: datetime(2026, 6, 15, 11))
    monkeypatch.setattr(
        metrics.config, "get_user_data_dir", lambda uid: str(tmp_path / uid)
    )
    ids = ["private-one", "private-two", "broken", "empty"]
    monkeypatch.setattr("ui.lazy_dependencies.get_all_user_ids", lambda: ids + ids)
    for uid in ids:
        (tmp_path / uid).mkdir()
    for uid in ids[:2]:
        (tmp_path / uid / "checkins.json").write_text(
            json.dumps(
                {
                    "schema_version": 2,
                    "checkins": [
                        {"submitted_at": "2026-06-01 00:00:00", "note": "private-note"},
                        {"submitted_at": "2026-06-15 00:00:00"},
                    ],
                }
            ),
            encoding="utf8",
        )
    tasks = tmp_path / ids[0] / "tasks"
    tasks.mkdir()
    (tasks / "tasks.json").write_text(
        json.dumps(
            {
                "schema_version": 2,
                "tasks": [
                    {
                        "status": "completed",
                        "completion": {"completed_at": "2026-06-08 00:00:00"},
                    },
                    {
                        "kind": "event",
                        "status": "completed",
                        "completion": {"completed_at": "2026-06-09 00:00:00"},
                    },
                ],
            }
        ),
        encoding="utf8",
    )
    broken = tmp_path / "broken" / "checkins.json"
    broken.write_bytes(b"invalid")
    # A malformed collection and a missing account must be isolated just like
    # unreadable JSON, without discarding the valid accounts' counts.
    invalid = tmp_path / "invalid"
    invalid.mkdir()
    (invalid / "checkins.json").write_text('{"checkins": {}}', encoding="utf8")
    ids.extend(["invalid", "missing"])
    report = activity_report()
    assert "private" not in report
    assert "Accounts included: 3   Excluded: 3" in report
    assert not (tmp_path / "missing").exists()
    assert "Active in both weeks: 1 of 2 (50.0%)" in report
    assert "Saved check-ins: 2   Completed tasks: 1" in report
    assert "No timed attempts" in report
    assert not list((tmp_path / "empty").iterdir())
    assert broken.read_bytes() == b"invalid"
