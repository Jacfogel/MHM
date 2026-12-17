"""
Discord Account Flow Handler

Discord-specific UI adapter for account creation and linking flows.
Uses the channel-agnostic AccountManagementHandler for core logic.
"""

import discord
from core.logger import get_component_logger
from core.error_handling import handle_errors
from communication.command_handlers.shared_types import ParsedCommand
from communication.command_handlers.account_handler import AccountManagementHandler
import contextlib

logger = get_component_logger("discord")

# Use the channel-agnostic handler for core logic
_account_handler = AccountManagementHandler()


class _ConfirmLinkModal(discord.ui.Modal, title="Enter Confirmation Code"):
    """Collect and submit the confirmation code for a pending account link."""

    code_input = discord.ui.TextInput(
        label="Confirmation Code",
        placeholder="Enter the 6-digit code from your email",
        min_length=6,
        max_length=6,
        required=True,
    )

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, account_identifier: str, discord_user_id: str):
        super().__init__(timeout=300)
        self.account_identifier = account_identifier
        self.discord_user_id = discord_user_id

    @handle_errors("submitting confirmation code", context={"component": "discord"})
    async def on_submit(self, interaction: discord.Interaction) -> None:
        """Verify the supplied code and complete the pending account link."""
        entered_code = self.code_input.value.strip()
        if (
            len(entered_code) != 6
            or not entered_code.isascii()
            or not entered_code.isdigit()
        ):
            await interaction.response.send_message(
                "❌ Enter the 6-digit confirmation code from your email.",
                ephemeral=True,
            )
            return

        try:
            parsed_command = ParsedCommand(
                intent="link_account",
                entities={
                    "account_identifier": self.account_identifier,
                    "confirmation_code": entered_code,
                    "channel_identifier": self.discord_user_id,
                    "channel_type": "discord",
                },
                confidence=1.0,
                original_message="link account with confirmation code",
            )
            link_response = _account_handler.handle(
                self.discord_user_id, parsed_command
            )

            await interaction.response.send_message(
                link_response.message, ephemeral=True
            )

            if link_response.completed:
                logger.info(
                    "Linked MHM account to Discord user",
                    discord_user_id=self.discord_user_id,
                )
        except Exception as error:
            logger.exception(
                "Error linking MHM account to Discord user",
                redact_exception=True,
                discord_user_id=self.discord_user_id,
                error_type=type(error).__name__,
            )
            await interaction.response.send_message(
                "❌ MHM could not confirm that your account was linked. The link may already be saved. Send /start and check account status before submitting the latest verification code again.",
                ephemeral=True,
            )


class _ConfirmLinkView(discord.ui.View):
    """Expose a component interaction that is allowed to open the code modal."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, account_identifier: str, discord_user_id: str):
        super().__init__(timeout=300)
        self.account_identifier = account_identifier
        self.discord_user_id = discord_user_id

    @discord.ui.button(
        label="Enter confirmation code", style=discord.ButtonStyle.primary
    )
    @handle_errors(
        "opening account link confirmation modal", context={"component": "discord"}
    )
    async def enter_confirmation_code(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        """Open the confirmation modal from a Discord component interaction."""
        await interaction.response.send_modal(
            _ConfirmLinkModal(self.account_identifier, self.discord_user_id)
        )


class FeatureSelectionView(discord.ui.View):
    """View for selecting account features during creation."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(
        self, preferred_name: str, discord_user_id: str, timeout: float = 300.0
    ):
        """
        Initialize the feature selection view for account creation.

        Creates a Discord UI view with select menus and buttons for configuring
        account features (tasks, check-ins, messages, timezone) during account creation.

        Args:
            preferred_name: The display name for the account being created
            discord_user_id: The Discord user ID of the account creator
            timeout: View timeout in seconds (default: 300.0)
        """
        super().__init__(timeout=timeout)
        self.preferred_name = preferred_name
        self.discord_user_id = discord_user_id
        self.submitted = False
        self.setup_interaction: discord.Interaction | None = None
        self.tasks_enabled = True  # Default
        self.checkins_enabled = True  # Default
        self.messages_enabled = True  # Default
        self.timezone = "America/Regina"  # Default

        # Create select menus for feature selection
        self.add_item(TaskFeatureSelect(self))
        self.add_item(CheckinFeatureSelect(self))
        self.add_item(MessageFeatureSelect(self))
        self.add_item(TimezoneSelect(self))
        self.add_item(CreateAccountButton(self))

    @handle_errors(
        "handling feature selection view timeout", context={"component": "discord"}
    )
    async def on_timeout(self):
        """Handle view timeout."""
        if self.submitted:
            return
        for item in self.children:
            # Mark all items as disabled for future interactions; tolerate items
            # without a "disabled" attribute for compatibility with Discord stubs.
            if hasattr(item, "disabled"):
                setattr(item, "disabled", True)  # noqa: B010
        if self.setup_interaction is not None:
            with contextlib.suppress(discord.HTTPException):
                await self.setup_interaction.edit_original_response(
                    content="Setup expired. Use `/start` to continue. No account was created by this form.",
                    view=self,
                )



