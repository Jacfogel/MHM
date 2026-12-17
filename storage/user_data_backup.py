"""Per-user backup, export, and complete deletion (ops/admin)."""

from __future__ import annotations

import json
import io
import os
import shutil
import zipfile
from pathlib import Path
from typing import Any

from core.config import BASE_DATA_DIR, get_backups_dir
from core.backup_encryption import encrypt_backup_payload, write_encrypted_backup
from core.error_handling import handle_errors
from core.file_operations import get_user_data_dir, get_user_file_path, load_json_data
from core.logger import get_component_logger
from core.time_utilities import now_timestamp_filename, now_timestamp_full
from storage.user_data_index import remove_from_index
from storage.user_data_user_info import (
    get_user_info_for_data_manager,
    get_user_message_files,
)

logger = get_component_logger("main")


@handle_errors("resolving backup directory", re_raise=True)
def _backup_dir(backup_dir: str | None = None) -> str:
    """Return the backup directory path, creating it if needed."""
    dest = backup_dir or get_backups_dir()
    os.makedirs(dest, exist_ok=True)
    return dest


def backup_inventory() -> dict[str, int] | None:
    """Count local backup artifacts without creating directories or decrypting data."""
    counts = {"full": 0, "user": 0, "directories": 0, "empty": 0}
    try:
        for entry in Path(get_backups_dir()).iterdir():
            if entry.is_symlink():
                continue
            if entry.is_dir() and (entry / "manifest.json").is_file():
                counts["directories"] += 1
            elif entry.is_file():
                if entry.suffix == ".mhmenc":
                    kind = "full"
                elif entry.name.startswith("user_backup_") and entry.name.endswith(".zip.enc"):
                    kind = "user"
                else:
                    continue
                counts[kind if entry.stat().st_size else "empty"] += 1
        return counts
    except OSError:
        return None


