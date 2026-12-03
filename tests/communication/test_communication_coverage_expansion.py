"""
Scenario tests for communication modules below the 80% domain target.

Targets: events.interaction_router, ui.create_item_ui, checkin_flow, task_flow edges.
"""

from __future__ import annotations

import uuid
from datetime import timedelta
from unittest.mock import AsyncMock, MagicMock, patch

import discord
import pytest

from communication.command_handlers.shared_types import InteractionResponse
from communication.message_processing.conversation_flow_manager import ConversationManager
from communication.message_processing.flows.flow_constants import (
    CHECKIN_MOOD,
    FLOW_CHECKIN,
    FLOW_TASK_REMINDER,
)
from core.time_utilities import (
    TIMESTAMP_FULL,
    format_timestamp,
    now_datetime_full,
    now_timestamp_full,
)
from tests.test_helpers.test_utilities import TestUserFactory


def _discord_interaction(**attrs) -> discord.Interaction:
    """Minimal interaction mock that passes isinstance(..., discord.Interaction)."""
    interaction = MagicMock(spec=discord.Interaction)
    for key, value in attrs.items():
        setattr(interaction, key, value)
    return interaction


def _past_timestamp(minutes: int) -> str:
    return format_timestamp(
        now_datetime_full() - timedelta(minutes=minutes), TIMESTAMP_FULL
    )


