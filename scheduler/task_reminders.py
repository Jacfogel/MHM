"""Task reminder scheduling, delivery, and recovery."""

from __future__ import annotations

import schedule
import random
import math
import threading
import time
from datetime import datetime, timedelta
from typing import Any

import pytz

from core.error_handling import handle_errors
from core.billing import has_service_access
from core.logger import get_component_logger
from core.time_utilities import (
    DATE_ONLY,
    TIME_ONLY_MINUTE,
    TIME_ONLY_SECOND,
    TIMESTAMP_FULL,
    format_timestamp,
    load_and_localize_datetime,
    now_datetime_full,
    parse_date_only,
    parse_time_only_minute,
)
from scheduler.user_timezone import (
    localized_now_for_user,
    resolve_user_timezone_str,
    user_local_now_naive,
)
from tasks.task_data_handlers import runtime_task_is_completed, settle_task_reminder
from tasks.task_reminder_delivery import record_reminder_attempt
from tasks import task_reminder_state

logger = get_component_logger("scheduler")
_deferred_reminder_jobs_lock = threading.Lock()


@handle_errors("checking whether a task reminder was already sent today", default_return=False)
def task_reminder_already_sent_today(task: dict[str, Any], user_id: str) -> bool:
    """True when this task was already handed off on the user's local today."""
    sent_on = str(task.get("reminder_sent_on") or "").strip()
    if not sent_on:
        return False
    return sent_on == format_timestamp(user_local_now_naive(user_id), DATE_ONLY)


@handle_errors("handling task reminder")
def handle_task_reminder(
    scheduler_manager: Any,
    user_id: str,
    task_identifier: str,
    retry_attempts: int = 3,
    retry_delay: int = 30,
    *,
    scheduled_for: datetime | None = None,
) -> None:
    """
    Send a task reminder with retries through the scheduler communication manager.

    ``task_identifier`` is the task record's canonical ``id`` or another value
    accepted by ``tasks.get_task_by_id``.
    """
    delivery = getattr(scheduler_manager, "delivery", None)
    if delivery is None:
        logger.error("Delivery interface is not initialized.")
        return

    from core import get_user_data

    account = get_user_data(user_id, "account").get("account") or {}
    if not has_service_access(account):
        logger.info(
            f"Skipping task reminder for user {user_id}: billing access has ended"
        )
        return

    attempt = 0
    while attempt < retry_attempts:
        try:
            from tasks import get_task_by_id

            task = get_task_by_id(user_id, task_identifier)
            if not task:
                logger.error(f"Task {task_identifier} not found for user {user_id}")
                return

            if runtime_task_is_completed(task):
                logger.info(
                    f"Task {task_identifier} is already completed, skipping reminder"
                )
                return

            from tasks.task_reminder_snooze import (
                parse_task_snooze_until,
                task_reminder_is_snoozed,
            )

            if task_reminder_is_snoozed(task):
                logger.info(
                    f"Task {task_identifier} reminder is snoozed, skipping until snooze expires"
                )
                return

            snooze_until = parse_task_snooze_until(task)
            if task_reminder_already_sent_today(task, user_id) and snooze_until is None:
                logger.info(
                    f"Task {task_identifier} reminder already sent today, skipping duplicate"
                )
                return

            task_id = str(task.get("id") or task_identifier)
            sent_fields = task_reminder_state.reminder_sent_fields(user_id)
            saved_snooze = task.get("reminder_snooze_until") if snooze_until else None
            kind = "deferred" if saved_snooze else "daily"
            occurrence = saved_snooze or sent_fields["reminder_sent_on"]
            record = record_reminder_attempt(
                user_id, task_id, kind, occurrence, scheduled_for=scheduled_for
            )
            if record is None:
                logger.error(f"Could not record reminder attempt for user {user_id}, task {task_id}")
                return
            if not record.get("claimed"):
                if record["status"] in ("sent", "unconfirmed"):
                    if record["status"] == "unconfirmed":
                        logger.warning(
                            f"Reminder delivery is unconfirmed for user {user_id}, task {task_id}; "
                            "suppressing another copy"
                        )
                    settle_task_reminder(user_id, task_id, saved_snooze, sent_fields)
                return

            send_kwargs = {}
            if record.get("message_id"):
                send_kwargs["message_id"] = record["message_id"]
            try:
                result = delivery.handle_task_reminder(user_id, task_identifier, **send_kwargs)
                status = getattr(result, "status", None)
                message_id = getattr(result, "message_id", None)
            except Exception as exc:
                logger.warning(
                    f"Task reminder delivery outcome is unknown for user {user_id}, task {task_id}: {exc}"
                )
                status, message_id = "unconfirmed", None

            if status not in ("sent", "unconfirmed", "failed", "skipped"):
                status = "unconfirmed"
            if not isinstance(message_id, str) or not message_id.strip():
                message_id = record.get("message_id")
            recorded = record_reminder_attempt(
                user_id,
                task_id,
                kind,
                occurrence,
                outcome=status,
                attempt_id=record["attempt_id"],
                message_id=message_id.strip() if message_id else None,
            )
            if recorded is None:
                logger.error(
                    f"Could not record reminder outcome for user {user_id}, task {task_id}"
                )
                return
            if status in ("sent", "unconfirmed"):
                settle_task_reminder(user_id, task_id, saved_snooze, sent_fields)
                if status == "unconfirmed":
                    logger.warning(
                        f"Task reminder delivery for user {user_id}, task {task_identifier} "
                        "could not be confirmed; suppressing another copy"
                    )
                else:
                    logger.info(
                        f"Task reminder sent successfully for user {user_id}, task {task_identifier}"
                    )
                return
            if status == "skipped":
                logger.info(
                    f"Task reminder skipped for user {user_id}, task {task_identifier}"
                )
                return
            logger.error(
                f"Task reminder was not accepted for user {user_id}, task {task_identifier}"
            )

        except Exception as e:
            logger.error(
                f"Error sending task reminder for user {user_id}, task {task_identifier}: {e}"
            )
        attempt += 1
        if attempt < retry_attempts:
            logger.info(
                f"Retrying in {retry_delay} seconds... ({attempt}/{retry_attempts})"
            )
            time.sleep(retry_delay)