# not_duplicate: user_data_manager_api
@handle_errors("backing up user data", default_return="")
def backup_user_data(
    user_id: str, include_messages: bool = True, backup_dir: str | None = None
) -> str:
    """
    Create a complete backup of user's data with validation.

    Returns:
        str: Path to backup file, empty string if failed
    """
    if not user_id or not isinstance(user_id, str):
        logger.error(f"Invalid user_id: {user_id}")
        return ""

    if not user_id.strip():
        logger.error("Empty user_id provided")
        return ""

    if Path(user_id).name != user_id or "/" in user_id or "\\" in user_id:
        logger.error("Invalid user_id for backup filename")
        return ""

    if not isinstance(include_messages, bool):
        logger.error(f"Invalid include_messages: {include_messages}")
        return ""

    try:
        dest = _backup_dir(backup_dir)
        timestamp = now_timestamp_filename()
        backup_filename = f"user_backup_{user_id}_{timestamp}.zip.enc"
        backup_path = str(Path(dest) / backup_filename)
        Path(dest).mkdir(parents=True, exist_ok=True)

        archive_buffer = io.BytesIO()
        with zipfile.ZipFile(archive_buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
            added_files = set()
            user_dir = Path(get_user_data_dir(user_id))
            if user_dir.exists():
                for file_path in user_dir.rglob("*"):
                    if file_path.is_file():
                        arcname = os.path.relpath(str(file_path), BASE_DATA_DIR)
                        if arcname not in added_files:
                            zipf.write(str(file_path), arcname)
                            added_files.add(arcname)

            if include_messages:
                message_files = get_user_message_files(user_id)
                for _category, file_path in message_files.items():
                    if os.path.exists(file_path):
                        arcname = os.path.relpath(file_path, BASE_DATA_DIR)
                        if arcname not in added_files:
                            zipf.write(file_path, arcname)
                            added_files.add(arcname)

            metadata = {
                "user_id": user_id,
                "backup_date": now_timestamp_full(),
                "backup_type": "complete",
                "includes_messages": include_messages,
                "files_backed_up": zipf.namelist(),
            }
            zipf.writestr("backup_metadata.json", json.dumps(metadata, indent=2))

        encrypted_payload = encrypt_backup_payload(archive_buffer.getvalue())
        written_path = write_encrypted_backup(backup_path, encrypted_payload)
        logger.info(f"Encrypted user backup created: {written_path}")
        return written_path
    except Exception as e:
        logger.error(f"Error creating backup for user {user_id}: {e}")
        return ""


# not_duplicate: user_data_manager_api
@handle_errors("exporting user data", default_return={})
def export_user_data(user_id: str, export_format: str = "json") -> dict[str, Any]:
    """Export all user data to a structured format with validation."""
    if not user_id or not isinstance(user_id, str):
        logger.error(f"Invalid user_id: {user_id}")
        return {}

    if not user_id.strip():
        logger.error("Empty user_id provided")
        return {}

    if not export_format or not isinstance(export_format, str):
        logger.error(f"Invalid export_format: {export_format}")
        return {}

    if export_format not in ["json", "csv", "yaml"]:
        logger.error(f"Unsupported export_format: {export_format}")
        return {}

    export_data: dict[str, Any] = {
        "user_id": user_id,
        "export_date": now_timestamp_full(),
        "profile": {},
        "preferences": {},
        "schedules": {},
        "messages": {},
        "sent_messages": {},
        "logs": {},
    }

    user_info = get_user_info_for_data_manager(user_id)
    if user_info:
        export_data["profile"] = user_info

    prefs_file = get_user_file_path(user_id, "preferences")
    if os.path.exists(prefs_file):
        export_data["preferences"] = load_json_data(prefs_file) or {}

    schedules_file = get_user_file_path(user_id, "schedules")
    if os.path.exists(schedules_file):
        export_data["schedules"] = load_json_data(schedules_file) or {}

    message_files = get_user_message_files(user_id)
    for category, file_path in message_files.items():
        if os.path.exists(file_path):
            export_data["messages"][category] = load_json_data(file_path) or {}

    sent_file = get_user_file_path(user_id, "sent_messages")
    if os.path.exists(sent_file):
        export_data["sent_messages"] = load_json_data(sent_file) or {}

    export_data["sent_message_archives"] = {}
    archive_root = Path(sent_file).parent
    for archive_path in sorted(archive_root.glob("**/sent_messages_archive_*.json")):
        export_data["sent_message_archives"][str(archive_path.relative_to(archive_root))] = load_json_data(str(archive_path)) or {}

    for log_type in ["checkins", "chat_interactions"]:
        log_file = get_user_file_path(user_id, log_type)
        if os.path.exists(log_file):
            export_data["logs"][log_type] = load_json_data(log_file) or []

    from storage.phone_state_lifecycle import existing_phone_states

    export_data["phone_channels"] = {name: state.export_user(user_id) for name, state in existing_phone_states().items()}
    logger.info(f"User data exported for user {user_id}")
    return export_data


# not_duplicate: delete_user_completely
@handle_errors("deleting user completely", default_return=False)
def delete_user_completely(
    user_id: str,
    create_backup: bool = True,
    backup_dir: str | None = None,
    index_file: str | None = None,
) -> bool:
    """Delete one account after its in-flight cross-channel work has finished."""
    from core.user_lifecycle import mark_user_deleted, user_lifecycle_lock

    try:
        with user_lifecycle_lock(user_id):
            deleted = _delete_user_completely_locked(
                user_id,
                create_backup=create_backup,
                backup_dir=backup_dir,
                index_file=index_file,
            )
            if deleted:
                mark_user_deleted(user_id)
            return deleted
    except (TypeError, ValueError):
        logger.error("Invalid user ID for account deletion")
        return False


@handle_errors("deleting user data under lifecycle lock", default_return=False)
def _delete_user_completely_locked(
    user_id: str,
    create_backup: bool = True,
    backup_dir: str | None = None,
    index_file: str | None = None,
) -> bool:
    """Completely remove all traces of a user from the system with validation."""
    if not user_id or not isinstance(user_id, str):
        logger.error(f"Invalid user_id: {user_id}")
        return False

    if not user_id.strip():
        logger.error("Empty user_id provided")
        return False

    if not isinstance(create_backup, bool):
        logger.error(f"Invalid create_backup: {create_backup}")
        return False

    if create_backup:
        backup_path = backup_user_data(user_id, include_messages=True, backup_dir=backup_dir)
        if not backup_path:
            return False

    # Collect paths and index identities before deleting the account document.
    message_files = get_user_message_files(user_id)
    from storage.phone_state_lifecycle import existing_phone_states
    for state in existing_phone_states().values():
        state.delete_user(user_id)
    if not remove_from_index(user_id, index_file=index_file):
        return False
    user_dir = Path(get_user_data_dir(user_id)).resolve()
    for file_path in message_files.values():
        path = Path(file_path).resolve()
        if path.exists() and user_dir not in path.parents:
            path.unlink()
    if user_dir.exists():
        shutil.rmtree(user_dir)
    from storage.user_data_read import clear_user_caches
    clear_user_caches(user_id)
    logger.info("Account deletion finished")
    return True
