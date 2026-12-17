from tests.conftest import ensure_qt_runtime

ensure_qt_runtime()

from unittest.mock import Mock, patch

import pytest
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox, QWidget

from ui.admin_actions import CONFIGURATION_HELP_TEXT, AdminActions


pytestmark = [pytest.mark.ui, pytest.mark.unit]


@pytest.fixture(scope="module")
def qapp():
    """Provide a process-wide QApplication for dialog-constructing admin actions."""
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


def test_build_all_users_summary_uses_user_data_sections():
    actions = AdminActions()

    def fake_get_user_data(user_id, section, **_kwargs):
        data = {
            "account": {"account": {"user_id": "user-1"}},
            "context": {"context": {"preferred_name": "Tester"}},
            "preferences": {
                "preferences": {
                    "categories": ["health", "work"],
                    "channel": {"type": "discord"},
                }
            },
        }
        return data[section]

    with patch("ui.admin_actions.get_user_data", side_effect=fake_get_user_data):
        summary = actions._build_all_users_summary(["user-1"])

    assert "Total users: 1" in summary
    assert "User: Tester" in summary
    assert "ID: user-1" in summary
    assert "Service: discord" in summary
    assert "Categories: health, work" in summary


def test_build_system_health_report_includes_service_users_and_directories():
    actions = AdminActions()
    service_manager = Mock()
    service_manager.is_service_running.return_value = (False, None)

    def fake_load_attr(module_name, attr_name):
        values = {
            ("core.config", "BASE_DATA_DIR"): "data",
            ("core.config", "USER_INFO_DIR_PATH"): "users",
        }
        return values[(module_name, attr_name)]

    with patch("ui.admin_actions.get_all_user_ids", return_value=["user-1"]), \
        patch("ui.admin_actions._load_attr", side_effect=fake_load_attr), \
        patch("ui.admin_actions.os.path.exists", return_value=True), \
        patch("ui.admin_actions.os.walk", return_value=[]):
        report = actions._build_system_health_report(
            service_manager=service_manager,
            create_communication_manager=Mock(),
        )

    assert "[OK] Service Status: Stopped" in report
    assert "[INFO] Discord Status: Service not running" in report
    assert "[OK] Total Users: 1" in report
    assert "[OK] Directory data: Exists" in report


def test_toggle_logging_verbosity_updates_action_and_notifies_parent():
    actions = AdminActions()
    parent = Mock()
    action = Mock()

    with patch("ui.admin_actions._load_attr", return_value=lambda: True), \
        patch("ui.admin_actions.QMessageBox") as msgbox:
        actions.toggle_logging_verbosity(parent, action)

    action.setText.assert_called_once_with("Toggle Verbose Logging (Currently: ON)")
    msgbox.information.assert_called_once_with(
        parent, "Logging", "Verbose logging has been enabled"
    )


def test_toggle_logging_verbosity_off_updates_action():
    actions = AdminActions()
    parent = Mock()
    action = Mock()

    with patch("ui.admin_actions._load_attr", return_value=lambda: False), \
        patch("ui.admin_actions.QMessageBox") as msgbox:
        actions.toggle_logging_verbosity(parent, action)

    action.setText.assert_called_once_with("Toggle Verbose Logging (Currently: OFF)")
    msgbox.information.assert_called_once_with(
        parent, "Logging", "Verbose logging has been disabled"
    )


def test_view_log_file_opens_browser():
    actions = AdminActions()

    with patch("ui.admin_actions._load_attr", return_value="logs/app.log"), \
        patch("ui.admin_actions.webbrowser.open") as mock_open:
        actions.view_log_file()

    mock_open.assert_called_once_with("logs/app.log")


def test_open_process_watcher_shows_dialog():
    actions = AdminActions()
    parent = Mock()
    dialog = Mock()
    dialog_cls = Mock(return_value=dialog)

    with patch("ui.admin_actions._load_attr", return_value=dialog_cls):
        actions.open_process_watcher(parent)

    dialog_cls.assert_called_once_with(parent)
    dialog.show.assert_called_once()


def test_open_process_watcher_reports_load_failure():
    actions = AdminActions()
    parent = Mock()

    with patch("ui.admin_actions._load_attr", side_effect=ImportError("missing")), \
        patch("ui.admin_actions.QMessageBox") as msgbox:
        actions.open_process_watcher(parent)

    msgbox.critical.assert_called_once()
    assert "could not open the process watcher" in msgbox.critical.call_args.args[2]


