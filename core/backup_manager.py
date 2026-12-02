# backup_manager.py
"""
Backup management system for MHM.
Provides automatic backup creation, validation, and rollback capabilities.
"""

import os
import json
import shutil
import time
from datetime import datetime
from pathlib import Path

from core.logger import get_component_logger
import core.config
from core.error_handling import handle_errors
from core import get_all_user_ids
from core.time_utilities import (
    now_timestamp_filename,
    now_timestamp_full,
    TIMESTAMP_FULL,
    format_timestamp,
)

logger = get_component_logger("file_ops")
backup_logger = get_component_logger("main")

# Grace period before deleting directories under data/backups/ without manifest.json
# (manifest is written at end of BackupManager.create_backup; avoid removing in-progress dirs).
MANIFEST_LESS_BACKUP_GRACE_SECONDS = 3600


# devtools: ignore[facade-shims]: backup retention helper, not a legacy compatibility re-export
@handle_errors("cleaning up manifest-less backup directories", default_return=0)
def cleanup_manifest_less_backup_directories(
    backup_dir: str | Path | None = None,
    *,
    grace_seconds: int = MANIFEST_LESS_BACKUP_GRACE_SECONDS,
) -> int:
    """
    Remove backup directories under data/backups that lack manifest.json.

    Canonical BackupManager directory backups always include manifest.json.
    Legacy or failed partial directories are removed after grace_seconds (default 1 hour).
    """
    resolved_dir: str | Path = (
        backup_dir if backup_dir is not None else core.config.get_backups_dir()
    )
    backup_path = Path(resolved_dir)
    if not backup_path.is_dir():
        return 0

    now_ts = time.time()
    removed_count = 0
    for child in backup_path.iterdir():
        if not child.is_dir():
            continue
        if (child / "manifest.json").is_file():
            continue
        try:
            mtime = child.stat().st_mtime
        except OSError:
            continue
        if now_ts - mtime < grace_seconds:
            logger.debug(
                f"Skipping manifest-less backup directory (within grace period): {child}"
            )
            continue
        try:
            shutil.rmtree(child, ignore_errors=True)
            logger.info(f"Removed manifest-less backup directory: {child}")
            removed_count += 1
        except Exception as e:
            logger.warning(f"Failed to remove manifest-less backup {child}: {e}")
    return removed_count


DEFAULT_MAX_BACKUPS = 10
DEFAULT_WEEKLY_MAX_BACKUPS = 4
DEFAULT_BACKUP_RETENTION_DAYS = 30


# not_duplicate: weekly_backup_artifact_name
@handle_errors("checking if backup artifact is weekly", default_return=False)
def is_weekly_backup_artifact(file_path: str) -> bool:
    """Return True when a backup artifact name indicates weekly cadence."""
    return Path(file_path).name.startswith("weekly_backup_")


@handle_errors("parsing backup policy integer from environment", re_raise=True)
def _backup_policy_int(env_name: str, default: int) -> int:
    """Parse a backup-policy integer from the environment."""
    try:
        return int(os.getenv(env_name, str(default)))
    except (ValueError, TypeError):
        return default


@handle_errors("removing a backup artifact", re_raise=True)
def _remove_backup_artifact(file_path: str) -> bool:
    """Delete a zip file or directory backup artifact. Returns True if a delete was attempted."""
    if not os.path.exists(file_path):
        return False
    if Path(file_path).is_dir():
        shutil.rmtree(file_path, ignore_errors=True)
        return True
    os.remove(file_path)
    return True


