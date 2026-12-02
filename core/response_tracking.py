"""Generic response tracking utilities.

Check-in persistence lives in ``checkins.checkin_data_manager``. This module keeps
chat-interaction storage and generic response logs in core.
"""

from __future__ import annotations

import hashlib
import json
import uuid
from typing import Any

from core import get_user_data
from core.error_handling import handle_errors
from core.file_operations import get_user_file_path, load_json_data, save_json_data
from core.logger import get_component_logger
from core.time_utilities import now_timestamp_full

logger = get_component_logger("user_activity")
tracking_logger = get_component_logger("user_activity")


@handle_errors("getting response log filename", default_return="response_log.json")
def _get_response_log_filename(response_type: str) -> str:
    """Get the filename for a response log type."""
    filename_mapping = {
        "checkin": "checkin_log.json",
        "chat_interaction": "chat_interaction_log.json",
    }
    return filename_mapping.get(response_type, f"{response_type}_log.json")


@handle_errors("storing user response")
def store_user_response(
    user_id: str, response_data: dict[str, Any], response_type: str = "checkin"
) -> None:
    """Store a generic user response, delegating check-ins to the check-in domain."""
    if response_type == "checkin":
        from checkins.checkin_data_manager import store_checkin_response

        store_checkin_response(user_id, response_data)
        return

    if response_type == "chat_interaction":
        log_file = get_user_file_path(user_id, "chat_interactions")
    else:
        log_file = get_user_file_path(user_id, f"{response_type}_log")

    from core.profile_v2_io import (
        prepare_profile_raw_on_load,
        wrap_chat_interactions_for_save,
    )

    raw = load_json_data(log_file)
    existing_data = prepare_profile_raw_on_load("chat_interactions", raw)
    if not isinstance(existing_data, list):
        existing_data = []
    if "timestamp" not in response_data:
        response_data["timestamp"] = now_timestamp_full()

    existing_data.append(response_data)

    save_json_data(wrap_chat_interactions_for_save(existing_data), log_file)
    logger.debug(f"Stored {response_type} response for user {user_id}")


@handle_errors("storing chat interaction")
def store_chat_interaction(
    user_id: str, user_message: str, ai_response: str, context_used: bool = False
) -> None:
    """Store a chat interaction between user and AI."""
    from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

    with user_lifecycle_lock(user_id):
        if is_user_deleted(user_id) or not conversation_memory_enabled(user_id):
            return
        response_data = {
            "interaction_id": uuid.uuid4().hex,
            "user_message": user_message,
            "ai_response": ai_response,
            "context_used": context_used,
            "message_length": len(user_message),
            "response_length": len(ai_response),
            "timestamp": now_timestamp_full(),
        }
        store_user_response(user_id, response_data, "chat_interaction")
        logger.info(
            "Stored chat interaction response",
            user_id=user_id,
            message_length=len(user_message),
            response_length=len(ai_response),
            context_used=context_used,
        )


@handle_errors("getting recent responses", default_return=[])
def get_recent_responses(
    user_id: str, response_type: str = "checkin", limit: int = 5
) -> list[dict[str, Any]]:
    """Get recent responses for a user."""
    if response_type == "checkin":
        from checkins.checkin_data_manager import get_recent_checkins

        return get_recent_checkins(user_id, limit=limit)

    from core.profile_v2_io import prepare_profile_raw_on_load

    if response_type == "chat_interaction":
        from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

        with user_lifecycle_lock(user_id):
            if is_user_deleted(user_id) or not conversation_memory_enabled(user_id):
                return []
            log_file = get_user_file_path(user_id, "chat_interactions")
            raw = load_json_data(log_file)
            data = prepare_profile_raw_on_load("chat_interactions", raw)
            if not isinstance(data, list):
                return []
            return sorted(
                data, key=_get_response_timestamp_for_sorting, reverse=True
            )[:limit]

    log_file = get_user_file_path(user_id, f"{response_type}_log")
    raw = load_json_data(log_file)
    data = prepare_profile_raw_on_load("chat_interactions", raw)
    if not isinstance(data, list):
        return []
    return sorted(data, key=_get_response_timestamp_for_sorting, reverse=True)[:limit]