@handle_errors("rescheduling snoozed task reminders")
def reschedule_snoozed_task_reminders(scheduler_manager: Any, user_id: str) -> None:
    """Rebuild missing jobs from saved reminder times without moving those times."""
    from tasks import load_active_tasks
    from tasks.task_reminder_snooze import parse_task_snooze_until

    for task in load_active_tasks(user_id):
        if runtime_task_is_completed(task):
            continue
        until = parse_task_snooze_until(task)
        if until is None:
            continue
        task_id = str(task.get("id") or "").strip()
        if not task_id:
            continue
        date_str = format_timestamp(until, DATE_ONLY)
        time_str = format_timestamp(until, TIME_ONLY_SECOND)
        scheduler_manager.schedule_task_reminder_at_datetime(
            user_id, task_id, date_str, time_str
        )


@handle_errors("recovering deferred task reminder jobs")
def recover_deferred_task_reminders(scheduler_manager: Any) -> None:
    """Retry saved snoozes and skips while the service is running."""
    from core import get_all_user_ids, get_user_data
    from tasks import are_tasks_enabled

    for user_id in get_all_user_ids():
        account = get_user_data(user_id, "account").get("account") or {}
        if has_service_access(account) and are_tasks_enabled(user_id):
            reschedule_snoozed_task_reminders(scheduler_manager, user_id)


