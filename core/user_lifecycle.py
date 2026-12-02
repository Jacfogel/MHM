"""Serialize user-scoped conversation work with privacy and account lifecycle actions."""

from __future__ import annotations

import threading
from collections import defaultdict
from typing import Any

from core.error_handling import ValidationError, handle_errors

_locks_guard = threading.Lock()
_user_locks: dict[str, threading.RLock] = defaultdict(threading.RLock)
_deleted_users: set[str] = set()


class _UserLifecycleContext:
    """Acquire and release one account's reentrant lifecycle lock."""

    # ERROR_HANDLING_EXCLUDE: Simple context-manager state initialization.
    def __init__(self, user_id: str) -> None:
        self.user_id = user_id
        self._lock: Any = None

    @handle_errors(
        "acquiring user lifecycle lock", user_friendly=False, re_raise=True
    )
    def __enter__(self) -> None:
        """Acquire the selected user's lock before lifecycle-sensitive work."""
        with _locks_guard:
            lock = _user_locks[self.user_id]
        lock.acquire()
        self._lock = lock

    @handle_errors(
        "releasing user lifecycle lock", user_friendly=False, re_raise=True
    )
    def __exit__(self, _exc_type, _exc_value, _traceback) -> bool:
        """Release the lock and allow exceptions from the protected operation through."""
        if self._lock is not None:
            self._lock.release()
            self._lock = None
        return False


@handle_errors("creating user lifecycle lock", user_friendly=False, re_raise=True)
def user_lifecycle_lock(user_id: str) -> _UserLifecycleContext:
    """Return a context manager for one account's lifecycle lock."""
    if not isinstance(user_id, str) or not user_id.strip():
        raise ValidationError("A non-empty user ID is required.")
    return _UserLifecycleContext(user_id)


@handle_errors("checking deleted account state", default_return=True)
def is_user_deleted(user_id: str) -> bool:
    """Report whether this process has completed deletion for the account ID."""
    if not isinstance(user_id, str) or not user_id.strip():
        return True
    with _locks_guard:
        return user_id in _deleted_users


@handle_errors("marking account deleted", user_friendly=False, re_raise=True)
def mark_user_deleted(user_id: str) -> None:
    """Block stale in-process work from recreating the deleted account's conversation files."""
    if not isinstance(user_id, str) or not user_id.strip():
        raise ValidationError("A non-empty user ID is required.")
    with _locks_guard:
        _deleted_users.add(user_id)


@handle_errors("marking account created", user_friendly=False, re_raise=True)
def mark_user_created(user_id: str) -> None:
    """Clear the process-local deletion guard after a new account is created."""
    if not isinstance(user_id, str) or not user_id.strip():
        raise ValidationError("A non-empty user ID is required.")
    with _locks_guard:
        _deleted_users.discard(user_id)