class TaskFeatureSelect(discord.ui.Select):
    """Select menu for task management feature."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, parent_view: FeatureSelectionView):
        """
        Initialize the task management feature select menu.

        Creates a Discord select menu for enabling or disabling task management
        features during account creation.

        Args:
            parent_view: The parent FeatureSelectionView to update when selection changes
        """
        options = [
            discord.SelectOption(
                label="Enable Task Management",
                value="true",
                description="Create and manage tasks",
                default=True,
            ),
            discord.SelectOption(
                label="Disable Task Management",
                value="false",
                description="Skip task management features",
            ),
        ]
        super().__init__(
            placeholder="Task Management...",
            min_values=1,
            max_values=1,
            options=options,
        )
        self.parent_view = parent_view

    @handle_errors("selecting task feature", context={"component": "discord"})
    async def callback(self, interaction: discord.Interaction):
        self.parent_view.tasks_enabled = self.values[0] == "true"
        await interaction.response.defer()


class CheckinFeatureSelect(discord.ui.Select):
    """Select menu for check-in feature."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, parent_view: FeatureSelectionView):
        """
        Initialize the check-in feature select menu.

        Creates a Discord select menu for enabling or disabling check-in
        features during account creation.

        Args:
            parent_view: The parent FeatureSelectionView to update when selection changes
        """
        options = [
            discord.SelectOption(
                label="Enable Check-ins",
                value="true",
                description="Receive regular check-in prompts",
                default=True,
            ),
            discord.SelectOption(
                label="Disable Check-ins",
                value="false",
                description="Skip check-in features",
            ),
        ]
        super().__init__(
            placeholder="Check-ins...", min_values=1, max_values=1, options=options
        )
        self.parent_view = parent_view

    @handle_errors("selecting check-in feature", context={"component": "discord"})
    async def callback(self, interaction: discord.Interaction):
        self.parent_view.checkins_enabled = self.values[0] == "true"
        await interaction.response.defer()


class MessageFeatureSelect(discord.ui.Select):
    """Select menu for automated messages feature."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, parent_view: FeatureSelectionView):
        """
        Initialize the automated messages feature select menu.

        Creates a Discord select menu for enabling or disabling automated
        messages features during account creation.

        Args:
            parent_view: The parent FeatureSelectionView to update when selection changes
        """
        options = [
            discord.SelectOption(
                label="Enable Automated Messages",
                value="true",
                description="Receive scheduled motivational messages",
                default=True,
            ),
            discord.SelectOption(
                label="Disable Automated Messages",
                value="false",
                description="Skip automated messages",
            ),
        ]
        super().__init__(
            placeholder="Automated Messages...",
            min_values=1,
            max_values=1,
            options=options,
        )
        self.parent_view = parent_view

    @handle_errors(
        "selecting automated messages feature", context={"component": "discord"}
    )
    async def callback(self, interaction: discord.Interaction):
        self.parent_view.messages_enabled = self.values[0] == "true"
        await interaction.response.defer()


class TimezoneSelect(discord.ui.Select):
    """Select menu for timezone selection."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, parent_view: FeatureSelectionView):
        """
        Initialize the timezone selection menu.

        Creates a Discord select menu for choosing the user's timezone during
        account creation. Limited to 25 options (Discord's maximum).

        Args:
            parent_view: The parent FeatureSelectionView to update when selection changes
        """
        # Get common timezones (import directly from presets to avoid lazy core indirection)
        from storage.user_data_presets import TIMEZONE_OPTIONS

        options = [
            discord.SelectOption(
                label=tz,
                value=tz,
                description=f"Set timezone to {tz}",
                default=(tz == "America/Regina"),
            )
            for tz in TIMEZONE_OPTIONS[:25]  # Discord limit is 25 options
        ]
        super().__init__(
            placeholder="Select your timezone...",
            min_values=1,
            max_values=1,
            options=options,
        )
        self.parent_view = parent_view

    @handle_errors("selecting timezone", context={"component": "discord"})
    async def callback(self, interaction: discord.Interaction):
        self.parent_view.timezone = self.values[0]
        await interaction.response.defer()