@handle_errors("scheduling all task reminders")
def schedule_all_task_reminders(scheduler_manager: Any, user_id: str) -> None:
    """
    Schedule one active task reminder per configured task reminder period.

    For each active period, one incomplete task is selected with weighted
    priority/due-date logic and scheduled at a random time within that period.
    """
    try:
        from core import get_user_data
        from core.schedule_runtime import get_schedule_time_periods
        from tasks import are_tasks_enabled, load_active_tasks

        account = get_user_data(user_id, "account").get("account") or {}
        if not has_service_access(account):
            logger.debug(
                f"Task reminders not scheduled for user {user_id}: billing access has ended"
            )
            return

        if not are_tasks_enabled(user_id):
            logger.debug(f"Tasks not enabled for user {user_id}")
            return

        reschedule_snoozed_task_reminders(scheduler_manager, user_id)

        task_periods = get_schedule_time_periods(user_id, "tasks")
        if not task_periods:
            logger.debug(f"No task reminder periods configured for user {user_id}")
            return

        active_tasks = load_active_tasks(user_id)
        incomplete_tasks = [
            task for task in active_tasks if not runtime_task_is_completed(task)
        ]

        if not incomplete_tasks:
            logger.debug(f"No incomplete tasks found for user {user_id}")
            return

        scheduled_count = 0

        for period_name, period_data in task_periods.items():
            if str(period_name).strip().upper() == "ALL":
                logger.debug(
                    f"Skipping all-day task period for user {user_id}; "
                    "all-day windows are for message categories"
                )
                continue
            if not period_data.get("active", True):
                continue

            selected_task = scheduler_manager.select_task_for_reminder(
                incomplete_tasks, user_id=user_id
            )
            if not selected_task:
                logger.debug(
                    f"No task selected for period {period_name} for user {user_id}"
                )
                continue

            start_time = period_data.get("start_time")
            end_time = period_data.get("end_time")
            if not start_time or not end_time:
                logger.warning(
                    f"Missing start/end time for task reminder period '{period_name}' in user {user_id}"
                )
                continue

            random_time = scheduler_manager.get_random_time_within_task_period(
                start_time, end_time
            )
            if not random_time:
                logger.warning(
                    f"Could not generate random time for period {start_time}-{end_time}"
                )
                continue

            selected_task_id = str(selected_task.get("id") or "").strip()
            if not selected_task_id:
                logger.warning(
                    f"Skipping task reminder for user {user_id}: selected task missing canonical id"
                )
                continue

            if scheduler_manager.schedule_task_reminder_at_time(
                user_id, selected_task_id, random_time
            ):
                scheduled_count += 1
                logger.info(
                    f"Scheduled reminder for task '{selected_task['title']}' at {random_time} (period: {period_name} {start_time}-{end_time})"
                )

        logger.info(f"Scheduled {scheduled_count} task reminders for user {user_id}")

    except Exception as e:
        logger.error(f"Error scheduling task reminders for user {user_id}: {e}")


@handle_errors("selecting task for reminder with priority and due date weighting")
def handle_task_selection_edge_cases(incomplete_tasks: list[dict[str, Any]]) -> Any:
    """Handle trivial task-selection cases before weighted selection."""
    if not incomplete_tasks:
        return None
    if len(incomplete_tasks) == 1:
        return incomplete_tasks[0]
    return "PROCEED"


@handle_errors("calculating priority weight for task reminder")
def calculate_priority_weight(task: dict[str, Any]) -> float:
    """Calculate priority-based reminder selection weight for a task."""
    priority = task.get("priority", "medium").lower()
    priority_multipliers = {
        "critical": 3.0,
        "high": 2.0,
        "medium": 1.5,
        "low": 1.0,
        "none": 0.8,
    }
    return priority_multipliers.get(priority, 1.0)