def _unique_user(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


@pytest.fixture
def flow_manager(monkeypatch):
    monkeypatch.setattr(ConversationManager, "_load_user_states", lambda self: None)
    monkeypatch.setattr(
        ConversationManager, "_expire_inactive_checkins", lambda self, user_id=None: None
    )
    monkeypatch.setattr(ConversationManager, "_save_user_states", lambda self: None)
    return ConversationManager()


@pytest.mark.unit
@pytest.mark.communication
class TestDiscordInteractionRouter:
    """Route component and application-command interactions."""

    @pytest.mark.asyncio
    async def test_routes_component_interaction(self):
        from communication.communication_channels.discord.events.interaction_router import (
            handle_discord_interaction,
        )

        bot = MagicMock()
        interaction = MagicMock()
        interaction.type = discord.InteractionType.component
        interaction.data = {}

        with patch(
            "communication.communication_channels.discord.events.interaction_router._handle_component_interaction",
            new_callable=AsyncMock,
        ) as mock_component:
            await handle_discord_interaction(bot, interaction)
        mock_component.assert_awaited_once_with(bot, interaction)

    @pytest.mark.asyncio
    async def test_routes_application_command_interaction(self):
        from communication.communication_channels.discord.events.interaction_router import (
            handle_discord_interaction,
        )

        bot = MagicMock()
        interaction = MagicMock()
        interaction.type = discord.InteractionType.application_command

        with patch(
            "communication.communication_channels.discord.events.interaction_router._handle_application_command_interaction",
            new_callable=AsyncMock,
        ) as mock_app:
            await handle_discord_interaction(bot, interaction)
        mock_app.assert_awaited_once_with(bot, interaction)

    @pytest.mark.asyncio
    async def test_component_missing_custom_id_is_noop(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_component_interaction,
        )

        interaction = MagicMock()
        interaction.data = {}
        await _handle_component_interaction(MagicMock(), interaction)

    @pytest.mark.asyncio
    async def test_welcome_create_button_starts_creation_flow(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_welcome_button,
        )

        interaction = _discord_interaction(
            user=MagicMock(name="tester", id=12345)
        )

        with patch(
            "communication.communication_channels.discord.onboarding.account_flow_handler.start_account_creation_flow",
            new_callable=AsyncMock,
        ) as mock_create:
            await _handle_welcome_button(
                MagicMock(), interaction, "welcome_create_12345"
            )
        mock_create.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_welcome_link_button_starts_linking_flow(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_welcome_button,
        )

        interaction = _discord_interaction(
            user=MagicMock(name="tester", id=67890)
        )

        with patch(
            "communication.communication_channels.discord.onboarding.account_flow_handler.start_account_linking_flow",
            new_callable=AsyncMock,
        ) as mock_link:
            await _handle_welcome_button(
                MagicMock(), interaction, "welcome_link_67890"
            )
        mock_link.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_checkin_task_prefix_returns_early(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_component_interaction,
        )

        interaction = MagicMock()
        interaction.data = {"custom_id": "checkin_start_abc"}
        with patch(
            "communication.communication_channels.discord.events.interaction_router._handle_suggestion_button",
            new_callable=AsyncMock,
        ) as mock_suggestion:
            await _handle_component_interaction(MagicMock(), interaction)
        mock_suggestion.assert_not_awaited()

    @pytest.mark.asyncio
    async def test_suggestion_button_no_label_sends_error(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_suggestion_button,
        )

        interaction = AsyncMock()
        interaction.user.id = 999
        interaction.data = {"custom_id": "suggestion_0"}

        with patch(
            "communication.communication_channels.discord.events.interaction_router._extract_suggestion_button_label",
            return_value=None,
        ):
            await _handle_suggestion_button(MagicMock(), interaction, "suggestion_0")

        interaction.followup.send.assert_awaited_once()
        assert (
            "no command was submitted"
            in interaction.followup.send.await_args.args[0].lower()
        )
        assert "/help" in interaction.followup.send.await_args.args[0]

    @pytest.mark.asyncio
    async def test_suggestion_button_unregistered_user(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_suggestion_button,
        )

        interaction = AsyncMock()
        interaction.user.id = 111
        with patch(
            "communication.communication_channels.discord.events.interaction_router._extract_suggestion_button_label",
            return_value="List tasks",
        ), patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value=None,
        ):
            await _handle_suggestion_button(MagicMock(), interaction, "suggestion_0")

        interaction.followup.send.assert_awaited_once_with(
            "❌ MHM couldn't find an account linked to your Discord profile. "
            "Send `/start` to create or link an account.",
            ephemeral=True,
        )

    @pytest.mark.asyncio
    async def test_suggestion_button_success_with_intent_payload(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_suggestion_button,
        )

        bot = MagicMock()
        bot._suggestion_button_payloads = {
            "suggestion_1": {"intent": "list_tasks", "entities": {}}
        }
        bot._suggestion_button_owners = {"suggestion_1": "internal-user"}
        bot._has_display_rich_data.return_value = False
        bot._get_action_row_inputs.return_value = ([], [])

        interaction = AsyncMock()
        interaction.user.id = 222
        mock_handler = MagicMock()
        mock_handler.handle.return_value = InteractionResponse("Your tasks.", True)

        with patch(
            "communication.communication_channels.discord.events.interaction_router._extract_suggestion_button_label",
            return_value="List tasks",
        ), patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value="internal-user",
        ), patch(
            "communication.command_handlers.interaction_handlers.get_interaction_handler",
            return_value=mock_handler,
        ):
            await _handle_suggestion_button(bot, interaction, "suggestion_1")

        interaction.response.defer.assert_awaited_once_with(
            ephemeral=True, thinking=True
        )
        interaction.followup.send.assert_awaited_once_with(
            content="Your tasks.", ephemeral=True
        )

    @pytest.mark.asyncio
    async def test_suggestion_button_rejects_different_account(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_suggestion_button,
        )

        bot = MagicMock()
        bot._suggestion_button_payloads = {
            "suggestion_owned": {"intent": "checkin_status", "entities": {}}
        }
        bot._suggestion_button_owners = {"suggestion_owned": "owner-1"}
        interaction = AsyncMock()
        interaction.user.id = 222

        with patch(
            "communication.communication_channels.discord.events.interaction_router._extract_suggestion_button_label",
            return_value="View check-in status",
        ), patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value="clicker-2",
        ), patch(
            "communication.command_handlers.interaction_handlers.get_interaction_handler"
        ) as get_handler:
            await _handle_suggestion_button(bot, interaction, "suggestion_owned")

        interaction.response.defer.assert_awaited_once_with(
            ephemeral=True, thinking=True
        )
        interaction.followup.send.assert_awaited_once_with(
            "This button belongs to another account.", ephemeral=True
        )
        get_handler.assert_not_called()

    def test_extract_suggestion_label_from_component(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _extract_suggestion_button_label,
        )

        interaction = MagicMock()
        interaction.component = MagicMock(label="Done")
        interaction.data = None
        interaction.message = None
        assert _extract_suggestion_button_label(interaction, "suggestion_0") == "Done"

    def test_extract_suggestion_label_from_message_children(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _extract_suggestion_button_label,
        )

        child = MagicMock()
        child.custom_id = "suggestion_2"
        child.label = "Cancel"
        row = MagicMock()
        row.children = [child]
        interaction = MagicMock()
        interaction.component = None
        interaction.data = {}
        interaction.message = MagicMock(components=[row])
        assert _extract_suggestion_button_label(interaction, "suggestion_2") == "Cancel"

    def test_build_suggestion_response_via_message_handler(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _build_suggestion_button_response,
        )

        bot = MagicMock()
        bot._suggestion_button_payloads = {"suggestion_3": "list tasks"}
        with patch(
            "communication.message_processing.interaction_manager.handle_user_message",
            return_value=InteractionResponse("Tasks listed.", True),
        ) as mock_handle:
            response = _build_suggestion_button_response(
                bot, "suggestion_3", "List tasks", "user-abc"
            )
        assert response.message == "Tasks listed."
        mock_handle.assert_called_once_with("user-abc", "list tasks", "discord")

    def test_build_suggestion_response_unknown_notebook_intent(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _build_suggestion_button_response,
        )

        bot = MagicMock()
        bot._suggestion_button_payloads = {
            "suggestion_nb": {"intent": "append_to_entry", "entities": {"entry_id": "1"}}
        }
        with patch(
            "communication.command_handlers.interaction_handlers.get_interaction_handler",
            return_value=None,
        ):
            response = _build_suggestion_button_response(
                bot, "suggestion_nb", "Append", "user-abc"
            )
        assert "could not continue" in response.message.lower()

    @pytest.mark.asyncio
    async def test_send_suggestion_followup_embed_and_view(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _send_suggestion_followup,
        )

        bot = MagicMock()
        bot._has_display_rich_data.return_value = True
        bot._create_discord_embed.return_value = MagicMock()
        bot._get_action_row_inputs.return_value = (["OK"], [{}])
        bot._create_action_row.return_value = MagicMock()
        interaction = AsyncMock()
        response = InteractionResponse("Rich", rich_data={"title": "T"}, suggestions=["OK"])

        await _send_suggestion_followup(
            bot, interaction, response, owner_user_id="internal-user"
        )
        kwargs = interaction.followup.send.await_args.kwargs
        assert kwargs["embed"] is not None
        assert kwargs["view"] is not None
        assert kwargs["ephemeral"] is True

    @pytest.mark.asyncio
    async def test_start_command_welcome_sends_dm(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_start_command_welcome,
        )

        interaction = _discord_interaction()
        interaction.response = MagicMock()
        interaction.response.is_done = MagicMock(return_value=False)
        interaction.response.send_message = AsyncMock()
        interaction.user.send = AsyncMock()
        welcome_view = MagicMock()

        with patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.get_welcome_message",
            return_value="Welcome!",
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.get_welcome_message_view",
            return_value=welcome_view,
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.mark_as_welcomed"
        ):
            await _handle_start_command_welcome(interaction, "discord-999")

        interaction.user.send.assert_awaited_once_with("Welcome!", view=welcome_view)
        interaction.response.send_message.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_application_command_welcome_unlinked_user(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_application_command_interaction,
        )

        bot = MagicMock()
        interaction = _discord_interaction()
        interaction.user.id = 333
        interaction.user.send = AsyncMock()
        interaction.command = MagicMock()
        interaction.command.name = "help"
        welcome_view = MagicMock()

        with patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value=None,
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.has_been_welcomed",
            return_value=False,
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.get_welcome_message",
            return_value="Welcome new user!",
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.get_welcome_message_view",
            return_value=welcome_view,
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.mark_as_welcomed"
        ):
            await _handle_application_command_interaction(bot, interaction)

        interaction.user.send.assert_awaited_once_with(
            "Welcome new user!", view=welcome_view
        )

    @pytest.mark.asyncio
    async def test_application_command_start_unlinked_routes_to_start_welcome(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_application_command_interaction,
        )

        bot = MagicMock()
        interaction = _discord_interaction()
        interaction.user.id = 444
        interaction.command = MagicMock()
        interaction.command.name = "start"

        with patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value=None,
        ), patch(
            "communication.communication_channels.discord.events.interaction_router._handle_start_command_welcome",
            new_callable=AsyncMock,
        ) as mock_start:
            await _handle_application_command_interaction(bot, interaction)

        mock_start.assert_awaited_once_with(interaction, "444")

    @pytest.mark.asyncio
    async def test_suggestion_button_build_failure_sends_error(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_suggestion_button,
        )

        bot = MagicMock()
        bot._suggestion_button_payloads = {}
        bot._suggestion_button_owners = {"suggestion_x": "user-555"}
        interaction = AsyncMock()
        interaction.user.id = 555

        with patch(
            "communication.communication_channels.discord.events.interaction_router._extract_suggestion_button_label",
            return_value="List tasks",
        ), patch(
            "communication.communication_channels.discord.events.interaction_router.get_user_id_by_identifier",
            return_value="user-555",
        ), patch(
            "communication.communication_channels.discord.events.interaction_router._build_suggestion_button_response",
            return_value=None,
        ):
            await _handle_suggestion_button(bot, interaction, "suggestion_x")

        assert (
            "may already be saved"
            in interaction.followup.send.await_args.args[0].lower()
        )
        assert (
            "before typing the command again"
            in interaction.followup.send.await_args.args[0]
        )

    @pytest.mark.asyncio
    async def test_start_command_welcome_dms_disabled_sends_ephemeral_id(self):
        from communication.communication_channels.discord.events.interaction_router import (
            _handle_start_command_welcome,
        )

        interaction = _discord_interaction()
        interaction.response = MagicMock()
        interaction.response.is_done = MagicMock(return_value=False)
        interaction.response.send_message = AsyncMock()
        interaction.user.send = AsyncMock(side_effect=discord.Forbidden(MagicMock(), ""))

        with patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.get_welcome_message",
            return_value="Welcome!",
        ), patch(
            "communication.communication_channels.discord.onboarding.welcome_handler.mark_as_welcomed"
        ) as mock_mark:
            await _handle_start_command_welcome(interaction, "discord-888")

        mock_mark.assert_called_once_with("discord-888")
        interaction.response.send_message.assert_awaited_once()
        send_args = interaction.response.send_message.await_args
        assert send_args is not None
        assert "Discord ID" in send_args.args[0]
        assert "discord-888" in send_args.args[0]