@handle_errors("cleaning up old backup artifacts", default_return=False)
def cleanup_old_backup_artifacts(
    backup_dir: str | Path | None = None,
    *,
    max_backups: int | None = None,
    weekly_max_backups: int | None = None,
    backup_retention_days: int | None = None,
) -> bool:
    """
    Apply age and count retention to backup artifacts under backup_dir.

    Weekly backups are kept in a separate bucket from non-weekly backups.
    Manifest-less directories are always cleaned after managed artifacts.
    """
    resolved_dir = Path(
        backup_dir if backup_dir is not None else core.config.get_backups_dir()
    )
    if not resolved_dir.exists():
        return True

    keep_count = DEFAULT_MAX_BACKUPS if max_backups is None else max_backups
    weekly_keep = (
        _backup_policy_int("WEEKLY_BACKUP_MAX_KEEP", DEFAULT_WEEKLY_MAX_BACKUPS)
        if weekly_max_backups is None
        else weekly_max_backups
    )
    retention_days = (
        _backup_policy_int("BACKUP_RETENTION_DAYS", DEFAULT_BACKUP_RETENTION_DAYS)
        if backup_retention_days is None
        else backup_retention_days
    )

    backup_files: list[tuple[str, float]] = []
    now_ts = time.time()
    try:
        for file_path in resolved_dir.iterdir():
            is_zip = file_path.is_file() and file_path.suffix == ".zip"
            is_dir_backup = file_path.is_dir() and (file_path / "manifest.json").exists()
            if not (is_zip or is_dir_backup):
                continue
            try:
                backup_files.append((str(file_path), file_path.stat().st_mtime))
            except Exception:
                continue
    except Exception:
        return False

    removed_count = 0
    if backup_files:
        age_cutoff = now_ts - (retention_days * 24 * 3600)
        for file_path, mtime in list(backup_files):
            if mtime >= age_cutoff:
                continue
            try:
                if _remove_backup_artifact(file_path):
                    logger.info(
                        f"Removed backup by age (> {retention_days}d): {file_path}"
                    )
                    backup_files.remove((file_path, mtime))
                    removed_count += 1
            except Exception as e:
                logger.warning(f"Failed to remove old backup {file_path}: {e}")

        weekly_backups: list[tuple[str, float]] = []
        non_weekly_backups: list[tuple[str, float]] = []
        for file_path, mtime in backup_files:
            if is_weekly_backup_artifact(file_path):
                weekly_backups.append((file_path, mtime))
            else:
                non_weekly_backups.append((file_path, mtime))

        weekly_backups.sort(key=lambda item: item[1], reverse=True)
        non_weekly_backups.sort(key=lambda item: item[1], reverse=True)

        for file_path, _ in weekly_backups[weekly_keep:]:
            try:
                if _remove_backup_artifact(file_path):
                    logger.info(
                        f"Removed weekly backup by count (>{weekly_keep}): {file_path}"
                    )
                    removed_count += 1
            except Exception as e:
                logger.warning(
                    f"Failed to remove old weekly backup {file_path}: {e}"
                )

        for file_path, _ in non_weekly_backups[keep_count:]:
            try:
                if _remove_backup_artifact(file_path):
                    logger.info(
                        f"Removed backup by count (>{keep_count}): {file_path}"
                    )
                    removed_count += 1
            except Exception as e:
                logger.warning(f"Failed to remove old backup {file_path}: {e}")

    removed_count += cleanup_manifest_less_backup_directories(resolved_dir)
    if removed_count > 0:
        logger.info(f"Backup cleanup: removed {removed_count} old backup file(s)")
    return True