@handle_errors(
    "calculating due date weight for reminder selection",
    default_return=1.0,
    user_friendly=False,
)
def calculate_due_date_weight(task: dict[str, Any], today) -> float:
    """Calculate due-date proximity reminder selection weight for a task."""
    from tasks.task_data_handlers import runtime_task_due_date

    due_date_str = runtime_task_due_date(task)
    if not due_date_str:
        return 0.9

    due_date_dt = parse_date_only(due_date_str)
    if due_date_dt is None:
        return 1.0

    due_date = due_date_dt.date()
    days_until_due = (due_date - today).days

    if days_until_due < 0:
        days_overdue = abs(days_until_due)
        return min(2.5 + (days_overdue * 0.1), 4.0)
    if days_until_due == 0:
        return 2.5
    if days_until_due <= 7:
        return max(2.5 - (days_until_due * 0.2), 1.0)
    if days_until_due <= 30:
        return max(1.0 - (days_until_due - 7) * 0.01, 0.8)
    return 0.8


@handle_errors("calculating task weights for reminder selection")
def calculate_task_weights(incomplete_tasks: list[dict[str, Any]], today) -> list:
    """Calculate combined priority and due-date weights for reminder candidates."""
    task_weights = []
    for task in incomplete_tasks:
        weight = 1.0
        weight *= calculate_priority_weight(task)
        weight *= calculate_due_date_weight(task, today)
        task_weights.append((task, weight))
    return task_weights


@handle_errors("building task key for reminder selection", default_return="")
def task_selection_key(task: dict[str, Any], index: int) -> str:
    """Build a stable key for tracking reminder selection state."""
    candidate_keys = [
        str(task.get("id") or "").strip(),
        str(task.get("short_id") or "").strip(),
        str(task.get("uuid") or "").strip(),
        str(task.get("title") or "").strip(),
    ]
    base_key = next((key for key in candidate_keys if key), f"idx-{index}")
    return f"{base_key}|{index}"