@pytest.mark.unit
@pytest.mark.communication
class TestCreateItemUi:
    """Discord create hub helpers and view factory."""

    def test_internal_user_id_missing_user(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _internal_user_id,
        )

        interaction = MagicMock(user=None)
        assert _internal_user_id(interaction) is None

    def test_internal_user_id_resolves_account(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _internal_user_id,
        )

        interaction = MagicMock()
        interaction.user.id = 55555
        with patch("core.get_user_id_by_identifier", return_value="uid-555"):
            assert _internal_user_id(interaction) == "uid-555"

    def test_run_handler_missing_handler_returns_fallback(self):
        from communication.communication_channels.discord.ui.create_item_ui import _run_handler

        with patch(
            "communication.command_handlers.interaction_handlers.get_interaction_handler",
            return_value=None,
        ):
            response = _run_handler("u1", "unknown_intent", {}, "msg")
        assert "could not run" in response.message.lower()

    def test_run_handler_delegates_to_handler(self):
        from communication.communication_channels.discord.ui.create_item_ui import _run_handler

        mock_handler = MagicMock()
        mock_handler.handle.return_value = InteractionResponse("Created.", True)
        with patch(
            "communication.command_handlers.interaction_handlers.get_interaction_handler",
            return_value=mock_handler,
        ):
            response = _run_handler("u1", "create_task", {"title": "X"}, "create task")
        assert response.message == "Created."
        mock_handler.handle.assert_called_once()

    def test_create_hub_rich_data_marker(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            create_hub_rich_data,
        )

        data = create_hub_rich_data("user-xyz")
        assert data["interaction_view"] == "create_hub"
        assert data["user_id"] == "user-xyz"

    def test_get_create_hub_view_has_template_and_modal_buttons(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            CREATE_HUB_PREFIX,
            get_create_hub_view,
        )

        class MockView:
            def __init__(self, *args, **kwargs):
                self.children = []

            def add_item(self, item):
                self.children.append(item)

        class MockButton:
            def __init__(self, *args, **kwargs):
                self.custom_id = kwargs.get("custom_id")
                self.label = kwargs.get("label")
                self.row = kwargs.get("row")
                self.callback = None

        with patch(
            "communication.communication_channels.discord.ui.create_item_ui.discord.ui.View",
            MockView,
        ), patch(
            "communication.communication_channels.discord.ui.create_item_ui.discord.ui.Button",
            MockButton,
        ):
            view = get_create_hub_view("user-hub", discord_bot=None)

        custom_ids = [item.custom_id for item in view.children]
        labels = [item.label for item in view.children]
        assert labels == [
            "Call",
            "Clean",
            "Forms",
            "Custom task",
            "Quick note",
            "New note",
        ]
        assert any(cid.startswith(f"{CREATE_HUB_PREFIX}tpl_phone_call") for cid in custom_ids)
        assert any("custom_task" in cid for cid in custom_ids)
        assert any("quick_note" in cid for cid in custom_ids)
        assert any("new_note" in cid for cid in custom_ids)
        assert not any("tpl_medication" in cid for cid in custom_ids)
        assert not any("tpl_appointment" in cid for cid in custom_ids)
        rows_by_label = {item.label: item.row for item in view.children}
        assert rows_by_label["Call"] == 0
        assert rows_by_label["Clean"] == 0
        assert rows_by_label["Forms"] == 0
        assert rows_by_label["Custom task"] == 0
        assert rows_by_label["Quick note"] == 1
        assert rows_by_label["New note"] == 1

    @pytest.mark.asyncio
    async def test_submit_task_form_no_account(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _submit_task_form,
        )

        interaction = AsyncMock()
        interaction.response.is_done = MagicMock(return_value=False)
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value=None,
        ):
            await _submit_task_form(
                interaction,
                None,
                intent="create_task",
                entities={"title": "X"},
                original_message="create task from modal",
            )
        interaction.response.send_message.assert_awaited_once_with(
            "I couldn't find an MHM account linked to this Discord profile. "
            "Use `/account` to create or link one, then try again.",
            ephemeral=True,
        )

    @pytest.mark.asyncio
    async def test_submit_task_form_failure_explains_recovery(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _submit_task_form,
        )

        interaction = AsyncMock()
        interaction.response.is_done = MagicMock(return_value=False)
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value="user-1",
        ), patch(
            "communication.communication_channels.discord.ui.create_item_ui._run_handler",
            return_value=None,
        ), patch(
            "communication.communication_channels.discord.ui.create_item_ui.deliver_handler_response",
            new_callable=AsyncMock,
        ) as mock_deliver:
            await _submit_task_form(
                interaction,
                None,
                intent="create_task",
                entities={"title": "Call dentist"},
                original_message="create task from modal",
            )

        call_args = mock_deliver.await_args
        assert call_args is not None
        response = call_args.args[1]
        assert "could not confirm that the task was saved" in response.message.lower()
        assert "Keep a copy of your text" in response.message
        assert "before creating it again" in response.message
        assert "`create task ...`" in response.message

    @pytest.mark.asyncio
    async def test_submit_task_form_success(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _submit_task_form,
        )

        interaction = AsyncMock()
        interaction.response.is_done = MagicMock(return_value=False)
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value="user-1",
        ), patch(
            "communication.communication_channels.discord.ui.create_item_ui._run_handler",
            return_value=InteractionResponse("Task from template.", True),
        ), patch(
            "communication.communication_channels.discord.ui.create_item_ui.deliver_handler_response",
            new_callable=AsyncMock,
        ) as mock_deliver:
            await _submit_task_form(
                interaction,
                MagicMock(),
                intent="create_task_from_template",
                entities={"template_ref": "appointment", "title": "Appt"},
                original_message="task template appointment",
            )
        interaction.response.defer.assert_awaited_once_with(ephemeral=True)
        mock_deliver.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_submit_task_form_skips_when_already_acknowledged(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _submit_task_form,
        )

        interaction = AsyncMock()
        interaction.response.is_done = MagicMock(return_value=True)
        await _submit_task_form(
            interaction,
            None,
            intent="create_task",
            entities={"title": "X"},
            original_message="create task from modal",
        )
        interaction.response.defer.assert_not_awaited()
        interaction.response.send_message.assert_not_awaited()

    @pytest.mark.asyncio
    async def test_handle_create_hub_modal_submit_appointment(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            CREATE_HUB_FIELD_DUE,
            CREATE_HUB_FIELD_TITLE,
            handle_create_hub_modal_submit,
        )

        interaction = AsyncMock()
        interaction.response.is_done = MagicMock(return_value=False)
        interaction.data = {
            "custom_id": "create_hub_modal_task:appointment",
            "components": [
                {
                    "components": [
                        {"custom_id": CREATE_HUB_FIELD_TITLE, "value": "Doc Appointment"},
                    ]
                },
                {
                    "components": [
                        {"custom_id": CREATE_HUB_FIELD_DUE, "value": "this week"},
                    ]
                },
            ],
        }
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._submit_task_form",
            new_callable=AsyncMock,
        ) as mock_submit:
            handled = await handle_create_hub_modal_submit(interaction, MagicMock())

        assert handled is True
        call_args = mock_submit.await_args
        assert call_args is not None
        kwargs = call_args.kwargs
        assert kwargs["intent"] == "create_task_from_template"
        assert kwargs["entities"]["template_ref"] == "appointment"
        assert kwargs["entities"]["title"] == "Doc Appointment"
        assert kwargs["entities"]["due_date"] == "this week"

    @pytest.mark.asyncio
    async def test_handle_create_hub_modal_submit_ignores_other_modals(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            handle_create_hub_modal_submit,
        )

        interaction = AsyncMock()
        interaction.data = {"custom_id": "unrelated_modal"}
        handled = await handle_create_hub_modal_submit(interaction, None)
        assert handled is False

    @pytest.mark.asyncio
    async def test_routes_modal_submit_interaction(self):
        from communication.communication_channels.discord.events.interaction_router import (
            handle_discord_interaction,
        )

        bot = MagicMock()
        interaction = MagicMock()
        interaction.type = discord.InteractionType.modal_submit

        with patch(
            "communication.communication_channels.discord.events.interaction_router._handle_modal_submit_interaction",
            new_callable=AsyncMock,
        ) as mock_modal:
            await handle_discord_interaction(bot, interaction)
        mock_modal.assert_awaited_once_with(bot, interaction)

    def test_build_template_task_modal_unknown_returns_none(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _build_template_task_modal,
        )

        assert _build_template_task_modal("user-1", None, "not-a-template") is None

    def test_build_template_task_modal_passes_prefill(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _build_template_task_modal,
        )

        sentinel = object()
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._build_task_modal",
            return_value=sentinel,
        ) as mock_build:
            result = _build_template_task_modal("user-1", None, "medication")

        assert result is sentinel
        kwargs = mock_build.call_args.kwargs
        assert kwargs["title_default"] == "Take medication"
        assert kwargs["due_default"] == "today"
        assert kwargs["intent"] == "create_task_from_template"
        assert kwargs["extra_entities"]["template_ref"] == "medication"
        assert "medication" in kwargs["tags_default"]
        assert kwargs["modal_title"].startswith("Create:")

    @pytest.mark.asyncio
    async def test_modal_button_callback_no_account(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _bind_modal_button_callback,
        )

        callback = _bind_modal_button_callback(
            "custom task", None, lambda _uid, _bot: MagicMock()
        )
        interaction = AsyncMock()
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value=None,
        ):
            await callback(interaction)
        interaction.response.send_message.assert_awaited_once_with(
            "I couldn't find an MHM account linked to this Discord profile. "
            "Use `/account` to create or link one, then try again.",
            ephemeral=True,
        )

    @pytest.mark.asyncio
    async def test_modal_button_callback_unavailable_form_explains_recovery(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _bind_modal_button_callback,
        )

        callback = _bind_modal_button_callback(
            "custom task", None, lambda _uid, _bot: None
        )
        interaction = AsyncMock()
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value="user-1",
        ):
            await callback(interaction)

        message = interaction.response.send_message.await_args.args[0]
        assert "form is unavailable" in message.lower()
        assert "`create`" in message

    @pytest.mark.parametrize(
        ("item_name", "command_example"),
        [
            ("quick note", "quick note ..."),
            ("note", "create note titled ..."),
        ],
    )
    def test_create_failure_response_names_recovery_command(
        self, item_name, command_example
    ):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _create_failure_response,
        )

        response = _create_failure_response(item_name, command_example)

        assert f"could not confirm that the {item_name} was saved" in response.message.lower()
        assert "Keep a copy of your text" in response.message
        assert "before creating it again" in response.message
        assert f"`{command_example}`" in response.message

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        ("builder_name", "item_name", "command_example"),
        [
            ("_build_quick_note_modal", "quick note", "quick note ..."),
            ("_build_new_note_modal", "note", "create note titled ..."),
        ],
    )
    async def test_note_modal_handler_failure_delivers_recovery(
        self, builder_name, item_name, command_example
    ):
        from communication.communication_channels.discord.ui import create_item_ui

        modal = getattr(create_item_ui, builder_name)("user-1", None)
        interaction = AsyncMock()
        with patch.object(
            create_item_ui, "_internal_user_id", return_value="user-1"
        ), patch.object(
            create_item_ui, "_run_handler", return_value=None
        ), patch.object(
            create_item_ui, "deliver_handler_response", new_callable=AsyncMock
        ) as mock_deliver:
            await modal.on_submit(interaction)

        call_args = mock_deliver.await_args
        assert call_args is not None
        response = call_args.args[1]
        assert f"could not confirm that the {item_name} was saved" in response.message.lower()
        assert "Keep a copy of your text" in response.message
        assert "before creating it again" in response.message
        assert f"`{command_example}`" in response.message

    @pytest.mark.asyncio
    async def test_modal_button_callback_opens_modal(self):
        from communication.communication_channels.discord.ui.create_item_ui import (
            _bind_modal_button_callback,
        )

        modal = MagicMock()
        callback = _bind_modal_button_callback(
            "quick note", None, lambda _uid, _bot: modal
        )
        interaction = AsyncMock()
        with patch(
            "communication.communication_channels.discord.ui.create_item_ui._internal_user_id",
            return_value="user-1",
        ):
            await callback(interaction)
        interaction.response.send_modal.assert_awaited_once_with(modal)