def test_force_clean_cache_cancelled_does_not_clean():
    actions = AdminActions()
    parent = Mock()
    perform_cleanup = Mock()

    def fake_load(_module, attr):
        return perform_cleanup if attr == "perform_cleanup" else Mock()

    with patch("ui.admin_actions._load_attr", side_effect=fake_load), \
        patch(
            "ui.admin_actions.QMessageBox.question",
            return_value=QMessageBox.StandardButton.No,
        ):
        actions.force_clean_cache(parent)

    perform_cleanup.assert_not_called()


def test_force_clean_cache_success_updates_timestamp():
    actions = AdminActions()
    parent = Mock()
    perform_cleanup = Mock(return_value=True)
    update_timestamp = Mock()

    def fake_load(_module, attr):
        if attr == "perform_cleanup":
            return perform_cleanup
        return update_timestamp

    with patch("ui.admin_actions._load_attr", side_effect=fake_load), \
        patch(
            "ui.admin_actions.QMessageBox.question",
            return_value=QMessageBox.StandardButton.Yes,
        ), \
        patch("ui.admin_actions.QMessageBox.information") as mock_info:
        actions.force_clean_cache(parent)

    perform_cleanup.assert_called_once()
    update_timestamp.assert_called_once()
    mock_info.assert_called_once()


def test_force_clean_cache_failure_shows_critical():
    actions = AdminActions()
    parent = Mock()
    perform_cleanup = Mock(return_value=False)

    def fake_load(_module, attr):
        return perform_cleanup if attr == "perform_cleanup" else Mock()

    with patch("ui.admin_actions._load_attr", side_effect=fake_load), \
        patch(
            "ui.admin_actions.QMessageBox.question",
            return_value=QMessageBox.StandardButton.Yes,
        ), \
        patch("ui.admin_actions.QMessageBox.critical") as mock_critical:
        actions.force_clean_cache(parent)

    mock_critical.assert_called_once()
    assert "Some cache files may already be removed" in mock_critical.call_args.args[2]
    assert "retry" in mock_critical.call_args.args[2]


def test_build_all_users_summary_empty_and_skips_missing_account():
    actions = AdminActions()

    assert "No users found" in actions._build_all_users_summary([])

    with patch(
        "ui.admin_actions.get_user_data",
        return_value={"account": None, "context": {}, "preferences": {}},
    ):
        summary = actions._build_all_users_summary(["missing-user"])

    assert "Total users: 1" in summary
    assert "User:" not in summary


def test_discord_health_lines_connected_and_error_paths():
    actions = AdminActions()

    connected = Mock()
    connected.get_channel_connectivity_status.return_value = {
        "connection_status": "connected",
        "latency": 0.12,
        "guild_count": 2,
    }
    connected_lines = actions._discord_health_lines(lambda: connected)
    assert connected_lines[0].startswith("[OK] Discord Status: Connected")

    missing = Mock()
    missing.get_channel_connectivity_status.return_value = None
    assert actions._discord_health_lines(lambda: missing) == [
        "[INFO] Discord Status: Not confirmed. This status check did not save channel settings. Reopen System Health to retry; check the Discord log if this continues."
    ]

    disconnected = Mock()
    disconnected.get_channel_connectivity_status.return_value = {
        "connection_status": "disconnected",
        "detailed_errors": {
            "token": {"error_message": "invalid token"},
        },
    }
    disconnected_lines = actions._discord_health_lines(lambda: disconnected)
    assert disconnected_lines[0] == "[WARN] Discord Status: Disconnected"
    assert "invalid token" in disconnected_lines[1]


def test_build_system_health_report_running_service_and_orphans():
    actions = AdminActions()
    service_manager = Mock()
    service_manager.is_service_running.return_value = (True, 4242)
    comm_manager = Mock()
    comm_manager.get_channel_connectivity_status.return_value = {
        "connection_status": "connected",
        "latency": 0.2,
        "guild_count": 1,
    }

    def fake_load_attr(module_name, attr_name):
        values = {
            ("core.config", "BASE_DATA_DIR"): "data",
            ("core.config", "USER_INFO_DIR_PATH"): "users",
        }
        return values[(module_name, attr_name)]

    with patch("ui.admin_actions.get_all_user_ids", return_value=["user-1"]), \
        patch("ui.admin_actions._load_attr", side_effect=fake_load_attr), \
        patch("ui.admin_actions.os.path.exists", return_value=True), \
        patch(
            "ui.admin_actions.os.walk",
            return_value=[("users", [], ["user-1.json", "orphan.json"])],
        ):
        report = actions._build_system_health_report(
            service_manager=service_manager,
            create_communication_manager=lambda: comm_manager,
        )

    assert "PID: 4242" in report
    assert "[OK] Discord Status: Connected" in report
    assert "[WARN] Found 1 orphaned message files" in report


