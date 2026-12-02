"""Self-service controls for persistent conversational memory."""

from __future__ import annotations

from threading import Event, Thread
from types import SimpleNamespace

import pytest

from communication.communication_channels.website import inbox
from core.response_tracking import (
    get_recent_chat_interactions,
    get_recent_responses,
    list_chat_memory,
    store_chat_interaction,
    update_chat_memory,
)

pytestmark = [pytest.mark.unit, pytest.mark.storage]


def test_memory_entries_are_revision_checked_and_editable(mock_user_data, monkeypatch):
    user_id = mock_user_data["user_id"]
    monkeypatch.setattr("core.response_tracking._invalidate_chat_context", lambda _: True)
    store_chat_interaction(user_id, "First question", "First answer")
    store_chat_interaction(user_id, "Second question", "Second answer")

    snapshot = list_chat_memory(user_id)
    first = next(item for item in snapshot["items"] if item["user_message"] == "First question")
    edited = update_chat_memory(
        user_id,
        first["interaction_id"],
        revision=snapshot["revision"],
        user_message="Corrected question",
        ai_response="Corrected answer",
    )

    assert edited is not None
    assert any(item["user_message"] == "Corrected question" for item in edited["items"])
    assert update_chat_memory(
        user_id,
        first["interaction_id"],
        revision=snapshot["revision"],
        delete=True,
    ) is None

    current = list_chat_memory(user_id)
    second = next(item for item in current["items"] if item["user_message"] == "Second question")
    deleted = update_chat_memory(
        user_id, second["interaction_id"], revision=current["revision"], delete=True
    )
    assert deleted is not None
    assert [item["user_message"] for item in deleted["items"]] == ["Corrected question"]


def test_clear_memory_removes_chat_copies_but_keeps_website_deliveries(
    mock_user_data, monkeypatch
):
    user_id = mock_user_data["user_id"]
    monkeypatch.setattr("core.response_tracking._invalidate_chat_context", lambda _: True)
    store_chat_interaction(user_id, "Private question", "Private answer")
    assert inbox.deliver_to_website(user_id, "Daily reminder", "motivational")
    assert inbox.append_website_chat_exchange(user_id, "Private question", "Private answer")

    from core.web_privacy import _clear_account_conversation

    assert _clear_account_conversation(user_id) is True
    assert list_chat_memory(user_id)["items"] == []
    assert get_recent_chat_interactions(user_id) == []
    assert get_recent_responses(user_id, "chat_interaction") == []
    assert inbox.list_website_chat_turns(user_id) == []
    assert [item["text"] for item in inbox.list_website_messages(user_id)] == [
        "Daily reminder"
    ]


def test_disabling_memory_clears_history_and_suppresses_future_context(
    mock_user_data, monkeypatch
):
    user_id = mock_user_data["user_id"]
    monkeypatch.setattr("core.response_tracking._invalidate_chat_context", lambda _: True)
    store_chat_interaction(user_id, "Saved before opt out", "Old reply")
    memory_enabled = {"value": True}
    monkeypatch.setattr(
        "core.response_tracking.conversation_memory_enabled",
        lambda _account_id: memory_enabled["value"],
    )
    memory_enabled["value"] = False
    from core.web_privacy import _clear_account_conversation

    assert _clear_account_conversation(user_id) is True

    store_chat_interaction(user_id, "Do not retain", "Not retained")
    assert get_recent_chat_interactions(user_id) == []
    assert list_chat_memory(user_id)["enabled"] is False
    assert list_chat_memory(user_id)["items"] == []


def test_website_transcript_cleanup_preserves_outbound_messages(mock_user_data):
    user_id = mock_user_data["user_id"]
    assert inbox.deliver_to_website(user_id, "Keep this reminder", "health")
    assert inbox.append_website_chat_exchange(user_id, "Question", "Answer")

    assert inbox.clear_website_chat_turns(user_id) is True
    assert inbox.list_website_chat_turns(user_id) == []
    assert [item["text"] for item in inbox.list_website_messages(user_id)] == [
        "Keep this reminder"
    ]


def test_account_deletion_waits_for_message_then_blocks_stale_work(
    mock_user_data, monkeypatch
):
    from communication.message_processing import interaction_manager
    from storage import user_data_backup

    user_id = mock_user_data["user_id"]
    message_started = Event()
    finish_message = Event()
    deletion_finished = Event()
    calls = []

    class Manager:
        def handle_message(self, account_id, _message, _channel):
            calls.append(account_id)
            message_started.set()
            assert finish_message.wait(5)
            return SimpleNamespace(message="Response that will be deleted")

    monkeypatch.setattr(interaction_manager, "get_interaction_manager", lambda: Manager())
    monkeypatch.setattr(user_data_backup, "_delete_user_completely_locked", lambda *a, **k: True)

    message_thread = Thread(
        target=interaction_manager.handle_user_message,
        args=(user_id, "Private request", "discord"),
    )
    deletion_thread = Thread(
        target=lambda: (
            user_data_backup.delete_user_completely(user_id, create_backup=False),
            deletion_finished.set(),
        )
    )
    message_thread.start()
    assert message_started.wait(5)
    deletion_thread.start()
    assert deletion_finished.wait(0.05) is False
    finish_message.set()
    message_thread.join(5)
    deletion_thread.join(5)

    assert not message_thread.is_alive()
    assert not deletion_thread.is_alive()
    assert deletion_finished.is_set()
    rejected = interaction_manager.handle_user_message(user_id, "After deletion", "discord")
    assert "no longer available" in rejected.message
    assert calls == [user_id]