@pytest.mark.unit
@pytest.mark.communication
class TestCheckinFlowExpansion:
    """Additional checkin_flow paths via ConversationManager."""

    def test_personalized_welcome_first_checkin(self, flow_manager):
        user_id = _unique_user("welcome_first")
        with patch(
            "communication.message_processing.flows.checkin_flow.get_recent_checkins",
            return_value=[],
        ):
            message = flow_manager._get_personalized_welcome(user_id, 3)
        assert "first check-in" in message.lower()
        assert "3 quick questions" in message

    def test_personalized_welcome_high_mood(self, flow_manager):
        user_id = _unique_user("welcome_high")
        with patch(
            "communication.message_processing.flows.checkin_flow.get_recent_checkins",
            return_value=[{"mood": 5}, {"mood": 4}],
        ):
            message = flow_manager._get_personalized_welcome(user_id, 2)
        assert "pretty good" in message.lower()

    def test_personalized_welcome_low_mood(self, flow_manager):
        user_id = _unique_user("welcome_low")
        with patch(
            "communication.message_processing.flows.checkin_flow.get_recent_checkins",
            return_value=[{"mood": 1}, {"mood": 2}],
        ):
            message = flow_manager._get_personalized_welcome(user_id, 2)
        assert "support you" in message.lower()

    def test_handle_checkin_cancel_clears_flow(self, flow_manager):
        user_id = _unique_user("checkin_cancel")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_CHECKIN,
            "state": CHECKIN_MOOD,
            "data": {},
            "question_order": ["mood"],
            "current_question_index": 0,
        }
        reply, completed = flow_manager._handle_checkin(
            user_id, flow_manager.user_states[user_id], "/cancel"
        )
        assert completed
        assert "canceled" in reply.lower()
        assert user_id not in flow_manager.user_states

    def test_handle_checkin_inactivity_expiry(self, flow_manager):
        user_id = _unique_user("checkin_idle")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_CHECKIN,
            "state": CHECKIN_MOOD,
            "data": {},
            "question_order": ["mood"],
            "current_question_index": 0,
            "last_activity": _past_timestamp(200),
        }
        reply, completed = flow_manager._handle_checkin(
            user_id, flow_manager.user_states[user_id], "feeling okay"
        )
        assert completed
        assert "expired" in reply.lower()