def test_configuration_values_masks_discord_token():
    actions = AdminActions()

    def fake_load(_module, attr):
        values = {
            "BASE_DATA_DIR": "data",
            "LOG_MAIN_FILE": "app.log",
            "LOG_LEVEL": "INFO",
            "OPENAI_BASE_URL": "https://api.openai.com/v1",
            "AI_TIMEOUT_SECONDS": 30,
            "SCHEDULER_INTERVAL": 60,
            "EMAIL_SMTP_SERVER": "",
            "EMAIL_IMAP_SERVER": "",
            "EMAIL_SMTP_USERNAME": "",
            "DISCORD_BOT_TOKEN": "secret-token",
        }
        return values[attr]

    with patch("ui.admin_actions._load_attr", side_effect=fake_load):
        values = dict(actions._configuration_values())

    assert values["Discord Bot Token"] == "Configured"
    assert values["Email SMTP Server"] == "Not configured"
    assert values["AI Timeout"] == "30s"


def test_view_cache_status_builds_dialog(qapp):
    actions = AdminActions()
    parent = QWidget()
    force_clean = Mock()

    def fake_load(_module, attr):
        if attr == "get_cleanup_status":
            return lambda: {
                "last_cleanup": "never",
                "days_since": 9,
                "next_cleanup": "soon",
            }
        if attr == "find_pycache_dirs":
            return lambda _root: ["__pycache__"]
        if attr == "find_pyc_files":
            return lambda _root: ["x.pyc"]
        if attr == "calculate_cache_size":
            return lambda _dirs, _files: 2048
        raise AssertionError(attr)

    with patch("ui.admin_actions._load_attr", side_effect=fake_load), \
        patch.object(QDialog, "exec", return_value=0) as mock_exec:
        actions.view_cache_status(parent, force_clean_cache=force_clean)

    mock_exec.assert_called_once()
    parent.deleteLater()


def test_validate_configuration_valid_and_invalid_reports(qapp):
    actions = AdminActions()
    parent = QWidget()

    valid_result = {
        "valid": True,
        "summary": "All good",
        "available_channels": ["discord"],
        "errors": [],
        "warnings": [],
    }
    invalid_result = {
        "valid": False,
        "summary": "Missing channels",
        "available_channels": [],
        "errors": ["No channel configured"],
        "warnings": ["OpenAI URL uses default"],
    }

    with patch("ui.admin_actions.validate_all_configuration", return_value=valid_result), \
        patch("ui.admin_actions.AdminActions._configuration_values", return_value=[("Log Level", "INFO")]), \
        patch.object(QDialog, "exec", return_value=0):
        actions.validate_configuration(parent)

    with patch("ui.admin_actions.validate_all_configuration", return_value=invalid_result), \
        patch("ui.admin_actions.AdminActions._configuration_values", return_value=[("Log Level", "INFO")]), \
        patch.object(QDialog, "exec", return_value=0):
        actions.validate_configuration(parent)

    parent.deleteLater()


def test_show_configuration_help_and_summary_windows(qapp):
    actions = AdminActions()
    parent = QWidget()

    with patch.object(QDialog, "exec", return_value=0) as mock_exec:
        actions.show_configuration_help(parent)
        with patch("ui.admin_actions.get_all_user_ids", return_value=[]), \
            patch.object(actions, "_build_all_users_summary", return_value="No users found in the system.\n"):
            actions.view_all_users_summary(parent)
        with patch.object(
            actions,
            "_build_system_health_report",
            return_value="Health check complete.\n",
        ):
            actions.system_health_check(
                parent,
                service_manager=Mock(),
                create_communication_manager=Mock(),
            )

    assert mock_exec.call_count == 3
    assert "REQUIRED SETTINGS" in CONFIGURATION_HELP_TEXT
    parent.deleteLater()

