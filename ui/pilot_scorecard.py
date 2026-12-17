"""Transient, aggregate observations for the desktop pilot review."""

from PySide6.QtWidgets import (
    QAbstractItemView,
    QGridLayout,
    QLabel,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ui.lazy_dependencies import handle_errors


@handle_errors(
    "building pilot activity report", default_return="Pilot activity unavailable."
)
def activity_report() -> str:
    """Present installation-level observations without treating them as launch evidence."""
    from storage.pilot_activity import pilot_activity
    from ui.lazy_dependencies import get_all_user_ids

    activity = pilot_activity(get_all_user_ids())
    if not activity:
        return "Pilot activity unavailable."
    start, last, counts = activity
    lines = [
        f"{start} through {last}  |  14 complete local days",
        f"Accounts included: {counts['accounts']}   Excluded: {counts['excluded']}",
        "All local accounts, including administrators and test accounts.",
    ]
    if counts["excluded"]:
        lines.append("Incomplete report. Check missing or unreadable account data.")
    if not counts["accounts"]:
        return "\n".join([*lines, "No readable accounts."])
    returning = (
        f"{counts['returning']} of {counts['first']} ({counts['returning'] / counts['first']:.1%})"
        if counts["first"]
        else "No first-week activity"
    )
    measured = sum(
        counts[key] for key in ("timely", "late", "failed", "uncertain", "invalid")
    )
    timing = (
        f"{counts['timely']} of {measured} ({counts['timely'] / measured:.1%})"
        if measured
        else "No timed attempts"
    )
    lines.extend(
        [
            "",
            "Engagement",
            f"Active accounts in first 7 days: {counts['first']}   Last 7 days: {counts['second']}",
            f"Active in both weeks: {returning}",
            f"Saved check-ins: {counts['checkins']}   Completed tasks: {counts['tasks']}",
            "Activity means a saved check-in or a retained completed task.",
            f"Records without a usable activity date: {counts['undated']}",
            "",
            "Scheduled task reminders",
            f"Reported sent within two minutes: {timing}",
            f"Late: {counts['late']}   Failed: {counts['failed']}   Uncertain: {counts['uncertain']}   Invalid timing: {counts['invalid']}",
            f"Excluded from rate: {counts['skipped']} skipped, {counts['untimed']} without a due time.",
            "Uses the scheduler result, not confirmed provider or handset delivery. "
            "Jobs that never reached dispatch are absent. This sample cannot certify the M3 target.",
        ]
    )
    return "\n".join(lines)


def sms_activity_view() -> QWidget:
    """Show daily local activity without collecting a second analytics dataset."""
    panel = QWidget()
    layout = QVBoxLayout(panel)
    try:
        from storage.sms_state import sms_daily_activity

        rows = sms_daily_activity()
        if rows is None:
            layout.addWidget(
                QLabel("SMS history unavailable. Check the local SMS database.")
            )
            return panel
        summary = QLabel(
            "Previous 14 complete local days across all accounts. Accounts count distinct "
            "recipients attempted each day. Delivered and failed are linked receipts by "
            "attempt day, not additional attempts. Late callbacks and deletions can change "
            "these totals. Zero means no retained attempts."
        )
        summary.setWordWrap(True)
        layout.addWidget(summary)
        keys = (
            "day",
            "accounts",
            "attempts",
            "accepted",
            "rejected",
            "unresolved",
            "delivered",
            "failed",
        )
        table = QTableWidget(len(rows), len(keys))
        table.setHorizontalHeaderLabels([key.title() for key in keys])
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.verticalHeader().hide()
        for index, row in enumerate(reversed(rows)):
            for column, key in enumerate(keys):
                table.setItem(index, column, QTableWidgetItem(str(row.get(key, 0))))
        table.resizeColumnsToContents()
        layout.addWidget(table)
    except (ImportError, RuntimeError, ValueError):
        layout.addWidget(
            QLabel("SMS history unavailable. Reopen System Health to retry.")
        )
    return panel


class PilotScorecard(QWidget):
    """Compare one observation period with the proposed M3 targets."""

    @handle_errors("creating pilot scorecard", re_raise=True)
    def __init__(self):
        super().__init__()
        grid = QGridLayout(self)
        intro = QLabel(
            "Enter aggregate observations for the same period (at least two weeks). "
            "Values clear on close. This calculator does not approve a release."
        )
        intro.setWordWrap(True)
        grid.addWidget(intro, 0, 0, 1, 4)
        self.rows = []
        for row, (label, first, second, target) in enumerate(
            [
                ("Unaided setup ≥80%", "Completed", "Attempted", 80),
                ("Handoff within 2 min ≥95%", "On time", "Eligible", 95),
                ("Uncertain sends visible", "Visible", "Known", 100),
                ("Cost difference ≤10%", "Estimate ¢", "Invoice ¢", None),
            ],
            1,
        ):
            grid.addWidget(QLabel(label), row, 0)
            inputs = []
            for column, name in enumerate((first, second), 1):
                field = QSpinBox()
                field.setRange(-1, 99999999)
                field.setValue(-1)
                field.setSpecialValueText(name)
                field.setPrefix(name + " ")
                field.setAccessibleName(label + " " + name)
                grid.addWidget(field, row, column)
                inputs.append(field)
            result = QLabel()
            grid.addWidget(result, row, 3)
            self.rows.append((*inputs, target, result))
            for field in inputs:
                field.valueChanged.connect(self.recalculate)
        note = QLabel(
            "Use provider handoff times, not handset delivery. Enter costs in cents "
            "in the same currency. Review duplicate actions separately. "
            "Pause enrollment for any cross-user disclosure."
        )
        note.setWordWrap(True)
        grid.addWidget(note, 5, 0, 1, 4)
        self.recalculate()

    @handle_errors("calculating pilot observations", default_return=None)
    def recalculate(self, _value: int = 0) -> None:
        """Compare exact counts before rounding the displayed percentage."""
        for first, second, target, result in self.rows:
            value, total = first.value(), second.value()
            if min(value, total) < 0:
                text = "No data"
            elif target is not None and value > total:
                text = "Check counts"
            elif not total:
                text = "No baseline"
            else:
                numerator = value if target is not None else abs(value - total)
                meets = (
                    numerator * 100 >= target * total
                    if target is not None
                    else numerator * 100 <= 10 * total
                )
                text = f"{numerator / total:.2%} · {'Met' if meets else 'Review'}"
            result.setText(text)
