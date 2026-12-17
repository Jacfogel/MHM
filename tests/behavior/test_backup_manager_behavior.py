"""
Behavior tests for BackupManager.

Tests focus on real side effects and system changes:
- Actual backup file creation and validation
- Real file system operations
- Backup restoration and rollback functionality
- Error handling and edge cases
"""

import os
import json
import io
import zipfile
import shutil
import uuid
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

import pytest

from core.backup_manager import (
    BackupManager,
    create_automatic_backup,
    validate_system_state,
    perform_safe_operation,
)
from core.backup_encryption import decrypt_backup_payload
from tests.test_helpers.test_utilities import TestUserFactory, TestDataFactory
import core.config
import contextlib


def _open_encrypted_backup(backup_path: str) -> zipfile.ZipFile:
    """Open an encrypted backup's authenticated ZIP payload for assertions."""
    encrypted_payload = Path(backup_path).read_bytes()
    return zipfile.ZipFile(io.BytesIO(decrypt_backup_payload(encrypted_payload)))


@pytest.mark.core
@pytest.mark.behavior
class TestBackupManagerBehavior:
    """Test BackupManager behavior with real file system operations."""

    @pytest.fixture(autouse=True)
    def setup_backup_manager(self, test_path_factory, monkeypatch, backup_encryption_key):
        """Set up backup manager with an isolated per-test data directory."""
        # Guard against leaked env mutations from earlier tests in the same
        # no_parallel process. Backups remain encrypted in test mode.
        monkeypatch.setenv("MHM_TESTING", "1")

        self.test_data_dir = test_path_factory
        # Use a per-test unique backup directory to avoid cross-test file-lock
        # collisions under Windows when different phases run back-to-back.
        self.backup_dir = os.path.join(
            self.test_data_dir, "backups", f"test_backup_{uuid.uuid4().hex[:8]}"
        )
        self.user_data_dir = os.path.join(self.test_data_dir, "users")

        # Create test directories
        os.makedirs(self.backup_dir, exist_ok=True)
        os.makedirs(self.user_data_dir, exist_ok=True)

        # Create test user data
        self.test_data_factory = TestDataFactory()
        self.test_user_id = f"test-backup-user-{uuid.uuid4().hex[:8]}"

        # Create test config files
        self._create_test_config_files()

        # Create user in the test data directory (use create_basic_user for backup operations to ensure full structure)
        TestUserFactory.create_basic_user(
            self.test_user_id,
            enable_checkins=True,
            enable_tasks=True,
            test_data_dir=self.test_data_dir,
        )

        # Apply configuration patches for backup manager
        # patch.object() will automatically restore values when the context exits
        # We need to keep the patches active during the fixture's lifetime
        self.patches = [
            patch.object(core.config, "get_backups_dir", return_value=self.backup_dir),
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ]

        # Start all patches
        for p in self.patches:
            p.start()

        try:
            # Initialize backup manager in the patched environment
            self.backup_manager = BackupManager()
            # Module-level safe operations must use this test's own archive directory.
            monkeypatch.setattr("core.backup_manager.backup_manager", self.backup_manager)

            yield
        finally:
            # Stop all patches (restores original values)
            for p in self.patches:
                with contextlib.suppress(Exception):
                    p.stop()

            # Cleanup test files
            self._cleanup_test_files()

    def _create_test_config_files(self):
        """Create test configuration files."""
        # Create .env file
        env_path = os.path.join(self.test_data_dir, ".env")
        with open(env_path, "w") as f:
            f.write("TEST_ENV_VAR=test_value\n")

        # Create requirements.txt
        req_path = os.path.join(self.test_data_dir, "requirements.txt")
        with open(req_path, "w") as f:
            f.write("pytest==7.0.0\n")

        # user_index.json is maintained by TestUserFactory.create_basic_user

    def _cleanup_test_files(self):
        """Clean up the isolated per-test data directory."""
        try:
            if os.path.exists(self.test_data_dir):
                shutil.rmtree(self.test_data_dir, ignore_errors=True)
        except Exception:
            pass

    def test_backup_manager_initialization_real_behavior(self):
        """Test BackupManager initialization creates backup directory."""
        # Verify backup directory was created
        assert os.path.exists(self.backup_dir)
        assert os.path.isdir(self.backup_dir)

        # Verify backup manager attributes
        assert self.backup_manager.backup_dir == self.backup_dir
        assert self.backup_manager.max_backups == 10
        assert self.backup_manager.backup_retention_days == 30

    @pytest.mark.no_parallel
    def test_create_backup_with_user_data_real_behavior(self):
        """Test backup creation includes user data."""

        # Apply patches for this test
        with (
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ):

            # Create backup with user data
            backup_path = self.backup_manager.create_backup(
                backup_name="test_user_backup",
                include_users=True,
                include_config=False,
                include_logs=False,
            )

        # Verify backup was created
        assert backup_path is not None
        assert os.path.exists(backup_path)
        assert backup_path.endswith(".mhmenc")

        with _open_encrypted_backup(backup_path) as archive:
            entries = archive.namelist()

            # Should contain user data and a readable manifest.
            user_files = [e for e in entries if e.startswith("users/")]
            assert len(user_files) > 0
            assert "manifest.json" in entries
            manifest = json.loads(archive.read("manifest.json"))

        assert manifest["backup_name"] == "test_user_backup"
        assert manifest["includes"]["users"] is True
        assert manifest["includes"]["config"] is False
        assert manifest["includes"]["logs"] is False

    def test_create_backup_with_config_files_real_behavior(self):
        """Test backup creation includes configuration files."""
        # Apply patches for this test
        with (
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ):

            # Create backup with config files
            backup_path = self.backup_manager.create_backup(
                backup_name="test_config_backup",
                include_users=False,
                include_config=True,
                include_logs=False,
            )

        # Verify backup was created
        assert backup_path is not None
        assert os.path.exists(backup_path)

        # Verify backup contains config files
        assert backup_path.endswith(".mhmenc")
        with _open_encrypted_backup(backup_path) as archive:
            entries = archive.namelist()
            assert "config/user_index.json" in entries
            assert "config/requirements.txt" in entries
            # Runtime credentials are held outside backups in the deployment secret store.
            assert "config/.env" not in entries

    @pytest.mark.no_parallel
    def test_create_backup_with_all_components_real_behavior(self):
        """Test backup creation with all components."""
        # Ensure test user exists in the user data directory
        # The fixture creates a test user, but we need to ensure it's in the right location
        test_user_in_backup_dir = "test-backup-full-user"
        TestUserFactory.create_basic_user(
            test_user_in_backup_dir,
            enable_checkins=True,
            enable_tasks=True,
            test_data_dir=self.test_data_dir,
        )

        # Apply patches for this test
        with (
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ):

            # Create backup with all components
            backup_path = self.backup_manager.create_backup(
                backup_name="test_full_backup",
                include_users=True,
                include_config=True,
                include_logs=True,
            )

        # Verify backup was created
        assert backup_path is not None
        assert os.path.exists(backup_path)
        assert backup_path.endswith(".mhmenc")
        with _open_encrypted_backup(backup_path) as archive:
            entries = archive.namelist()
            # Note: users/ directory might be empty if no users exist, but we created one above.
            user_files = [e for e in entries if e.startswith("users/")]
            assert len(user_files) > 0, f"Backup should contain user files. Found: {entries[:20]}"
            assert any(e.startswith("config/") for e in entries)
            assert "manifest.json" in entries

    @pytest.mark.no_parallel
    def test_backup_rotation_by_count_real_behavior(self):
        """Test backup rotation removes old backups by count."""
        # Create more backups than max_backups
        for i in range(15):
            self.backup_manager.create_backup(f"test_backup_{i}")

        # Rotation applies to encrypted backup artifacts, not directories.
        backup_files = [
            d
            for d in os.listdir(self.backup_dir)
            if d.endswith(".mhmenc")
        ]
        assert len(backup_files) <= self.backup_manager.max_backups

    def test_backup_rotation_by_age_real_behavior(self):
        """Test backup rotation removes old backups by age."""
        # Create a real backup and then age it to simulate an old artifact.
        old_backup_path = self.backup_manager.create_backup("old_backup")
        assert old_backup_path is not None
        assert old_backup_path.endswith(".mhmenc")
        assert os.path.isfile(old_backup_path)

        # Set old modification time (older than retention days)
        from core.time_utilities import (
            now_datetime_full,
        )  # canonical 'now' for production-behavior-sensitive tests

        old_time = now_datetime_full() - timedelta(
            days=self.backup_manager.backup_retention_days + 1
        )
        old_timestamp = old_time.timestamp()
        os.utime(old_backup_path, (old_timestamp, old_timestamp))

        # Create a new backup to trigger cleanup
        self.backup_manager.create_backup("new_backup")

        # Verify old backup was removed
        assert not os.path.exists(old_backup_path)

    @pytest.mark.no_parallel
    def test_list_backups_real_behavior(self):
        """Test listing backups returns correct metadata."""
        test_id = uuid.uuid4().hex[:8]
        original_max_backups = self.backup_manager.max_backups
        original_retention_days = self.backup_manager.backup_retention_days
        original_cleanup_method = self.backup_manager._create_backup__cleanup_old_backups
        try:
            self.backup_manager.max_backups = 100
            self.backup_manager.backup_retention_days = 365
            self.backup_manager._create_backup__cleanup_old_backups = lambda: None
            backup_paths = []
            for i in range(3):
                backup_name = f"test_backup_{test_id}_{i}"
                backup_path = self.backup_manager.create_backup(backup_name)
                assert backup_path is not None
                assert os.path.isfile(backup_path)
                assert backup_path.endswith(".mhmenc")
                assert self.backup_manager.validate_backup(backup_path)[0] is True
                backup_paths.append(backup_path)
            backups = self.backup_manager.list_backups()
            backups = [b for b in backups if test_id in b.get("backup_name", "")]
            assert len(backups) == 3
            assert {backup["file_path"] for backup in backups} == set(backup_paths)
        finally:
            self.backup_manager.max_backups = original_max_backups
            self.backup_manager.backup_retention_days = original_retention_days
            self.backup_manager._create_backup__cleanup_old_backups = original_cleanup_method

        # Verify backup metadata
        for backup in backups:
            assert "file_path" in backup
            assert "file_name" in backup
            assert "file_size" in backup
            assert "created_at" in backup
            assert "backup_name" in backup
            assert "includes" in backup
            assert "system_info" in backup

            # Verify file exists
            assert os.path.exists(backup["file_path"])

    def test_validate_backup_real_behavior(self):
        """Test backup validation with valid backup."""
        # Apply patches for this test
        with (
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ):

            # Create a valid backup
            backup_path = self.backup_manager.create_backup("test_validation_backup")

        # Validate the backup
        is_valid, errors = self.backup_manager.validate_backup(backup_path)
        assert is_valid is True, f"Encrypted backup validation failed: {errors}"

    def test_validate_backup_with_corrupted_file_real_behavior(self):
        """Test backup validation with corrupted file."""
        # Create a corrupted backup file
        corrupted_backup_path = os.path.join(self.backup_dir, "corrupted_backup.mhmenc")
        with open(corrupted_backup_path, "w") as f:
            f.write("This is not a valid zip file")

        # Validate the corrupted backup
        is_valid, errors = self.backup_manager.validate_backup(corrupted_backup_path)

        # Verify validation fails
        assert is_valid is False
        assert len(errors) > 0
        # Check for any error related to file corruption or zip issues
        assert any(
            any(
                keyword in error.lower()
                for keyword in [
                    "corrupted",
                    "zip",
                    "failed",
                    "invalid",
                    "format",
                    "authentication",
                ]
            )
            for error in errors
        )

    def test_validate_backup_with_missing_file_real_behavior(self):
        """Test backup validation with missing file."""
        # Validate non-existent backup
        is_valid, errors = self.backup_manager.validate_backup("nonexistent_backup.zip")

        # Verify validation fails
        assert is_valid is False
        assert len(errors) > 0
        assert any("not found" in error.lower() for error in errors)

    @pytest.mark.no_parallel
    def test_backup_creation_and_validation_real_behavior(self):
        """Test backup creation and validation functionality."""
        # Ensure test user exists before creating backup
        # The fixture creates one user, but ensure it's fully written
        import time

        time.sleep(0.2)

        # Ensure user data directory exists (may not exist if fixture hasn't created users yet)
        os.makedirs(self.user_data_dir, exist_ok=True)

        # Verify user directory exists and has users
        if os.path.exists(self.user_data_dir):
            user_dirs = [
                d
                for d in os.listdir(self.user_data_dir)
                if os.path.isdir(os.path.join(self.user_data_dir, d))
            ]
            # If no users found, that's okay - backup will just be empty of user data
            # But we should still be able to create the backup
        else:
            user_dirs = []

        # Apply patches for this test
        with (
            patch.object(core.config, "USER_INFO_DIR_PATH", self.user_data_dir),
            patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir),
        ):

            # Re-initialize backup manager to pick up patched config values
            backup_manager = BackupManager()
            backup_manager.backup_dir = self.backup_dir  # Use test backup directory

            # Create backup
            backup_path = backup_manager.create_backup("test_backup_validation")

            # Verify backup was created
            assert backup_path is not None, "Backup path should not be None"
            assert os.path.exists(
                backup_path
            ), f"Backup file should exist at {backup_path}"

        # Verify the encrypted archive structure and manifest.
        with _open_encrypted_backup(backup_path) as archive:
            entries = archive.namelist()
            assert "manifest.json" in entries
            user_files = [entry for entry in entries if entry.startswith("users/")]
            if user_dirs:
                assert user_files
            assert any(entry.startswith("config/") for entry in entries)

        # Validate backup using the validation method
        # Use the same backup manager instance that created the backup for validation
        is_valid, errors = backup_manager.validate_backup(backup_path)
        assert is_valid is True, f"Backup validation failed with errors: {errors}"
        assert len(errors) == 0, f"Backup validation returned errors: {errors}"

        # Test validation with non-existent file
        is_valid, errors = self.backup_manager.validate_backup(
            "non_existent_backup.zip"
        )
        assert is_valid is False
        assert len(errors) > 0

    @pytest.mark.no_parallel
    def test_sms_recovery_is_paused_and_never_overwrites_newer_stop(self, tmp_path):
        """A pre-STOP backup can only produce a quarantined replacement database."""
        from storage.sms_state import SmsState, valid_sms_recovery_snapshot

        manager = self.backup_manager
        live = SmsState()
        assert live.path.parent.resolve() == Path(self.test_data_dir).resolve()
        phone = "+15555550177"
        proof = live.begin_enrollment(phone, "one")
        assert live.verify_enrollment(phone, proof)
        assert live.bind_enrollment("one", phone, proof, "one")
        live.add_context(phone, "task_reminder", "private-task")
        assert live.claim("old-start", "one", consent_change=(phone, False))
        attempt = live.begin_delivery_attempt("one")
        live.finish_delivery_attempt(attempt, "unconfirmed")
        assert live.claim("command", "one")
        backup = manager.create_backup("before_stop")
        assert manager.validate_backup(backup)[0]
        assert not live.stopped(phone)
        assert not live.outbound_pause_status()["paused"]
        with _open_encrypted_backup(backup) as archive:
            image = archive.read("recovery/sms_state.sqlite3")
            assert valid_sms_recovery_snapshot(image)
            assert phone.encode() not in image and b"private-task" not in image
            assert not valid_sms_recovery_snapshot(image[:100])

        assert live.claim("new-stop", "one", consent_change=(phone, True))
        safety = manager.create_backup("after_stop")
        assert manager.validate_backup(safety)[0]
        assert not manager.restore_backup_to_path(backup, str(live.path.parent), restore_sms=True)
        ordinary = tmp_path / "ordinary"
        assert manager.restore_backup_to_path(backup, str(ordinary))
        assert not (ordinary / "sms_state.sqlite3").exists()
        stage = tmp_path / "replacement"
        assert manager.restore_backup_to_path(backup, str(stage), restore_sms=True)
        assert not manager.restore_backup_to_path(backup, str(stage), restore_sms=True)
        assert live.stopped(phone) and live.enrolled_user(phone) == "one"
        recovered = SmsState(stage / "sms_state.sqlite3")
        assert recovered.outbound_pause_status()["unconfirmed"] == 1
        assert recovered.begin_delivery_attempt("one") is None
        assert recovered.enrolled_user(phone) is None
        assert not recovered.claim("command", "one")
        assert not recovered.claim("old-start", "one", consent_change=(phone, False))
        assert recovered.stopped(phone)
        assert not valid_sms_recovery_snapshot(live.path.read_bytes())

    @pytest.mark.no_parallel
    def test_sms_recovery_requires_an_available_valid_snapshot(self, tmp_path):
        """Missing state is explicit. Broken state cannot silently produce a backup."""
        manager = self.backup_manager
        backup = manager.create_backup("no_sms")
        assert manager.validate_backup(backup)[0]
        assert not manager.restore_backup_to_path(backup, str(tmp_path / "stage"), restore_sms=True)
        assert not (tmp_path / "stage").exists()
        (Path(self.test_data_dir) / "sms_state.sqlite3").write_bytes(b"broken")
        assert manager.create_backup("broken_sms") is None
        assert manager.create_backup("config_only", include_users=False)

    @pytest.mark.no_parallel
    def test_invalid_sms_snapshot_blocks_archive_write(self):
        """Fail before publishing an archive that cannot safely restore SMS."""
        from storage.sms_state import SmsState

        SmsState(Path(self.test_data_dir) / "sms_state.sqlite3")
        with patch("storage.sms_state.valid_sms_recovery_snapshot", return_value=False) as validate:
            assert self.backup_manager.create_backup("invalid_snapshot") is None
            validate.assert_called_once()
        assert not (Path(self.backup_dir) / "invalid_snapshot.mhmenc").exists()

    @pytest.mark.no_parallel
    def test_restored_users_pass_service_path_preflight(self, tmp_path, monkeypatch):
        """Run startup discovery and path verification without starting providers."""
        from core import service

        manager = self.backup_manager
        # The factory stores accounts by UUID, not by the fixture's display name.
        expected = set(service.get_all_user_ids())
        assert expected
        source = manager.create_backup("startup_source", include_users=True)
        assert manager.validate_backup(source)[0]
        safety = manager.create_backup("startup_safety", include_users=True)
        assert safety != source and manager.validate_backup(safety)[0]
        restored = tmp_path / "recovered"
        assert manager.restore_backup_to_path(source, str(restored))
        users = restored / "users"
        log = restored / "service.log"
        log.touch()
        monkeypatch.setenv("TEST_DATA_DIR", str(restored))
        monkeypatch.setattr(core.config, "BASE_DATA_DIR", str(restored))
        monkeypatch.setattr(core.config, "USER_INFO_DIR_PATH", str(users))
        monkeypatch.setattr(core.config, "LOG_MAIN_FILE", str(log))
        assert set(service.get_all_user_ids()) == expected
        for user_id in expected:
            assert (users / user_id / "account.json").is_file()
        # Avoid the constructor's runtime integrations during offline recovery.
        instance = service.MHMService.__new__(service.MHMService)
        with patch.object(service, "logger"):
            paths = instance.initialize_paths()
        assert str(users) in paths
        assert all(Path(path).resolve().is_relative_to(restored.resolve()) for path in paths)
        assert service.verify_file_access(paths)

        # Exercise the real lifecycle twice. Keep host hooks, workers, providers
        # and cleanup outside this fixture's restored data tree disconnected.
        from unittest.mock import Mock
        from scheduler import runtime_access
        from core import auto_cleanup, file_auditor

        monkeypatch.setattr(service, "_SERVICE_PROCESS_ATEXIT_REGISTERED", True)
        monkeypatch.setattr(service, "_atexit_bound_service", None)
        monkeypatch.setattr(service, "_SERVICE_RUNTIME_INITIALIZED", True)
        monkeypatch.setattr(service, "logger", Mock())
        monkeypatch.setattr(service, "signal", Mock())
        monkeypatch.setattr(service, "set_scheduler_delivery_factory", Mock())
        monkeypatch.setattr(runtime_access, "_scheduler_manager", None)
        monkeypatch.setattr(service, "get_flags_dir", lambda: restored)
        monkeypatch.setattr(file_auditor, "stop_auditor", Mock())
        for name in ("auto_cleanup_if_needed", "cleanup_data_directory", "cleanup_tests_data_directory"):
            monkeypatch.setattr(auto_cleanup, name, Mock(return_value=False))
        for name in ("validate_configuration", "check_and_fix_logging", "start_web_gateway",
                     "cleanup_test_message_requests", "cleanup_reschedule_requests"):
            monkeypatch.setattr(service.MHMService, name, Mock())
        monkeypatch.setattr(service.MHMService, "_get_service_request_base_directory", lambda _: str(restored))
        shutdown = restored / "shutdown_request.flag"
        for _ in range(2):
            channels, scheduler = Mock(), Mock()
            monkeypatch.setattr(service, "CommunicationManager", Mock(return_value=channels))
            monkeypatch.setattr(service, "SchedulerManager", Mock(return_value=scheduler))
            running = service.MHMService()
            observed = []

            def request_stop(context, observations=observed):
                """Request shutdown after one real iteration on the recovered accounts."""
                observations.append((runtime_access.get_scheduler_manager(), set(service.get_all_user_ids())))
                shutdown.write_text("HEADLESS_SHUTDOWN_REQUESTED_TEST", encoding="utf8")

            monkeypatch.setattr(service.service_requests, "process_all_requests", request_stop)
            # Bound the test if shutdown handling regresses.
            monkeypatch.setattr(service, "time", Mock(time=Mock(return_value=1), sleep=Mock(side_effect=[None])))
            with patch.object(running, "_request_shutdown", wraps=running._request_shutdown) as stop:
                running.start()
                stop.assert_called_once_with()
            assert observed == [(scheduler, expected)]
            channels.initialize_channels_from_config.assert_called_once()
            channels.start_all.assert_called_once()
            scheduler.run_daily_scheduler.assert_called_once()
            scheduler.stop_scheduler.assert_called_once()
            channels.stop_all.assert_called_once()
            assert not running.running and not shutdown.exists()
            assert runtime_access.get_scheduler_manager() is None

    @pytest.mark.no_parallel
    def test_restore_backup_with_config_files_real_behavior(self):
        """Test backup restoration with configuration files."""
        # Create backup with config files
        backup_path = self.backup_manager.create_backup(
            "test_config_restore_backup", include_users=True, include_config=True
        )

        # Modify config file
        env_path = os.path.join(self.test_data_dir, ".env")
        with open(env_path, "w") as f:
            f.write("MODIFIED_ENV_VAR=modified_value\n")

        # Restore backup with config
        with patch.object(core.config, "BASE_DATA_DIR", self.test_data_dir), patch.object(
            core.config, "USER_INFO_DIR_PATH", self.user_data_dir
        ):
            success = self.backup_manager.restore_backup(
                backup_path, restore_users=True, restore_config=True
            )

        # Verify restoration succeeded
        assert success is True

        # Restoring data must not replace active runtime credentials with old secrets.
        assert os.path.exists(env_path)
        with open(env_path) as f:
            content = f.read()
        assert content == "MODIFIED_ENV_VAR=modified_value\n"

    @pytest.mark.no_parallel
    def test_restore_aborts_when_safety_backup_cannot_be_created(self):
        """Do not overwrite current data if the pre-restore safety copy fails."""
        backup_path = self.backup_manager.create_backup(
            "test_restore_requires_safety_backup",
            include_users=True,
            include_config=False,
        )
        assert backup_path is not None

        with (
            patch.object(self.backup_manager, "create_backup", return_value=None),
            patch.object(self.backup_manager, "_restore_user_data_from_directory") as restore,
        ):
            success = self.backup_manager.restore_backup(
                backup_path, restore_users=True
            )

        assert success is False
        restore.assert_not_called()

    @pytest.mark.no_parallel
    def test_restore_aborts_when_safety_backup_fails_validation(self):
        """Do not restore from a target if the safety copy is corrupt or incomplete."""
        backup_path = self.backup_manager.create_backup(
            "test_restore_requires_valid_safety_backup",
            include_users=True,
            include_config=False,
        )
        assert backup_path is not None

        with (
            patch.object(
                self.backup_manager,
                "create_backup",
                return_value=str(os.path.join(self.backup_dir, "invalid_safety_backup")),
            ),
            patch.object(
                self.backup_manager,
                "validate_backup",
                side_effect=[(True, []), (False, ["missing user payload"])],
            ),
            patch.object(self.backup_manager, "_restore_user_data_from_directory") as restore,
        ):
            success = self.backup_manager.restore_backup(
                backup_path, restore_users=True
            )

        assert success is False
        restore.assert_not_called()

    @pytest.mark.no_parallel
    def test_restore_aborts_when_selected_backup_fails_validation(self):
        """Reject an invalid restore source before creating a safety copy or mutating data."""
        backup_path = self.backup_manager.create_backup(
            "test_restore_rejects_invalid_source",
            include_users=True,
            include_config=False,
        )
        assert backup_path is not None

        with (
            patch.object(
                self.backup_manager,
                "validate_backup",
                return_value=(False, ["missing manifest"]),
            ),
            patch.object(self.backup_manager, "create_backup") as safety_backup,
            patch.object(self.backup_manager, "_restore_user_data_from_directory") as restore,
        ):
            success = self.backup_manager.restore_backup(
                backup_path, restore_users=True
            )

        assert success is False
        safety_backup.assert_not_called()
        restore.assert_not_called()

    def test_restore_backup_with_nonexistent_file_real_behavior(self):
        """Test backup restoration with non-existent file."""
        # Try to restore non-existent backup
        success = self.backup_manager.restore_backup("nonexistent_backup.zip")

        # Verify restoration failed
        assert success is False

    def test_ensure_backup_directory_real_behavior(self):
        """Test backup directory creation."""
        # Remove backup directory
        if os.path.exists(self.backup_dir):
            try:
                shutil.rmtree(self.backup_dir)
            except Exception:
                # On Windows the file may be in use; try removing files first
                for root, dirs, files in os.walk(self.backup_dir, topdown=False):
                    for fname in files:
                        with contextlib.suppress(Exception):
                            os.remove(os.path.join(root, fname))
                    for dname in dirs:
                        with contextlib.suppress(Exception):
                            os.rmdir(os.path.join(root, dname))
                with contextlib.suppress(Exception):
                    os.rmdir(self.backup_dir)

        # Ensure directory exists
        success = self.backup_manager.ensure_backup_directory()

        # Verify directory was created
        assert success is True
        assert os.path.exists(self.backup_dir)
        assert os.path.isdir(self.backup_dir)

    def test_create_automatic_backup_real_behavior(self):
        """Test automatic backup creation."""
        # Create automatic backup
        backup_path = create_automatic_backup("test_operation")

        # Verify backup was created
        assert backup_path is not None
        assert os.path.exists(backup_path)
        assert "auto_test_operation_" in os.path.basename(backup_path)

    def test_same_second_safe_operations_keep_both_backups(self):
        """Back-to-back operations must neither overwrite nor block each other."""
        with patch("core.backup_manager.now_timestamp_filename", return_value="20261216_120000"):
            assert perform_safe_operation(lambda: True)
            assert perform_safe_operation(lambda: True)
        archives = list(Path(self.backup_dir).glob("auto_safe_operation_*.mhmenc"))
        assert len(archives) == 2
        assert all(self.backup_manager.validate_backup(str(path))[0] for path in archives)

    def test_validate_system_state_real_behavior(self):
        """Test system state validation."""
        # Validate system state
        is_valid = validate_system_state()

        # Verify validation passes
        assert is_valid is True

    def test_validate_system_state_with_missing_user_dir_real_behavior(self, monkeypatch):
        """Validation recreates a missing user directory on a fresh install."""
        fresh_data_dir = os.path.join(self.test_data_dir, "fresh_install")
        missing_users_dir = os.path.join(fresh_data_dir, "users")
        monkeypatch.setattr(core.config, "BASE_DATA_DIR", fresh_data_dir)
        monkeypatch.setattr(core.config, "USER_INFO_DIR_PATH", missing_users_dir)

        assert not os.path.exists(missing_users_dir)
        assert validate_system_state() is True
        assert os.path.isdir(missing_users_dir)

    @pytest.mark.no_parallel
    def test_perform_safe_operation_real_behavior(self):
        """Test safe operation with backup and rollback.

        Note: Marked as no_parallel because backup operations can interfere with each other
        when run in parallel, causing race conditions with backup file creation and system state validation.
        """

        # Define a test operation
        def test_operation():
            # Create a test file under tmp to avoid leaving artifacts at tests/data root
            tmp_dir = os.path.join(self.test_data_dir, "tmp")
            os.makedirs(tmp_dir, exist_ok=True)
            test_file = os.path.join(tmp_dir, "operation_test.txt")
            with open(test_file, "w") as f:
                f.write("operation completed")
            return True

        # Perform safe operation
        success = perform_safe_operation(test_operation)

        # Verify operation succeeded
        assert success is True

        # Verify test file was created under tmp and then clean it up
        test_file = os.path.join(self.test_data_dir, "tmp", "operation_test.txt")
        assert os.path.exists(test_file)
        with contextlib.suppress(Exception):
            os.remove(test_file)

    def test_perform_safe_operation_with_failure_real_behavior(self):
        """Test safe operation with failure and rollback."""

        # Define a failing operation
        def failing_operation():
            raise Exception("Operation failed")

        # Perform safe operation
        success = perform_safe_operation(failing_operation)

        # Verify operation failed
        assert success is False

    @pytest.mark.no_parallel
    def test_backup_manager_with_large_user_data_real_behavior(self):
        """Test backup manager with large user data."""
        import uuid

        from core import get_user_id_by_identifier
        from core.config import get_user_data_dir

        created_user_ids = []
        for i in range(5):
            user_id = f"large_user_{uuid.uuid4().hex[:8]}_{i}"
            if TestUserFactory.create_full_featured_user(
                user_id, test_data_dir=self.test_data_dir
            ):
                created_user_ids.append(user_id)

        os.makedirs(self.user_data_dir, exist_ok=True)

        actual_user_uuids = []
        for user_id in created_user_ids:
            resolved_uuid = TestUserFactory.get_test_user_id_by_label(
                user_id, self.test_data_dir
            ) or get_user_id_by_identifier(user_id)
            if resolved_uuid and resolved_uuid != user_id:
                uuid_dir = get_user_data_dir(resolved_uuid)
                if os.path.exists(uuid_dir):
                    actual_user_uuids.append(resolved_uuid)

        min_expected = max(1, int(len(created_user_ids) * 0.6))
        assert (
            len(actual_user_uuids) >= min_expected
        ), f"Should have at least {min_expected} user directories (60% of {len(created_user_ids)} created). Found resolved directories: {len(actual_user_uuids)}. Created users: {created_user_ids}. Resolved UUIDs: {actual_user_uuids}"

        # Use the backup manager from fixture (already has patches applied)
        # Create backup
        backup_path = self.backup_manager.create_backup("large_data_backup")

        # Verify backup was created successfully
        assert backup_path is not None
        assert os.path.exists(backup_path)

        # Verify user data and manifest inside the encrypted archive.
        with _open_encrypted_backup(backup_path) as archive:
            entries = archive.namelist()
            user_files = [entry for entry in entries if entry.startswith("users/")]
            assert user_files
            assert "manifest.json" in entries

    @pytest.mark.slow
    def test_backup_manager_error_handling_real_behavior(self):
        """Fail cleanly when an existing file blocks the backup directory."""
        backup_dir = Path(self.backup_dir)
        backup_dir.rmdir()
        backup_dir.write_text("existing file", encoding="utf-8")

        assert self.backup_manager.create_backup("error_test_backup") is None
        assert backup_dir.read_text(encoding="utf-8") == "existing file"

    def test_backup_manager_with_empty_user_directory_real_behavior(self, monkeypatch):
        """Create a valid backup with an empty user directory."""
        empty_users_dir = os.path.join(self.test_data_dir, "empty_users")
        os.mkdir(empty_users_dir)
        monkeypatch.setattr(core.config, "USER_INFO_DIR_PATH", empty_users_dir)

        # Create backup
        backup_path = self.backup_manager.create_backup(
            "empty_users_backup", include_config=False, include_logs=False
        )

        # Verify backup was created (even with no users)
        assert backup_path is not None
        assert os.path.exists(backup_path)

        # Verify the manifest records users as included, with no user files present.
        with _open_encrypted_backup(backup_path) as archive:
            manifest = json.loads(archive.read("manifest.json"))
            assert manifest["includes"]["users"] is True
            assert not any(name.startswith("users/") for name in archive.namelist())