@handle_errors("selecting task by weight for reminder", default_return=None)
def select_task_by_weight(
    scheduler_manager: Any,
    task_weights: list,
    incomplete_tasks: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """Select a reminder candidate using weighted random selection."""
    if not task_weights:
        return random.choice(incomplete_tasks) if incomplete_tasks else None

    total_weight = sum(weight for _, weight in task_weights)
    if total_weight <= 0:
        return random.choice(incomplete_tasks)

    rand_value = random.uniform(0, total_weight)
    cumulative_weight = 0.0

    active_keys = {
        task_selection_key(task, index)
        for index, (task, _) in enumerate(task_weights)
    }
    selection_state = scheduler_manager._reminder_selection_state
    for key in list(selection_state.keys()):
        if key not in active_keys:
            selection_state.pop(key, None)

    for index, (task, weight) in enumerate(task_weights):
        cumulative_weight += weight
        if rand_value <= cumulative_weight:
            task_key = task_selection_key(task, index)
            previous_score = selection_state.get(task_key, 0.0)
            selection_state[task_key] = previous_score + weight
            return task

    return task_weights[-1][0] if task_weights else random.choice(incomplete_tasks)


@handle_errors("selecting task for reminder", default_return=None)
def select_task_for_reminder(
    scheduler_manager: Any,
    incomplete_tasks: list[dict[str, Any]],
    user_id: str | None = None,
) -> dict[str, Any] | None:
    """Select a reminder task, using shared focus signals when a user is known."""
    if user_id:
        from tasks.task_focus import choose_task_focus_for_user

        decision = choose_task_focus_for_user(
            user_id,
            incomplete_tasks,
            random_value=lambda: 0.0,
        )
        if decision is None:
            return None
        selected_task = decision.task
        selected_task_id = str(selected_task.get("id") or "").strip() or "unknown"
        logger.debug(
            f"Selected task id {selected_task_id} for user {user_id}: {decision.reason}"
        )
        return selected_task

    edge_case_result = handle_task_selection_edge_cases(incomplete_tasks)
    if edge_case_result != "PROCEED":
        return edge_case_result

    today = now_datetime_full().date()
    task_weights = calculate_task_weights(incomplete_tasks, today)
    selected_task = select_task_by_weight(
        scheduler_manager, task_weights, incomplete_tasks
    )

    from tasks.task_data_handlers import runtime_task_due_date

    logger.debug(
        f"Selected task '{selected_task.get('title', 'Unknown')}' with priority '{selected_task.get('priority', 'medium')}' and due date '{runtime_task_due_date(selected_task) or 'None'}'"
    )
    return selected_task


@handle_errors("getting random time within task period")
def get_random_time_within_task_period(start_time: str, end_time: str) -> str | None:
    """Generate a random HH:MM time within a task reminder period."""
    try:
        start_dt = parse_time_only_minute(start_time)
        end_dt = parse_time_only_minute(end_time)
        if start_dt is None or end_dt is None:
            logger.error(f"Invalid time range: {start_time} to {end_time}")
            return None

        if end_dt < start_dt:
            end_dt += timedelta(days=1)

        total_seconds = (end_dt - start_dt).total_seconds()
        if total_seconds <= 0:
            logger.error(f"Invalid time range: {start_time} to {end_time}")
            return None

        random_seconds = random.randint(0, int(total_seconds))
        random_dt = start_dt + timedelta(seconds=random_seconds)
        random_time = format_timestamp(random_dt, TIME_ONLY_MINUTE)
        logger.debug(
            f"Generated random time {random_time} within period {start_time}-{end_time}"
        )
        return random_time

    except Exception as e:
        logger.error(
            f"Error generating random time within period {start_time}-{end_time}: {e}"
        )
        return None


@handle_errors("scheduling task reminder at specific time")
def schedule_task_reminder_at_time(
    scheduler_manager: Any, user_id: str, task_identifier: str, reminder_time: str
) -> bool:
    """Schedule a daily reminder for one task at an HH:MM time."""
    try:
        from tasks import get_task_by_id

        task = get_task_by_id(user_id, task_identifier)
        if not task:
            logger.error(f"Task {task_identifier} not found for user {user_id}")
            return False

        if runtime_task_is_completed(task):
            logger.info(
                f"Task {task_identifier} is already completed, skipping reminder scheduling"
            )
            return False

        try:
            hour, minute = map(int, reminder_time.split(":"))
            time_str = f"{hour:02d}:{minute:02d}"
        except ValueError:
            logger.error(f"Invalid reminder time format: {reminder_time}")
            return False

        daily_job = schedule.every().day.at(time_str)
        daily_job.do(
            scheduler_manager.handle_task_reminder,
            user_id=user_id,
            task_identifier=task_identifier,
            # schedule advances next_run only after the callback returns.
            scheduled_for=lambda: daily_job.next_run,
        )

        user_tz = resolve_user_timezone_str(user_id)
        tz = pytz.timezone(user_tz)
        now = localized_now_for_user(user_id)
        today = now.date()
        hour, minute = map(int, time_str.split(":"))
        schedule_time_obj = datetime.min.time().replace(hour=hour, minute=minute)
        schedule_datetime = tz.localize(datetime.combine(today, schedule_time_obj))
        if schedule_datetime <= now:
            schedule_datetime += timedelta(days=1)

        scheduler_manager.set_wake_timer(
            schedule_datetime, user_id, "tasks", "task_reminder"
        )

        logger.info(
            f"Scheduled daily task reminder for user {user_id}, task {task_identifier} at {time_str}"
        )
        return True

    except Exception as e:
        logger.error(
            f"Error scheduling task reminder for user {user_id}, task {task_identifier}: {e}"
        )
        return False


@handle_errors("running one-time task reminder", default_return=schedule.CancelJob)
def _run_one_time_task_reminder(
    scheduler_manager: Any,
    user_id: str,
    task_identifier: str,
    *,
    deferred_until: str | None = None,
    scheduled_for: datetime | None = None,
):
    """Deliver once and remove the job, including after a delivery failure."""
    if deferred_until is not None:
        from tasks import are_tasks_enabled, get_task_by_id

        task = get_task_by_id(user_id, task_identifier)
        if (
            not task
            or task.get("reminder_snooze_until") != deferred_until
            or not are_tasks_enabled(user_id)
        ):
            return schedule.CancelJob
    scheduler_manager.handle_task_reminder(
        user_id=user_id, task_identifier=task_identifier, scheduled_for=scheduled_for
    )
    return schedule.CancelJob


@handle_errors("scheduling task reminder at specific datetime")
def schedule_task_reminder_at_datetime(
    scheduler_manager: Any,
    user_id: str,
    task_identifier: str,
    date_str: str,
    time_str: str,
) -> bool:
    """Schedule a one-time reminder for one task at a specific date and time."""
    try:
        from tasks import get_task_by_id

        task = get_task_by_id(user_id, task_identifier)
        if not task:
            logger.error(f"Task {task_identifier} not found for user {user_id}")
            return False

        if runtime_task_is_completed(task):
            logger.info(
                f"Task {task_identifier} is already completed, skipping reminder scheduling"
            )
            return False

        user_tz = resolve_user_timezone_str(user_id)
        reminder_datetime = load_and_localize_datetime(f"{date_str} {time_str}", user_tz)
        if reminder_datetime is None:
            logger.error(f"Invalid date/time format: {date_str} {time_str}")
            return False

        reminder_stamp = format_timestamp(reminder_datetime, TIMESTAMP_FULL)
        deferred_until = task.get("reminder_snooze_until")
        is_saved_deferral = deferred_until == reminder_stamp
        now = localized_now_for_user(user_id)
        if reminder_datetime < now and not is_saved_deferral:
            logger.debug(f"Reminder time {reminder_datetime} is in the past, skipping")
            return False

        delay_seconds = (reminder_datetime - now).total_seconds()
        delay_seconds_int = max(1, math.ceil(delay_seconds))
        job_kwargs = {
            "scheduler_manager": scheduler_manager,
            "user_id": user_id,
            "task_identifier": task_identifier,
            # Keep the original due time even when recovering overdue snoozes.
            "scheduled_for": reminder_datetime.astimezone().replace(tzinfo=None),
        }
        if is_saved_deferral:
            job_kwargs["deferred_until"] = deferred_until
            # A web request and the recovery scan can register the same deferral.
            with _deferred_reminder_jobs_lock:
                tag = ("deferred-task-reminder", user_id, task_identifier, deferred_until)
                if schedule.get_jobs(tag):
                    return True
                schedule.every(delay_seconds_int).seconds.do(
                    _run_one_time_task_reminder, **job_kwargs
                ).tag(tag)
        else:
            schedule.every(delay_seconds_int).seconds.do(
                _run_one_time_task_reminder, **job_kwargs
            )

        logger.info(
            f"Scheduled one-time task reminder for user {user_id}, task {task_identifier} at {reminder_datetime}"
        )
        return True

    except Exception as e:
        logger.error(
            f"Error scheduling task reminder for user {user_id}, task {task_identifier}: {e}"
        )
        return False


@handle_errors("cleaning up task reminders")
def cleanup_task_reminders(
    scheduler_manager: Any, user_id: str, task_identifier: str
) -> bool:
    """Remove scheduled reminder jobs for a specific task."""
    try:
        if not user_id or not task_identifier:
            logger.error(
                f"Invalid parameters for cleanup_task_reminders: user_id={user_id}, task_identifier={task_identifier}"
            )
            return False

        initial_job_count = len(schedule.jobs)
        jobs_to_remove = []

        for job in schedule.jobs:
            try:
                job_func = job.job_func
                if not job_func:
                    continue
                if (
                    hasattr(job_func, "func")
                    and (
                        job_func.func == scheduler_manager.handle_task_reminder
                        or (
                            job_func.func == _run_one_time_task_reminder
                            and job_func.keywords.get("scheduler_manager") is scheduler_manager
                        )
                    )
                ):
                    if hasattr(job_func, "keywords"):
                        kwargs = job_func.keywords
                        if (
                            kwargs.get("user_id") == user_id
                            and kwargs.get("task_identifier") == task_identifier
                        ):
                            jobs_to_remove.append(job)
                            logger.debug(
                                f"Found reminder job for task {task_identifier}, user {user_id}"
                            )
                else:
                    args = getattr(job_func, "args", None)
                    if args and len(args) >= 2:
                        if args[0] == user_id and args[1] == task_identifier:
                            if (
                                hasattr(job_func, "func")
                                and job_func.func
                                == scheduler_manager.handle_task_reminder
                            ):
                                jobs_to_remove.append(job)
                                logger.debug(
                                    f"Found reminder job for task {task_identifier}, user {user_id} (positional args)"
                                )
            except Exception as e:
                logger.debug(f"Could not inspect job for cleanup: {e}")
                continue

        jobs_removed = 0
        for job in jobs_to_remove:
            try:
                schedule.jobs.remove(job)
                jobs_removed += 1
                logger.debug(
                    f"Removed reminder job for task {task_identifier}, user {user_id}"
                )
            except ValueError:
                pass

        final_job_count = len(schedule.jobs)
        logger.info(
            f"Cleaned up {jobs_removed} reminder job(s) for task {task_identifier}, user {user_id} "
            f"(from {initial_job_count} to {final_job_count} total jobs)"
        )
        return True

    except Exception as e:
        logger.error(
            f"Error cleaning up task reminders for task {task_identifier}, user {user_id}: {e}"
        )
        return False


@handle_errors("cleaning up orphaned task reminders")
def cleanup_orphaned_task_reminders(scheduler_manager: Any) -> None:
    try:
        logger.info("Starting periodic cleanup of orphaned task reminders")
        from core import get_all_user_ids

        get_all_user_ids()

        orphaned_count = 0
        total_checked = 0
        jobs_to_check = []
        handle_fn = scheduler_manager.handle_task_reminder

        for job in schedule.jobs:
            try:
                job_func = job.job_func
                if not job_func:
                    continue
                if (
                    hasattr(job_func, "func") and (
                        job_func.func == handle_fn
                        or (
                            job_func.func == _run_one_time_task_reminder
                            and job_func.keywords.get("scheduler_manager") is scheduler_manager
                        )
                    )
                ) and hasattr(job_func, "keywords"):
                    kwargs = job_func.keywords
                    user_id = kwargs.get("user_id")
                    task_identifier = kwargs.get("task_identifier")
                    if user_id and task_identifier:
                        jobs_to_check.append((job, user_id, task_identifier))
                        total_checked += 1
            except Exception as e:
                logger.debug(f"Could not inspect job for orphaned cleanup: {e}")
                continue

        for job, user_id, task_identifier in jobs_to_check:
            try:
                from tasks import get_task_by_id

                task = get_task_by_id(user_id, task_identifier)
                if not task:
                    try:
                        schedule.jobs.remove(job)
                        orphaned_count += 1
                        logger.info(
                            f"Removed orphaned reminder for non-existent task {task_identifier}, user {user_id}"
                        )
                    except ValueError:
                        pass
                elif runtime_task_is_completed(task):
                    try:
                        schedule.jobs.remove(job)
                        orphaned_count += 1
                        logger.info(
                            f"Removed reminder for completed task {task_identifier}, user {user_id}"
                        )
                    except ValueError:
                        pass
            except Exception as e:
                logger.debug(
                    f"Error checking task {task_identifier} for user {user_id}: {e}"
                )
                continue

        logger.info(
            f"Orphaned reminder cleanup complete: checked {total_checked} reminders, removed {orphaned_count} orphaned reminders"
        )
    except Exception as e:
        logger.error(
            f"Error during orphaned task reminder cleanup: {e}", exc_info=True
        )
