"""Read-only local SMS history for System Health."""

from PySide6.QtWidgets import (
    QAbstractItemView,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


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