class CreateAccountButton(discord.ui.Button):
    """Button to finalize account creation."""

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, parent_view: FeatureSelectionView):
        """
        Initialize the account creation button.

        Creates a Discord button that finalizes account creation with the
        selected features when clicked.

        Args:
            parent_view: The parent FeatureSelectionView containing the selected features
        """
        super().__init__(label="Create Account", style=discord.ButtonStyle.success)
        self.parent_view = parent_view

    @handle_errors(
        "creating account with selected features", context={"component": "discord"}
    )
    async def callback(self, interaction: discord.Interaction):
        """Create the account with selected features."""
        # A second click can arrive while Discord is acknowledging the first.
        if self.parent_view.submitted:
            await interaction.response.send_message(
                "Setup was already submitted. Check `/start` before trying again.", ephemeral=True
            )
            return
        self.parent_view.submitted = True
        try:
            await interaction.response.defer()
        except Exception:
            # No account operation has begun. The next click can safely retry.
            self.parent_view.submitted = False
            raise
        # Disable all items to prevent double-submission
        for item in self.parent_view.children:
            if hasattr(item, "disabled"):
                setattr(item, "disabled", True)  # noqa: B010

        # Create account with selected features
        parsed_command = ParsedCommand(
            intent="create_account",
            entities={
                "preferred_name": self.parent_view.preferred_name,
                "channel_identifier": self.parent_view.discord_user_id,
                "channel_type": "discord",
                "tasks_enabled": self.parent_view.tasks_enabled,
                "checkins_enabled": self.parent_view.checkins_enabled,
                "messages_enabled": self.parent_view.messages_enabled,
                "timezone": self.parent_view.timezone,
            },
            confidence=1.0,
            original_message=f"create account {self.parent_view.preferred_name}",
        )

        response = _account_handler.handle(
            self.parent_view.discord_user_id, parsed_command
        )

        self.parent_view.stop()
        if response.completed:
            summary = (
                "**Account created successfully!**\n"
                f"Task management: {'On' if self.parent_view.tasks_enabled else 'Off'}\n"
                f"Check-ins: {'On' if self.parent_view.checkins_enabled else 'Off'}\n"
                f"Automated messages: {'On' if self.parent_view.messages_enabled else 'Off'}\n"
                f"Time zone: {self.parent_view.timezone}"
            )
        else:
            summary = "Setup was not confirmed. Use `/start` to check your account before trying again."
            logger.warning("Discord account creation was not confirmed")

        # Ephemeral setup messages require the interaction response edit API.
        try:
            await interaction.edit_original_response(content=summary, view=None)
        except Exception as exc:
            logger.debug(f"Could not update setup message: {type(exc).__name__}")
        await interaction.followup.send(response.message, ephemeral=True)


@handle_errors("starting account creation flow", default_return=None)
async def start_account_creation_flow(
    interaction: discord.Interaction,
    discord_user_id: str,
    discord_username: str | None = None,
):
    """
    Start the account creation flow via Discord modal.

    Args:
        interaction: The Discord interaction (button click)
        discord_user_id: The user's Discord ID
        discord_username: Optional Discord username to prefill
    """
    # Validate interaction type
    if not isinstance(interaction, discord.Interaction):
        logger.error(
            f"Invalid interaction type: {type(interaction)}, expected discord.Interaction"
        )
        return

    # Check if user already has an account using channel-agnostic handler
    parsed_command = ParsedCommand(
        intent="check_account_status",
        entities={"channel_identifier": discord_user_id, "channel_type": "discord"},
        confidence=1.0,
        original_message="check account status",
    )
    status_response = _account_handler.handle(discord_user_id, parsed_command)

    if (status_response.rich_data or {}).get("has_account") is not False:
        # Only start creation after confirming there is no existing account.
        await interaction.response.send_message(status_response.message, ephemeral=True)
        return

    # Discord handles are safe defaults for a display-only preferred name.
    prefilled_name = discord_username or ""

    # Create a modal for account creation
    class CreateAccountModal(discord.ui.Modal, title="Create MHM Account"):
        preferred_name_input = discord.ui.TextInput(
            label="Preferred name",
            placeholder="How should MHM address you?",
            default=prefilled_name,
            min_length=1,
            max_length=100,
            required=True,
        )

        @handle_errors(
            "submitting account creation modal", context={"component": "discord"}
        )
        async def on_submit(self, modal_interaction: discord.Interaction):
            preferred_name = self.preferred_name_input.value.strip()

            if not preferred_name:
                await modal_interaction.response.send_message(
                    "❌ Please enter a preferred name.", ephemeral=True
                )
                return

            # Preferred names are display-only and do not need to be unique.
            view = FeatureSelectionView(preferred_name, discord_user_id)
            view.setup_interaction = modal_interaction
            await modal_interaction.response.send_message(
                f"MHM will call you **{preferred_name}**.\n\n"
                "All three features are on by default. Review your time zone and change "
                "any settings below, then select **Create Account** within five minutes.",
                view=view,
                ephemeral=True,
            )

    # Send modal via response (modals must be sent via response, not followup)
    await interaction.response.send_modal(CreateAccountModal())