@handle_errors("getting recent chat interactions", default_return=[])
def get_recent_chat_interactions(user_id: str, limit: int = 10) -> list[dict[str, Any]]:
    """Get recent chat interactions for a user."""
    from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

    with user_lifecycle_lock(user_id):
        if is_user_deleted(user_id) or not conversation_memory_enabled(user_id):
            return []
        return get_recent_responses(user_id, "chat_interaction", limit)


@handle_errors("checking conversation-memory setting", default_return=True)
def conversation_memory_enabled(user_id: str) -> bool:
    """Read the account's persistent conversation-memory choice; old accounts default on."""
    if not isinstance(user_id, str) or not user_id.strip():
        return False
    from core import get_user_data

    preferences = get_user_data(user_id, "preferences").get("preferences") or {}
    return preferences.get("conversation_memory_enabled") is not False


@handle_errors("listing saved conversation memory", default_return={"items": [], "revision": ""})
def list_chat_memory(user_id: str) -> dict[str, Any]:
    """Return all editable saved turns and a revision for safe concurrent changes."""
    from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

    with user_lifecycle_lock(user_id):
        if is_user_deleted(user_id) or not conversation_memory_enabled(user_id):
            return {"items": [], "revision": _chat_memory_revision([]), "enabled": False}
        items = get_recent_responses(user_id, "chat_interaction", limit=1_000_000)
        normalized = []
        for index, raw in enumerate(items):
            if not isinstance(raw, dict):
                continue
            item = dict(raw)
            if not item.get("interaction_id"):
                seed = json.dumps(
                    [index, item.get("timestamp"), item.get("user_message"), item.get("ai_response")],
                    ensure_ascii=False,
                    separators=(",", ":"),
                )
                item["interaction_id"] = "legacy-" + hashlib.sha256(seed.encode()).hexdigest()[:32]
            normalized.append(item)
        return {
            "items": normalized,
            "revision": _chat_memory_revision(normalized),
            "enabled": True,
        }


@handle_errors("updating saved conversation memory", default_return=False)
def update_chat_memory(
    user_id: str,
    interaction_id: str,
    *,
    revision: str,
    user_message: str | None = None,
    ai_response: str | None = None,
    delete: bool = False,
) -> dict[str, Any] | None:
    """Edit or delete one owned conversation turn if its snapshot is still current."""
    from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

    with user_lifecycle_lock(user_id):
        snapshot = list_chat_memory(user_id)
        if (
            is_user_deleted(user_id)
            or not snapshot["enabled"]
            or snapshot["revision"] != revision
        ):
            return None
        items = snapshot["items"]
        match = next(
            (index for index, item in enumerate(items) if item["interaction_id"] == interaction_id),
            None,
        )
        if match is None:
            return None
        if delete:
            items.pop(match)
        else:
            if (
                not isinstance(user_message, str)
                or not user_message.strip()
                or len(user_message) > 2000
                or not isinstance(ai_response, str)
                or not ai_response.strip()
                or len(ai_response) > 4000
            ):
                return None
            item = items[match]
            item["user_message"] = user_message.strip()
            item["ai_response"] = ai_response.strip()
            item["message_length"] = len(item["user_message"])
            item["response_length"] = len(item["ai_response"])
        if not _replace_chat_interactions(user_id, items):
            return None
        if not _invalidate_chat_context(user_id):
            return None
        return list_chat_memory(user_id)


@handle_errors("clearing saved conversation memory", default_return=False)
def clear_chat_memory(user_id: str) -> bool:
    """Erase canonical chat interactions and invalidate their derived AI state."""
    from core.user_lifecycle import is_user_deleted, user_lifecycle_lock

    with user_lifecycle_lock(user_id):
        if is_user_deleted(user_id):
            return False
        if not _replace_chat_interactions(user_id, []):
            return False
        return _invalidate_chat_context(user_id)