def test_operator_snapshot_is_read_only_and_aggregate(tmp_path, monkeypatch):
    import core.config
    from storage.sms_state import SmsState, sms_operator_snapshot

    monkeypatch.setattr(core.config, "BASE_DATA_DIR", str(tmp_path))
    path = tmp_path / "sms_state.sqlite3"
    assert sms_operator_snapshot() is None
    assert not path.exists()
    state = SmsState(path)
    attempt = state.begin_delivery_attempt("private-user")
    state.finish_delivery_attempt(attempt, "unconfirmed")
    state.begin_delivery_attempt("second-user")
    state.claim("private-inbound")
    state.record_outbound("private-outbound", "sent")
    state.record_outbound("failed-id", "failed")
    state.set_outbound_paused(True)
    before = path.read_bytes()
    report = "\n".join(AdminActions()._sms_health_lines())
    assert "PAUSED" in report and "[REVIEW]" in report
    assert "private" not in report and "second-user" not in report
    assert sms_operator_snapshot() == {
        "paused": 1, "enrolled": 0, "inbound_review": 1, "submitting": 1,
        "unconfirmed": 1, "rejected": 0, "delivered": 0, "failed": 1, "pending": 1,
    }
    assert path.read_bytes() == before
    state.update_status("private-outbound", "delivered")
    refreshed = sms_operator_snapshot()
    assert refreshed is not None and refreshed["delivered"] == 1
    broken = tmp_path / "broken.sqlite3"
    broken.write_bytes(b"invalid database")
    assert sms_operator_snapshot(broken) is None


def test_pilot_scorecard_thresholds_and_missing_observations():
    from ui.pilot_scorecard import PilotScorecard

    app = QApplication.instance() or QApplication([])
    card = PilotScorecard()
    for row, counts in zip(card.rows, [(4, 5), (19, 20), (1, 1), (90, 100)], strict=True):
        first, second, target, result = row
        assert result.text() == "No data"
        first.setValue(counts[0])
        second.setValue(counts[1])
        assert "Met" in result.text()
        first.setValue(counts[0] - 1)
        assert "Review" in result.text()
        second.setValue(0)
        first.setValue(0)
        assert result.text() == "No baseline"
        if target:
            first.setValue(1)
            assert result.text() == "Check counts"
    card.close()
    app.processEvents()


def test_daily_sms_history_uses_attempt_day_and_retained_receipts(tmp_path, monkeypatch):
    from datetime import timedelta
    import core.config
    from core.time_utilities import DATE_ONLY, TIMESTAMP_FULL, format_timestamp, now_datetime_full
    from storage import sms_state
    from ui.pilot_scorecard import sms_activity_view
    from PySide6.QtWidgets import QTableWidget

    monkeypatch.setattr(core.config, "BASE_DATA_DIR", str(tmp_path))
    assert sms_state.sms_daily_activity() is None
    assert not list(tmp_path.iterdir())
    state = sms_state.SmsState()
    end = now_datetime_full().replace(hour=0, minute=0, second=0, microsecond=0)
    monkeypatch.setattr(sms_state, "now_datetime_full", lambda: end)
    first = end - timedelta(days=14)
    for stamp, owner, outcome, sid in [
        (first - timedelta(seconds=1), "old", "accepted", "outside"),
        (first, "one", "accepted", "late"),
        (first, "one", "unconfirmed", ""),
        (first, "two", "rejected", ""),
        (end - timedelta(seconds=1), "two", "accepted", "failure"),
        (end, "today", "accepted", "today-id"),
    ]:
        timestamp = format_timestamp(stamp, TIMESTAMP_FULL)
        monkeypatch.setattr(sms_state, "now_timestamp_full", lambda t=timestamp: t)
        attempt = state.begin_delivery_attempt(owner)
        state.finish_delivery_attempt(attempt, outcome, sid)
    state.record_outbound("late", "sent")
    state.record_outbound("failure", "undelivered")
    state.record_outbound("unlinked", "delivered")
    rows = sms_state.sms_daily_activity()
    assert rows is not None
    assert len(rows) == 14
    assert sum(int(row["attempts"]) for row in rows) == 4
    assert rows[0] == {
        "day": format_timestamp(first, DATE_ONLY), "accounts": 2, "attempts": 3,
        "accepted": 1, "rejected": 1, "unresolved": 1, "delivered": 0, "failed": 0,
    }
    assert rows[-1]["failed"] == 1
    state.update_status("late", "delivered")
    refreshed = sms_state.sms_daily_activity()
    assert refreshed is not None and refreshed[0]["delivered"] == 1
    app = QApplication.instance() or QApplication([])
    panel = sms_activity_view()
    table = panel.findChild(QTableWidget)
    assert isinstance(table, QTableWidget)
    assert table.rowCount() == 14
    oldest = table.item(13, 0)
    empty_day = table.item(1, 2)
    assert oldest is not None and oldest.text() == rows[0]["day"]
    assert empty_day is not None and empty_day.text() == "0"
    panel.close()
    app.processEvents()