class BackupManager:
    """Manages automatic backups and rollback operations."""

    @handle_errors("initializing backup manager", default_return=None)
    def __init__(self):
        """
        Initialize the BackupManager with default settings.

        Sets up backup directory, maximum backup count, and ensures backup directory exists.
        """
        # Redirect backups under tests/data when in test mode
        self.backup_dir = core.config.get_backups_dir()
        self.ensure_backup_directory()
        # Keep last 10 non-weekly backups by default; also enforce age-based retention
        self.max_backups = DEFAULT_MAX_BACKUPS
        self.weekly_max_backups = _backup_policy_int(
            "WEEKLY_BACKUP_MAX_KEEP", DEFAULT_WEEKLY_MAX_BACKUPS
        )
        self.backup_retention_days = _backup_policy_int(
            "BACKUP_RETENTION_DAYS", DEFAULT_BACKUP_RETENTION_DAYS
        )
        # Backups are always directory-based; legacy BACKUP_FORMAT=zip support has been removed.
        self.backup_format = "directory"

    @handle_errors("ensuring backup directory exists", default_return=False)
    def ensure_backup_directory(self) -> bool:
        """
        Ensure backup directory exists with validation.

        Returns:
            bool: True if successful, False if failed
        """
        os.makedirs(self.backup_dir, exist_ok=True)
        logger.debug(f"Backup directory ensured: {self.backup_dir}")
        return True

    @handle_errors("setting up backup parameters", default_return=("", ""))
    def _create_backup__setup_backup(self, backup_name: str | None) -> tuple[str, str]:
        """Setup backup name and path parameters."""
        if not backup_name:
            timestamp = now_timestamp_filename()
            backup_name = f"mhm_backup_{timestamp}"
        backup_path = Path(self.backup_dir) / backup_name
        return backup_name, str(backup_path)

    @handle_errors("creating directory backup payload", default_return=False)
    def _create_backup__create_directory_payload(
        self,
        backup_dir_path: str,
        backup_name: str,
        include_users: bool,
        include_config: bool,
        include_logs: bool,
        include_code: bool = False,
    ) -> bool:
        """Create non-zipped directory backup payload."""
        backup_root = Path(backup_dir_path)
        if backup_root.exists():
            if backup_root.is_file():
                backup_root.unlink()
            else:
                shutil.rmtree(backup_root, ignore_errors=True)
        backup_root.mkdir(parents=True, exist_ok=True)

        if include_users:
            self._backup_user_data_to_directory(backup_root)
        if include_config:
            self._backup_config_files_to_directory(backup_root)
        if include_logs:
            self._backup_log_files_to_directory(backup_root)
        if include_code:
            self._backup_project_code_to_directory(backup_root)

        manifest = {
            "backup_name": backup_name,
            "created_at": now_timestamp_full(),
            "format": "directory",
            "includes": {
                "users": include_users,
                "config": include_config,
                "logs": include_logs,
                "code": include_code,
            },
            "system_info": {
                "total_users": len(get_all_user_ids()),
                "backup_size": "unknown",
            },
        }
        with open(backup_root / "manifest.json", "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)
        return True

    @handle_errors("cleaning up old backups", default_return=None)
    def _create_backup__cleanup_old_backups(self) -> None:
        """Clean up old backups by count and age."""
        self._cleanup_old_backups()

    @handle_errors("creating backup", default_return=None)
    def create_backup(
        self,
        backup_name: str | None = None,
        include_users: bool = True,
        include_config: bool = True,
        include_logs: bool = False,
        include_code: bool = False,
    ) -> str | None:
        """
        Create a comprehensive backup with validation.

        Returns:
            Optional[str]: Path to backup file, None if failed
        """
        # Validate inputs
        if backup_name is not None and not isinstance(backup_name, str):
            logger.error(f"Invalid backup_name type: {type(backup_name)}")
            return None

        if backup_name is not None and not backup_name.strip():
            logger.error("Empty backup_name provided")
            return None

        if not isinstance(include_users, bool):
            logger.error(f"Invalid include_users: {include_users}")
            return None

        if not isinstance(include_config, bool):
            logger.error(f"Invalid include_config: {include_config}")
            return None

        if not isinstance(include_logs, bool):
            logger.error(f"Invalid include_logs: {include_logs}")
            return None

        if not isinstance(include_code, bool):
            logger.error(f"Invalid include_code: {include_code}")
            return None
        """
        Create a comprehensive backup of the system.
        
        Args:
            backup_name: Custom name for the backup (auto-generated if None)
            include_users: Whether to include user data
            include_config: Whether to include configuration files
            include_logs: Whether to include log files
            include_code: Whether to include project code (Python files, etc.)
        
        Returns:
            Path to the backup file, or None if failed
        """
        backup_name, backup_path = self._create_backup__setup_backup(backup_name)
        created_ok = self._create_backup__create_directory_payload(
            backup_path,
            backup_name,
            include_users,
            include_config,
            include_logs,
            include_code,
        )
        if not created_ok:
            logger.error(f"Directory backup payload creation failed: {backup_path}")
            return None

        # Verify backup file was actually created before proceeding
        if not os.path.exists(backup_path):
            logger.error(f"Backup file was not created at {backup_path}")
            return None

        # Verify backup integrity
        is_valid, errors = self.validate_backup(backup_path)
        if not is_valid:
            logger.error(f"Backup verification failed: {errors}")
            # Don't delete the backup - it might still be useful, but log the errors
            logger.warning(
                f"Backup created but verification found issues: {backup_path}"
            )
        else:
            logger.info(f"Backup verified successfully: {backup_path}")

        created_backup_path = backup_path

        # Get backup size for logging
        try:
            backup_size = self._get_backup_artifact_size_bytes(created_backup_path)
            backup_size_mb = backup_size / (1024 * 1024)
            logger.info(f"Backup size: {backup_size_mb:.2f} MB")
        except Exception as e:
            logger.debug(f"Could not get backup size: {e}")

        self._create_backup__cleanup_old_backups()

        logger.info(f"Backup created successfully: {created_backup_path}")
        return created_backup_path

    @handle_errors("backing up user data to directory")
    def _backup_user_data_to_directory(self, backup_root: Path) -> None:
        """Backup all user data directories to a directory payload."""
        user_info_path = Path(core.config.USER_INFO_DIR_PATH)
        if not user_info_path.exists():
            logger.warning(
                f"User data directory does not exist: {core.config.USER_INFO_DIR_PATH}"
            )
            return
        users_target = backup_root / "users"
        users_target.mkdir(parents=True, exist_ok=True)
        for user_dir in user_info_path.iterdir():
            if not user_dir.is_dir():
                continue
            target = users_target / user_dir.name
            if target.exists():
                shutil.rmtree(target, ignore_errors=True)
            shutil.copytree(user_dir, target)

    @handle_errors("backing up config files to directory")
    def _backup_config_files_to_directory(self, backup_root: Path) -> None:
        """Backup configuration files to a directory payload."""
        # Runtime credentials belong in the deployment secret store, never in
        # an otherwise plaintext backup artifact.
        config_files = ["requirements.txt", "user_index.json"]
        target = backup_root / "config"
        target.mkdir(parents=True, exist_ok=True)
        base_data_path = Path(core.config.BASE_DATA_DIR)
        for config_file in config_files:
            config_path = base_data_path / config_file
            if config_path.exists() and config_path.is_file():
                shutil.copy2(config_path, target / config_file)

    @handle_errors("backing up log files to directory")
    def _backup_log_files_to_directory(self, backup_root: Path) -> None:
        """Backup log files to a directory payload."""
        from core.config import (
            LOG_MAIN_FILE,
            LOG_DISCORD_FILE,
            LOG_AI_FILE,
            LOG_USER_ACTIVITY_FILE,
            LOG_ERRORS_FILE,
        )
        log_files = [
            ("app.log", LOG_MAIN_FILE),
            ("discord.log", LOG_DISCORD_FILE),
            ("ai.log", LOG_AI_FILE),
            ("user_activity.log", LOG_USER_ACTIVITY_FILE),
            ("errors.log", LOG_ERRORS_FILE),
        ]
        target = backup_root / "logs"
        target.mkdir(parents=True, exist_ok=True)
        for log_name, log_path in log_files:
            if os.path.exists(log_path):
                shutil.copy2(log_path, target / log_name)

    @handle_errors("backing up project code to directory")
    def _backup_project_code_to_directory(self, backup_root: Path) -> None:
        """Backup project code files to a directory payload."""
        import core.config as config

        project_root = (
            Path(config.BASE_DATA_DIR).parent
            if hasattr(config, "BASE_DATA_DIR")
            else Path(".")
        )
        code_root = backup_root / "code"
        code_root.mkdir(parents=True, exist_ok=True)
        code_directories = [
            "core",
            "communication",
            "ai",
            "ui",
            "tasks",
            "user",
            "development_tools",
            "scripts",
            "resources",
            "styles",
        ]
        root_files = [
            "requirements.txt",
            "pyproject.toml",
            "README.md",
            "HOW_TO_RUN.md",
            "ARCHITECTURE.md",
            "DEVELOPMENT_WORKFLOW.md",
            "PROJECT_VISION.md",
            ".env.example",
        ]
        for root_file in root_files:
            file_path = project_root / root_file
            if file_path.exists() and file_path.is_file():
                target = code_root / root_file
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(file_path, target)
        for code_dir in code_directories:
            dir_path = project_root / code_dir
            if dir_path.exists() and dir_path.is_dir():
                for py_file in dir_path.rglob("*.py"):
                    if "test" in str(py_file) or "generated" in str(py_file):
                        continue
                    rel = py_file.relative_to(project_root)
                    target = code_root / rel
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(py_file, target)

    @handle_errors("checking directory backup path", default_return=False)
    def _is_directory_backup_path(self, file_path: Path) -> bool:
        """Return True when path is a backup directory with manifest."""
        return file_path.is_dir() and (file_path / "manifest.json").exists()

    @handle_errors("getting backup artifact size", default_return=0)
    def _get_backup_artifact_size_bytes(self, backup_path: str) -> int:
        """Return size in bytes for file or directory backup artifact."""
        path = Path(backup_path)
        if path.is_file():
            return path.stat().st_size
        if path.is_dir():
            total = 0
            for child in path.rglob("*"):
                if child.is_file():
                    total += child.stat().st_size
            return total
        return 0

    @handle_errors("cleaning up old backups")
    def _cleanup_old_backups(self) -> None:
        """Remove old backups by count and age retention policy."""
        cleanup_old_backup_artifacts(
            self.backup_dir,
            max_backups=self.max_backups,
            weekly_max_backups=self.weekly_max_backups,
            backup_retention_days=self.backup_retention_days,
        )

    # not_duplicate: weekly_backup_artifact_name
    @handle_errors("checking if backup artifact is weekly", default_return=False)
    def _is_weekly_backup_artifact(self, file_path: str) -> bool:
        """Return True when backup artifact name indicates weekly cadence."""
        return is_weekly_backup_artifact(file_path)

    @handle_errors("listing available backups", default_return=[])
    def list_backups(self) -> list[dict]:
        """List all available backups with metadata."""
        backups = []

        # Ensure backup directory exists
        backup_dir_path = Path(self.backup_dir)
        if not backup_dir_path.exists():
            logger.warning(f"Backup directory does not exist: {self.backup_dir}")
            return backups

        try:
            for file_path in backup_dir_path.iterdir():
                if self._is_directory_backup_path(file_path):
                    try:
                        backup_info = self._get_backup_info(str(file_path))
                        # Only include backups with valid info (non-empty dict)
                        if backup_info:
                            backups.append(backup_info)
                    except Exception as e:
                        logger.warning(
                            f"Failed to get info for backup {file_path.name}: {e}"
                        )
        except Exception as e:
            logger.error(f"Error listing backups from {self.backup_dir}: {e}")

        # Sort by creation time (newest first)
        backups.sort(key=lambda x: x.get("created_at", ""), reverse=True)
        return backups

    @handle_errors("getting backup info", default_return={})
    def _get_backup_info(self, backup_path: str) -> dict:
        """Get information about a specific backup."""
        try:
            backup_obj = Path(backup_path)
            if backup_obj.is_dir():
                manifest_path = backup_obj / "manifest.json"
                if manifest_path.exists():
                    with open(manifest_path, encoding="utf-8") as f:
                        manifest = json.load(f)
                    return {
                        "file_path": backup_path,
                        "file_name": backup_obj.name,
                        "file_size": self._get_backup_artifact_size_bytes(backup_path),
                        "created_at": manifest.get("created_at"),
                        "backup_name": manifest.get("backup_name"),
                        "includes": manifest.get("includes", {}),
                        "system_info": manifest.get("system_info", {}),
                    }
                created_at_dt = datetime.fromtimestamp(os.path.getmtime(backup_path))
                created_at = format_timestamp(created_at_dt, TIMESTAMP_FULL)
                return {
                    "file_path": backup_path,
                    "file_name": backup_obj.name,
                    "file_size": self._get_backup_artifact_size_bytes(backup_path),
                    "created_at": created_at,
                    "backup_name": backup_obj.name,
                    "includes": {},
                    "system_info": {},
                }
            # Zip backup format no longer supported; only directory backups are supported.
            logger.warning(
                f"Zip backup format no longer supported; skipping: {backup_obj.name}"
            )
            return {}
        except Exception as e:
            logger.error(f"Failed to read backup info for {backup_path}: {e}")
            return {}

    @handle_errors("restoring backup", default_return=False)
    def restore_backup(
        self, backup_path: str, restore_users: bool = True, restore_config: bool = False
    ) -> bool:
        """
        Restore backup with validation.

        Returns:
            bool: True if successful, False if failed
        """
        # Validate backup_path
        if not backup_path or not isinstance(backup_path, str):
            logger.error(f"Invalid backup_path: {backup_path}")
            return False

        if not backup_path.strip():
            logger.error("Empty backup_path provided")
            return False

        # Validate boolean parameters
        if not isinstance(restore_users, bool):
            logger.error(f"Invalid restore_users: {restore_users}")
            return False

        if not isinstance(restore_config, bool):
            logger.error(f"Invalid restore_config: {restore_config}")
            return False
        """
        Restore from a backup file.
        
        Args:
            backup_path: Path to the backup file
            restore_users: Whether to restore user data
            restore_config: Whether to restore configuration files
        
        Returns:
            True if restoration was successful, False otherwise
        """
        if not os.path.exists(backup_path):
            logger.error(f"Backup file not found: {backup_path}")
            return False

        source_backup_valid, source_backup_errors = self.validate_backup(backup_path)
        if not source_backup_valid:
            logger.error(
                "Restore aborted because the selected backup failed validation: "
                f"{source_backup_errors}"
            )
            return False

        try:
            # Create a temporary backup before restoration
            logger.info("Creating safety backup before restoration...")
            safety_backup = self.create_backup("pre_restore_safety_backup")
            if not safety_backup:
                logger.error("Restore aborted because the safety backup could not be created")
                return False
            safety_backup_valid, safety_backup_errors = self.validate_backup(
                safety_backup
            )
            if not safety_backup_valid:
                logger.error(
                    "Restore aborted because the safety backup failed validation: "
                    f"{safety_backup_errors}"
                )
                return False
            backup_obj = Path(backup_path)
            if backup_obj.is_dir():
                if restore_users:
                    self._restore_user_data_from_directory(backup_obj)
                if restore_config:
                    self._restore_config_files_from_directory(backup_obj)
                logger.info(f"Directory backup restored successfully from: {backup_path}")
                return True

            # Zip backup format no longer supported.
            logger.error(
                f"Zip backup format no longer supported; cannot restore: {backup_obj.name}"
            )
            return False

        except Exception as e:
            logger.error(f"Failed to restore backup: {e}")
            import traceback

            logger.error(f"Restore traceback: {traceback.format_exc()}")
            return False

    @handle_errors("restoring backup to isolated destination", default_return=False)
    def restore_backup_to_path(
        self,
        backup_path: str,
        destination: str,
        restore_users: bool = True,
        restore_config: bool = False,
    ) -> bool:
        """
        Restore backup contents into an isolated destination path.

        This API is non-destructive to active runtime data directories.
        """
        if not backup_path or not isinstance(backup_path, str):
            logger.error(f"Invalid backup_path: {backup_path}")
            return False
        if not destination or not isinstance(destination, str):
            logger.error(f"Invalid destination: {destination}")
            return False
        if not isinstance(restore_users, bool):
            logger.error(f"Invalid restore_users: {restore_users}")
            return False
        if not isinstance(restore_config, bool):
            logger.error(f"Invalid restore_config: {restore_config}")
            return False
        if not os.path.exists(backup_path):
            logger.error(f"Backup file not found: {backup_path}")
            return False

        is_valid, errors = self.validate_backup(backup_path)
        if not is_valid:
            logger.error(f"Backup validation failed for isolated restore: {errors}")
            return False

        destination_path = Path(destination).resolve()
        destination_path.mkdir(parents=True, exist_ok=True)

        extracted_total = 0
        backup_obj = Path(backup_path)
        if backup_obj.is_dir():
            if restore_users:
                extracted_total += self._copy_directory_prefix_to_destination(
                    backup_obj, prefix="users", destination=destination_path
                )
            if restore_config:
                extracted_total += self._copy_directory_prefix_to_destination(
                    backup_obj, prefix="config", destination=destination_path
                )
        else:
            # Zip backup format no longer supported.
            logger.error(
                f"Zip backup format no longer supported; cannot restore: {backup_obj.name}"
            )
            return False
        if extracted_total <= 0:
            logger.warning(
                "Isolated restore completed but no files were extracted from backup"
            )
        logger.info(
            f"Isolated restore completed successfully: {backup_path} -> {destination_path} ({extracted_total} files)"
        )
        return True

    @handle_errors("restoring user data from directory")
    def _restore_user_data_from_directory(self, backup_root: Path) -> None:
        """Restore user data from directory backup."""
        base_dir = Path(core.config.BASE_DATA_DIR)
        user_info_path = Path(core.config.USER_INFO_DIR_PATH)
        if user_info_path.exists():
            shutil.rmtree(user_info_path, ignore_errors=True)
        self._restore_backup_subdirectory(backup_root, "users", base_dir)

    @handle_errors("restoring config files from directory")
    def _restore_config_files_from_directory(self, backup_root: Path) -> None:
        """Restore config files from directory backup."""
        base_dir = Path(core.config.BASE_DATA_DIR)
        self._restore_backup_subdirectory(backup_root, "config", base_dir)

    @handle_errors("restoring backup subdirectory")
    def _restore_backup_subdirectory(
        self, backup_root: Path, subdirectory: str, base_dir: Path
    ) -> None:
        """Restore one top-level backup subdirectory into the data directory."""
        base_dir.mkdir(parents=True, exist_ok=True)
        source = backup_root / subdirectory
        if not source.exists() or not source.is_dir():
            return
        target = base_dir / subdirectory
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(source, target)

    @handle_errors("copying directory prefix to destination", default_return=0)
    def _copy_directory_prefix_to_destination(
        self, backup_root: Path, prefix: str, destination: Path
    ) -> int:
        """Copy files from backup_root/<prefix> to destination/<prefix>."""
        source_root = backup_root / prefix
        if not source_root.exists() or not source_root.is_dir():
            return 0
        copied = 0
        destination = destination.resolve()
        for source_file in source_root.rglob("*"):
            if not source_file.is_file():
                continue
            rel = source_file.relative_to(source_root)
            target = (destination / prefix / rel).resolve()
            if destination not in target.parents and target != destination:
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, target)
            copied += 1
        return copied

    @handle_errors("checking backup file exists", default_return=False)
    def _validate_backup__check_file_exists(
        self, backup_path: str, errors: list[str]
    ) -> bool:
        """Check if the backup file exists and add error if not."""
        if not os.path.exists(backup_path):
            errors.append(f"Backup file not found: {backup_path}")
            return False
        return True

    @handle_errors("validating directory backup", default_return=[])
    def _validate_backup__validate_directory_backup(self, backup_path: str) -> list[str]:
        """Validate directory backup integrity and contents."""
        errors: list[str] = []
        backup_root = Path(backup_path)
        if not backup_root.is_dir():
            errors.append(f"Backup directory not found: {backup_path}")
            return errors
        manifest_path = backup_root / "manifest.json"
        if not manifest_path.exists():
            errors.append("Backup missing manifest.json")
            return errors
        try:
            with open(manifest_path, encoding="utf-8") as f:
                manifest = json.load(f)
            if not manifest.get("created_at"):
                errors.append("Manifest missing creation timestamp")
            if not manifest.get("backup_name"):
                errors.append("Manifest missing backup name")
            includes = manifest.get("includes", {})
            if includes.get("users", False):
                users_root = backup_root / "users"
                has_user_files = users_root.exists() and any(
                    p.is_file() for p in users_root.rglob("*")
                )
                if not has_user_files:
                    errors.append(
                        "Backup manifest indicates users should be included but no user data found"
                    )
        except json.JSONDecodeError:
            errors.append("Manifest.json is not valid JSON")
        except Exception as e:
            errors.append(f"Failed to read directory backup manifest: {e}")
        return errors

    @handle_errors("validating backup", default_return=(False, ["Validation failed"]))
    def validate_backup(self, backup_path: str) -> tuple[bool, list[str]]:
        """
        Validate a backup file for integrity and completeness.

        Args:
            backup_path: Path to the backup file

        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []

        # Check if backup file exists
        if not self._validate_backup__check_file_exists(backup_path, errors):
            return False, errors

        backup_obj = Path(backup_path)
        if backup_obj.is_dir():
            dir_errors = self._validate_backup__validate_directory_backup(backup_path)
            errors.extend(dir_errors)
        else:
            errors.append(
                "Zip backup format no longer supported; only directory backups are supported."
            )

        return len(errors) == 0, errors


# Global backup manager instance
backup_manager = BackupManager()


# Convenience functions for easy access
@handle_errors("creating automatic backup", default_return=None)
def create_automatic_backup(operation_name: str = "automatic") -> str | None:
    """
    Create an automatic backup before major operations.

    Args:
        operation_name: Name of the operation being performed

    Returns:
        Path to the backup file, or None if failed
    """
    timestamp = now_timestamp_filename()
    backup_name = f"auto_{operation_name}_{timestamp}"

    logger.info(f"Creating automatic backup: {backup_name}")
    return backup_manager.create_backup(backup_name)


@handle_errors("validating user index", default_return=False)
def _validate_system_state__validate_user_index() -> bool:
    """Validate the user index file and corresponding user directories."""
    user_index_path = Path(core.config.BASE_DATA_DIR) / "user_index.json"
    if not user_index_path.exists():
        return True  # Missing index is not an error, just means no users yet

    from core.file_locking import file_lock

    with file_lock(str(user_index_path), timeout=10.0), open(
        user_index_path, encoding="utf-8"
    ) as f:
        user_index = json.load(f)

    # Validate user index structure
    if not isinstance(user_index, dict):
        logger.error("User index is not a dictionary")
        return False

    # Check if UUID values in index have corresponding directories
    # Index now uses flat lookups: username/email/discord/phone → UUID
    # Extract unique UUIDs from the index values
    user_ids = set()
    for key, value in user_index.items():
        # Skip metadata keys
        if key in ["last_updated"]:
            continue
        # Check if value looks like a UUID (flat lookup mapping)
        if isinstance(value, str) and len(value) > 20:
            user_ids.add(value)

    # Verify each user ID has a directory
    user_info_path = Path(core.config.USER_INFO_DIR_PATH)
    for user_id in user_ids:
        user_dir = user_info_path / user_id
        if not user_dir.exists():
            logger.warning(f"User directory missing for indexed user: {user_id}")

    return True


@handle_errors("ensuring user data directory exists", default_return=False)
def _validate_system_state__ensure_user_data_directory() -> bool:
    """Ensure the user data directory exists, creating it if necessary."""
    if not os.path.exists(core.config.USER_INFO_DIR_PATH):
        os.makedirs(core.config.USER_INFO_DIR_PATH, exist_ok=True)
        logger.warning("User data directory was missing; created during validation")

    return True


@handle_errors("validating system state", default_return=False)
def validate_system_state() -> bool:
    """
    Validate the current system state for consistency.

    Returns:
        True if system is in a valid state, False otherwise
    """
    try:
        # Validate user index and directories
        if not _validate_system_state__validate_user_index():
            return False

        # Ensure user data directory exists
        if not _validate_system_state__ensure_user_data_directory():
            return False

        logger.info("System state validation completed successfully")
        return True

    except Exception as e:
        logger.error(f"System state validation failed: {e}")
        return False


@handle_errors("performing safe operation", default_return=False)
def perform_safe_operation(operation_func, *args, **kwargs) -> bool:
    """
    Perform an operation with automatic backup and rollback capability.

    Args:
        operation_func: Function to perform
        *args: Arguments for the operation function
        **kwargs: Keyword arguments for the operation function

    Returns:
        True if operation succeeded, False if it failed and was rolled back
    """
    # Create backup before operation
    backup_path = create_automatic_backup("safe_operation")
    if not backup_path:
        logger.error("Failed to create backup before safe operation")
        return False

    try:
        # Perform the operation
        result = operation_func(*args, **kwargs)

        # Validate system state after operation
        if not validate_system_state():
            logger.error("System state invalid after operation, rolling back...")
            backup_manager.restore_backup(backup_path)
            return False

        logger.info("Safe operation completed successfully")
        return result

    except Exception as e:
        logger.error(f"Operation failed, rolling back: {e}")
        backup_manager.restore_backup(backup_path)
        return False