@pytest.mark.unit
@pytest.mark.communication
class TestTaskFlowExpansion:
    """Task reminder follow-up edge paths."""

    def test_reminder_followup_missing_task_id_clears_flow(self, flow_manager):
        user_id = _unique_user("reminder_no_task")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_TASK_REMINDER,
            "state": 0,
            "data": {},
            "started_at": now_timestamp_full(),
        }
        reply, completed = flow_manager._handle_task_reminder_followup(
            user_id, flow_manager.user_states[user_id], "1 hour before"
        )
        assert completed
        assert "couldn't find the task" in reply.lower()
        assert user_id not in flow_manager.user_states

    def test_reminder_followup_skip_no_reminders(self, flow_manager):
        user_id = _unique_user("reminder_skip")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_TASK_REMINDER,
            "state": 0,
            "data": {"task_identifier": "task-1"},
            "started_at": now_timestamp_full(),
        }
        reply, completed = flow_manager._handle_task_reminder_followup(
            user_id, flow_manager.user_states[user_id], "no reminders needed"
        )
        assert completed
        assert "skipped custom reminder setup" in reply.lower()
        assert user_id not in flow_manager.user_states

    def test_reminder_followup_unrelated_command_clears_flow(self, flow_manager):
        user_id = _unique_user("reminder_unrelated")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_TASK_REMINDER,
            "state": 0,
            "data": {"task_identifier": "task-1"},
            "started_at": now_timestamp_full(),
        }
        reply, completed = flow_manager._handle_task_reminder_followup(
            user_id, flow_manager.user_states[user_id], "create task buy milk"
        )
        assert completed
        assert reply == ""
        assert user_id not in flow_manager.user_states

    def test_reminder_followup_no_due_date_on_task(self, flow_manager, test_data_dir):
        user_id = _unique_user("reminder_no_due")
        TestUserFactory.create_basic_user(
            user_id, enable_tasks=True, test_data_dir=test_data_dir
        )
        from tasks import create_task

        task_id = create_task(user_id, title="No due task")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_TASK_REMINDER,
            "state": 0,
            "data": {"task_identifier": task_id},
            "started_at": now_timestamp_full(),
        }
        reply, completed = flow_manager._handle_task_reminder_followup(
            user_id, flow_manager.user_states[user_id], "gibberish timing"
        )
        assert completed
        assert "doesn't have a due date" in reply.lower()
        assert user_id not in flow_manager.user_states

    def test_reminder_followup_timeout_unrelated_skips_all(self, flow_manager):
        user_id = _unique_user("reminder_timeout")
        flow_manager.user_states[user_id] = {
            "flow": FLOW_TASK_REMINDER,
            "state": 0,
            "data": {"task_identifier": "task-1"},
            "started_at": _past_timestamp(15),
        }
        reply, completed = flow_manager._handle_task_reminder_followup(
            user_id, flow_manager.user_states[user_id], "hello"
        )
        assert completed
        assert "task saved" in reply.lower()
        assert user_id not in flow_manager.user_states


@pytest.mark.integration
@pytest.mark.communication
class TestCheckinFlowNoQuestionsEnabled:
    """Start check-in when preferences have no enabled questions."""

    def test_start_dynamic_checkin_no_questions(self, test_data_dir):
        user_id = _unique_user("no_questions")
        TestUserFactory.create_basic_user(
            user_id, enable_checkins=True, test_data_dir=test_data_dir
        )
        manager = ConversationManager()
        with patch(
            "communication.message_processing.flows.checkin_flow.get_user_data",
            return_value={"preferences": {"checkin_settings": {"questions": {}}}},
        ), patch.object(manager, "_get_cached_checkin_order", return_value=None), patch.object(
            manager, "_select_checkin_questions_with_weighting", return_value=[]
        ):
            message, completed = manager._start_dynamic_checkin(user_id)
        assert completed
        assert "not enabled" in message.lower() or "configure" in message.lower()