def test_backup_inventory_is_read_only_and_warns_on_empty_files(tmp_path, monkeypatch):
    from storage import user_data_backup

    root = tmp_path / "backups"
    monkeypatch.setattr(user_data_backup, "get_backups_dir", lambda: str(root))
    actions = AdminActions()
    assert "unreadable" in " ".join(actions._installation_lines())
    assert not root.exists()
    root.mkdir()
    (root / "private.mhmenc").touch()
    (root / "user_backup_private_123.zip.enc").write_bytes(b"fixture")
    (root / "private-directory").mkdir()
    (root / "private-directory" / "manifest.json").touch()
    lines = " ".join(actions._installation_lines())
    assert "private" not in lines
    assert "No nonempty" in lines and "Empty backup files: 1" in lines
    (root / "full.mhmenc").write_bytes(b"fixture")
    assert user_data_backup.backup_inventory() == {
        "full": 1, "user": 1, "directories": 1, "empty": 1,
    }


def test_sms_admin_requires_confirmation_and_rechecks_resume(tmp_path, monkeypatch, qapp):
    import core.config
    from storage.sms_state import SmsState, change_sms_pause

    monkeypatch.setattr(core.config, "BASE_DATA_DIR", str(tmp_path))
    assert change_sms_pause(lambda _: True) == "unavailable"
    assert not list(tmp_path.iterdir())
    state = SmsState()
    assert change_sms_pause(lambda _: False) == "canceled"
    assert not state.outbound_pause_status()["paused"]
    actions = AdminActions()
    report = Mock()
    parent = QWidget()
    with patch.object(actions, "_build_system_health_report", return_value="fresh"), patch.object(
        QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes
    ) as question, patch.object(QMessageBox, "information") as info:
        actions._control_sms(parent, report, Mock(), Mock())
        assert question.call_args.args[-1] == QMessageBox.StandardButton.No
        assert "Pause outbound" in question.call_args.args[2]
        assert state.begin_delivery_attempt("one") is None
        assert info.called
        report.setPlainText.assert_called_once_with("fresh")

        def intervening_stop(_totals):
            state.set_stopped("+15555550199", True)
            return True

        assert change_sms_pause(intervening_stop) == "changed"
        assert state.outbound_pause_status()["paused"]
        actions._control_sms(parent, report, Mock(), Mock())
        assert "Resume outbound" in question.call_args.args[2]
        assert not state.outbound_pause_status()["paused"]
        assert state.stopped("+15555550199")
    parent.close()


def test_pilot_activity_loads_only_when_selected_and_refreshes(qapp):
    from PySide6.QtWidgets import QTabWidget, QTextEdit

    parent = QWidget()
    actions = AdminActions()
    with (
        patch.object(QDialog, "exec", return_value=0),
        patch.object(actions, "_build_system_health_report", return_value="System"),
        patch("ui.pilot_scorecard.activity_report", side_effect=["First", "Second"]) as report,
    ):
        actions.system_health_check(
            parent, service_manager=Mock(), create_communication_manager=Mock()
        )
        tabs = parent.findChild(QTabWidget)
        assert isinstance(tabs, QTabWidget)
        report.assert_not_called()
        index = next(i for i in range(tabs.count()) if tabs.tabText(i) == "Pilot activity")
        for expected in ("First", "Second"):
            tabs.setCurrentIndex(index)
            panel = tabs.currentWidget()
            assert isinstance(panel, QTextEdit)
            assert panel.isReadOnly() and panel.toPlainText() == expected
            tabs.setCurrentIndex(0)
        assert report.call_count == 2
    parent.deleteLater()