@handle_errors("replacing saved chat interactions", default_return=False)
def _replace_chat_interactions(user_id: str, interactions: list[dict[str, Any]]) -> bool:
    """Persist a complete per-user conversation list through the core storage API."""
    import os

    from core.config import get_user_data_dir
    from core.file_operations import get_user_file_path, save_json_data
    from core.profile_v2_io import wrap_chat_interactions_for_save

    if not os.path.isdir(get_user_data_dir(user_id)):
        return False
    path = get_user_file_path(user_id, "chat_interactions")
    return bool(save_json_data(wrap_chat_interactions_for_save(interactions), path))


@handle_errors("invalidating derived conversation context", default_return=False)
def _invalidate_chat_context(user_id: str) -> bool:
    """Remove cached and in-process context derived from the changed conversation."""
    from ai.context.lifecycle import clear_user_ai_state

    return bool(clear_user_ai_state(user_id))


@handle_errors("hashing saved conversation memory", default_return="")
def _chat_memory_revision(items: list[dict[str, Any]]) -> str:
    """Hash the full saved conversation to reject stale self-service mutations."""
    encoded = json.dumps(items, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


# duplicate_functions_exclude: field-specific wrapper; see core.time_utilities.timestamp_sort_key_from_dict.
@handle_errors("getting response timestamp for sorting", default_return=0.0)
def _get_response_timestamp_for_sorting(item: Any) -> float:
    from core.time_utilities import timestamp_sort_key_from_dict

    return timestamp_sort_key_from_dict(item, "timestamp")


@handle_errors("checking if automated messages enabled", default_return=False)
def is_automated_messages_enabled(user_id: str) -> bool:
    """Check if automated outbound messages are enabled for a user."""
    from messages.message_data_manager import is_automated_messages_enabled as _enabled

    return _enabled(user_id)


@handle_errors("getting user info for tracking", default_return={})
def get_user_info_for_tracking(user_id: str) -> dict[str, Any]:
    """Get user information for response tracking."""
    try:
        user_data_result = get_user_data(user_id, "account")
        user_account = user_data_result.get("account")
        prefs_result = get_user_data(user_id, "preferences")
        user_preferences = prefs_result.get("preferences")
        context_result = get_user_data(user_id, "context")
        user_context = context_result.get("context")

        if not user_account:
            return {}

        return {
            "user_id": user_id,
            "preferred_name": (
                user_context.get("preferred_name", "") if user_context else ""
            ),
            "categories": (
                user_preferences.get("categories", []) if user_preferences else []
            ),
            "messaging_service": (
                user_preferences.get("channel", {}).get("type", "")
                if user_preferences
                else ""
            ),
            "created_at": user_account.get("created_at", ""),
            "last_updated": user_account.get("last_updated", ""),
        }
    except Exception as e:
        logger.error(f"Error getting user info for tracking {user_id}: {e}")
        return {}


@handle_errors("tracking user response", default_return=None)
def track_user_response(user_id: str, category: str, response_data: dict[str, Any]) -> None:
    """Track a user's response to a message."""
    try:
        user_data_result = get_user_data(user_id, "account")
        user_account = user_data_result.get("account")
        if not user_account:
            logger.error(f"User account not found for tracking: {user_id}")
            return

        if category == "chat_interaction":
            user_message = response_data.get("user_message", "")
            ai_response = response_data.get("ai_response", "")
            context_used = response_data.get("context_used", False)
            store_chat_interaction(user_id, user_message, ai_response, context_used)
        else:
            store_user_response(user_id, response_data, category)

        logger.info(f"Tracked {category} response for user {user_id}")

    except Exception as e:
        logger.error(f"Error tracking user response: {e}")