@handle_errors("starting account linking flow", default_return=None)
async def start_account_linking_flow(
    interaction: discord.Interaction, discord_user_id: str
):
    """
    Start the account linking flow with confirmation code.

    Args:
        interaction: The Discord interaction (button click)
        discord_user_id: The user's Discord ID
    """
    # Check if user already has an account using channel-agnostic handler
    parsed_command = ParsedCommand(
        intent="check_account_status",
        entities={"channel_identifier": discord_user_id, "channel_type": "discord"},
        confidence=1.0,
        original_message="check account status",
    )
    status_response = _account_handler.handle(discord_user_id, parsed_command)

    if (status_response.rich_data or {}).get("has_account") is not False:
        # Only start linking after confirming this Discord account is unlinked.
        await interaction.response.send_message(status_response.message, ephemeral=True)
        return

    # Create a modal for a canonical UUID or contact identifier.
    class LinkAccountModal(discord.ui.Modal, title="Link to Existing Account"):
        account_identifier_input = discord.ui.TextInput(
            label="Account ID or contact",
            placeholder="UUID, email, Discord ID, or phone number",
            min_length=1,
            max_length=100,
            required=True,
        )

        @handle_errors(
            "submitting account linking modal", context={"component": "discord"}
        )
        async def on_submit(self, modal_interaction: discord.Interaction):
            account_identifier = self.account_identifier_input.value.strip()

            if not account_identifier:
                await modal_interaction.response.send_message(
                    "❌ Enter an account ID or contact identifier.", ephemeral=True
                )
                return

            # Use the channel-agnostic handler for account linking.
            try:
                parsed_command = ParsedCommand(
                    intent="link_account",
                    entities={
                        "account_identifier": account_identifier,
                        "channel_identifier": discord_user_id,
                        "channel_type": "discord",
                    },
                    confidence=1.0,
                    original_message=f"link account {account_identifier}",
                )

                response = _account_handler.handle(discord_user_id, parsed_command)

                if not response.completed:
                    # A modal submission cannot open another modal directly. Return a
                    # button so its component interaction can open the code modal.
                    if "confirmation_code_sent" in (response.rich_data or {}).get(
                        "type", ""
                    ):
                        await modal_interaction.response.send_message(
                            response.message,
                            view=_ConfirmLinkView(
                                account_identifier, discord_user_id
                            ),
                            ephemeral=True,
                        )
                    else:
                        # Other error or incomplete state
                        await modal_interaction.response.send_message(
                            response.message, ephemeral=True
                        )
                else:
                    # Account already linked or other completed state
                    await modal_interaction.response.send_message(
                        response.message, ephemeral=True
                    )
            except Exception as error:
                logger.exception(
                    "Error starting MHM account link for Discord user",
                    redact_exception=True,
                    discord_user_id=discord_user_id,
                    error_type=type(error).__name__,
                )
                await modal_interaction.response.send_message(
                    "❌ MHM couldn't start linking your account. "
                    "Send `/start` and choose **Link to Existing Account** to try again.",
                    ephemeral=True,
                )

    # Send modal via response (modals must be sent via response, not followup)
    await interaction.response.send_modal(LinkAccountModal())


# All helper functions have been moved to the channel-agnostic AccountManagementHandler
# This file now only contains Discord-specific UI (modals, buttons, interactions)
