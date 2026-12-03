"""Authenticated encryption helpers for MHM backup artifacts."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import core.config
from core.error_handling import ConfigurationError, DataError, handle_errors
from core.logger import get_component_logger

logger = get_component_logger("file_ops")

BACKUP_ENCRYPTION_ENV = "BACKUP_ENCRYPTION_KEY"
BACKUP_MAGIC = b"MHM-FERNET-BACKUP-v1\n"


@handle_errors("loading backup encryption key", re_raise=True)
def _get_fernet():
    """Build the backup-specific Fernet cipher; backups fail closed without it."""
    key = core.config.BACKUP_ENCRYPTION_KEY
    if not key:
        raise ConfigurationError(
            f"{BACKUP_ENCRYPTION_ENV} must be configured before creating or reading backups"
        )

    from cryptography.fernet import Fernet

    try:
        return Fernet(key.encode("utf-8"))
    except (TypeError, ValueError) as exc:
        raise ConfigurationError(
            f"{BACKUP_ENCRYPTION_ENV} is not a valid Fernet key"
        ) from exc


@handle_errors("encrypting backup payload", re_raise=True)
def encrypt_backup_payload(payload: bytes) -> bytes:
    """Encrypt and authenticate a complete in-memory backup payload."""
    if not isinstance(payload, bytes):
        raise DataError("Backup payload must be bytes")
    return BACKUP_MAGIC + _get_fernet().encrypt(payload)


@handle_errors("decrypting backup payload", re_raise=True)
def decrypt_backup_payload(payload: bytes) -> bytes:
    """Authenticate and decrypt a versioned MHM backup payload."""
    if not isinstance(payload, bytes) or not payload.startswith(BACKUP_MAGIC):
        raise DataError("Backup artifact has an unknown or invalid format")

    from cryptography.fernet import InvalidToken

    try:
        return _get_fernet().decrypt(payload[len(BACKUP_MAGIC) :])
    except InvalidToken as exc:
        raise DataError(
            "Backup authentication failed; the artifact is damaged or the key is incorrect"
        ) from exc


@handle_errors("writing encrypted backup artifact", re_raise=True)
def write_encrypted_backup(path: str | Path, encrypted_payload: bytes) -> str:
    """Write encrypted bytes atomically without overwriting an existing artifact."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise DataError(f"Backup artifact already exists: {target.name}")

    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            prefix=f".{target.name}.",
            suffix=".tmp",
            dir=target.parent,
            delete=False,
        ) as temp_file:
            temp_path = Path(temp_file.name)
            temp_file.write(encrypted_payload)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        # Recheck immediately before replace to avoid replacing a concurrently
        # created backup with the same name.
        if target.exists():
            raise DataError(f"Backup artifact already exists: {target.name}")
        if os.name == "nt":
            # Windows rename is atomic and fails rather than replacing an
            # existing destination, so it preserves the no-overwrite rule.
            os.rename(temp_path, target)
        else:
            # A same-directory hard link atomically claims the destination
            # without replacing an existing artifact on POSIX filesystems.
            os.link(temp_path, target)
            temp_path.unlink()
        temp_path = None
        return str(target)
    finally:
        if temp_path is not None:
            try:
                temp_path.unlink(missing_ok=True)
            except OSError:
                logger.exception(
                    "Could not remove incomplete encrypted backup staging file"
                )
