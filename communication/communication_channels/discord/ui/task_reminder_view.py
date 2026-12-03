"""
Discord Task Reminder View

Discord-specific UI adapter for task reminder buttons and reminder snooze choices.
"""

from typing import Optional

import discord

from core.ids import display_short_id
from core.logger import get_component_logger
from core.error_handling import handle_errors

logger = get_component_logger("discord")


@handle_errors(
    "validating task reminder owner",
    context={"component": "discord"},
    default_return=False,
)
async def _require_task_owner(interaction: discord.Interaction, owner_id: str) -> bool:
    """Reject task UI interactions from Discord accounts other than the owner."""
    from core import get_user_id_by_identifier

    internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
    if internal_user_id == owner_id:
        return True

    await interaction.response.send_message(
        "This task belongs to another account, or your Discord account is not linked.",
        ephemeral=True,
    )
    return False


@handle_errors("restoring task reminder buttons", default_return=None)
def restore_task_reminder_views(client) -> None:
    """Register saved task buttons so old reminder messages survive a restart."""
    from core.user_management import get_all_user_ids
    from tasks.task_data_handlers import load_active_tasks, load_completed_tasks

    for user_id in get_all_user_ids():
        tasks = load_active_tasks(user_id) + load_completed_tasks(user_id)
        for task in tasks:
            task_id = str(task.get("id") or "")
            if not task_id:
                continue
            view = get_task_reminder_view(
                user_id, task_id, str(task.get("title") or "this task")
            )
            if view is not None:
                client.add_view(view)


@handle_errors("creating task reminder view", default_return=None)
def get_task_reminder_view(
    user_id: str, task_id: str, task_title: str
) -> Optional["discord.ui.View"]:
    """
    Create a Discord View with buttons for task reminder actions.

    Args:
        user_id: The user's internal user ID
        task_id: The task ID
        task_title: The task title

    Returns:
        discord.ui.View with buttons for task reminder actions
    """

    class TaskReminderView(discord.ui.View):
        # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
        def __init__(self, user_id: str, task_id: str, task_title: str):
            """
            Initialize a Discord task reminder view with buttons.

            Args:
                user_id: The user's internal user ID
                task_id: The task ID to display in the reminder
                task_title: The title of the task to display
            """
            super().__init__(timeout=None)  # No timeout - buttons persist
            self.user_id = user_id
            self.task_id = task_id
            self.task_title = task_title

        @discord.ui.button(
            label="Done",
            style=discord.ButtonStyle.success,
            custom_id=f"task_complete_{user_id}_{task_id}",
        )
        @handle_errors(
            "completing task from reminder", context={"component": "discord"}
        )
        async def complete_task_button(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Handle Complete Task button click"""
            if not await _require_task_owner(interaction, self.user_id):
                return
            await interaction.response.defer()

            from communication.message_processing.interaction_manager import (
                handle_user_message,
            )

            discord_user_id = str(interaction.user.id)
            from core import get_user_id_by_identifier

            internal_user_id = get_user_id_by_identifier(discord_user_id)

            if internal_user_id:
                from tasks.task_breakdown import next_open_step_id

                target_id = (
                    next_open_step_id(internal_user_id, self.task_id) or self.task_id
                )
                message = f"complete task {target_id}"
                response = handle_user_message(internal_user_id, message, "discord")
                await interaction.followup.send(response.message, ephemeral=True)
            else:
                await interaction.followup.send(
                    "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                    ephemeral=True,
                )

        @discord.ui.button(
            label="Snooze",
            style=discord.ButtonStyle.secondary,
            custom_id=f"task_remind_later_{user_id}_{task_id}",
        )
        @handle_errors(
            "opening task reminder snooze choices", context={"component": "discord"}
        )
        async def remind_later_button(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Handle Remind Me Later by asking when to ping again."""
            if not await _require_task_owner(interaction, self.user_id):
                return
            await interaction.response.defer()

            from communication.message_processing.interaction_manager import (
                handle_user_message,
            )
            from core import get_user_id_by_identifier

            internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
            if not internal_user_id:
                await interaction.followup.send(
                    "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                    ephemeral=True,
                )
                return

            response = handle_user_message(
                internal_user_id, f"snooze task {self.task_id}", "discord"
            )
            view = None
            if not response.completed:
                view = get_task_snooze_choice_view(
                    internal_user_id, self.task_id, self.task_title
                )
            if view is not None:
                await interaction.followup.send(
                    response.message, view=view, ephemeral=True
                )
            else:
                await interaction.followup.send(response.message, ephemeral=True)

        @discord.ui.button(
            label="More",
            style=discord.ButtonStyle.secondary,
            custom_id=f"task_more_{user_id}_{task_id}",
            row=1,
        )
        @handle_errors("showing task reminder help", context={"component": "discord"})
        async def more_button(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Handle More button click - show additional information"""
            if not await _require_task_owner(interaction, self.user_id):
                return
            short_id = display_short_id(
                record_id=self.task_id,
                kind="task",
            ) or (self.task_id[:8] if len(self.task_id) > 8 else self.task_id)
            more_info = (
                f"**Task: {self.task_title}**\n\n"
                f"**To complete this task:**\n"
                f"* Reply: `complete task {short_id}`\n"
                f'* Or: `complete task "{self.task_title}"`\n'
                f"* Or: `/tasks` to see all your tasks\n\n"
                f"**To snooze this reminder** (due date stays the same):\n"
                f"* `snooze task {short_id} for 1 hour`\n"
                f"* `snooze task {short_id} until tonight`\n"
                f"* `snooze task {short_id} until next week`\n"
                f"* `snooze task {short_id} until Friday 3pm`\n\n"
                f"**To skip this time** (repeating tasks move to the next occurrence):\n"
                f"* `skip task {short_id}`\n\n"
                f"**Break down with AI** (review smaller steps before saving):\n"
                f"* `simplify task {short_id}`\n"
                f"* `simplify task {short_id} to wipe the kitchen counter`\n\n"
                f"**Task ID:** `{short_id}`"
            )
            await interaction.response.send_message(more_info, ephemeral=True)

        @discord.ui.button(
            label="Break down with AI",
            style=discord.ButtonStyle.primary,
            custom_id=f"task_simplify_{user_id}_{task_id}",
            row=0,
        )
        @handle_errors(
            "suggesting smaller task steps", context={"component": "discord"}
        )
        async def simplify_button(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Suggest smaller steps and let the user save them as subtasks."""
            if not await _require_task_owner(interaction, self.user_id):
                return
            await interaction.response.defer(ephemeral=True)
            from communication.message_processing.interaction_manager import (
                handle_user_message,
            )
            from core import get_user_id_by_identifier

            internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
            if not internal_user_id:
                await interaction.followup.send(
                    "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                    ephemeral=True,
                )
                return
            response = handle_user_message(
                internal_user_id, f"simplify task {self.task_id}", "discord"
            )
            steps = []
            rich_data = response.rich_data if isinstance(response.rich_data, dict) else {}
            raw_steps = rich_data.get("steps")
            if isinstance(raw_steps, list):
                steps = [str(step).strip() for step in raw_steps if str(step).strip()]
            view = get_task_simplify_view(
                internal_user_id, self.task_id, self.task_title, steps
            ) if rich_data.get("interaction_view") == "task_simplify" or steps else None
            if view is not None:
                await interaction.followup.send(
                    response.message, view=view, ephemeral=True
                )
            else:
                await interaction.followup.send(response.message, ephemeral=True)

    return TaskReminderView(user_id, task_id, task_title)


@handle_errors("creating task reminder snooze choice view", default_return=None)
def get_task_snooze_choice_view(
    user_id: str, task_id: str, task_title: str
) -> Optional["discord.ui.View"]:
    """Create buttons for 1 hour, tonight/tomorrow morning, next week, and custom snooze."""
    from tasks.task_reminder_snooze import tonight_snooze_label

    tonight_label = tonight_snooze_label(user_id)
    tonight_command = (
        "until tomorrow morning"
        if tonight_label.lower().startswith("tomorrow")
        else "until tonight"
    )

    class TaskSnoozeChoiceView(discord.ui.View):
        # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
        def __init__(self, user_id: str, task_id: str, task_title: str):
            """Store the task to snooze for the choice buttons."""
            super().__init__(timeout=300)
            self.user_id = user_id
            self.task_id = task_id
            self.task_title = task_title

        @handle_errors(
            "running task reminder snooze command", context={"component": "discord"}
        )
        async def _run_snooze_command(
            self, interaction: discord.Interaction, command: str
        ) -> None:
            """Defer and run a channel-agnostic snooze command."""
            if not await _require_task_owner(interaction, self.user_id):
                return
            await interaction.response.defer()
            from communication.message_processing.interaction_manager import (
                handle_user_message,
            )
            from core import get_user_id_by_identifier

            internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
            if not internal_user_id:
                await interaction.followup.send(
                    "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                    ephemeral=True,
                )
                return
            response = handle_user_message(internal_user_id, command, "discord")
            await interaction.followup.send(response.message, ephemeral=True)

        @discord.ui.button(label="1 hour", style=discord.ButtonStyle.primary)
        @handle_errors("snoozing task reminder 1 hour", context={"component": "discord"})
        async def snooze_one_hour(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Snooze the reminder for one hour."""
            await self._run_snooze_command(
                interaction, f"snooze task {self.task_id} for 1 hour"
            )

        @discord.ui.button(label=tonight_label, style=discord.ButtonStyle.primary)
        @handle_errors(
            "snoozing task reminder tonight or morning", context={"component": "discord"}
        )
        async def snooze_tonight(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Snooze until tonight, or tomorrow morning when it is already evening."""
            await self._run_snooze_command(
                interaction, f"snooze task {self.task_id} {tonight_command}"
            )

        @discord.ui.button(label="Next week", style=discord.ButtonStyle.primary)
        @handle_errors("snoozing task reminder next week", context={"component": "discord"})
        async def snooze_next_week(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Snooze the reminder until next week."""
            await self._run_snooze_command(
                interaction, f"snooze task {self.task_id} until next week"
            )

        @discord.ui.button(label="Custom", style=discord.ButtonStyle.secondary)
        @handle_errors("opening custom task reminder snooze modal", context={"component": "discord"})
        async def snooze_custom(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Open a modal so the user can type a custom snooze time."""
            if not await _require_task_owner(interaction, self.user_id):
                return
            await interaction.response.send_modal(
                _TaskSnoozeCustomModal(self.user_id, self.task_id, self.task_title)
            )

    return TaskSnoozeChoiceView(user_id, task_id, task_title)


class _TaskSnoozeCustomModal(discord.ui.Modal, title="Remind me when?"):
    """Collect a custom snooze time without changing the task due date."""

    when_input = discord.ui.TextInput(
        label="When",
        placeholder="Friday 3pm, in 20 minutes, next Tuesday morning",
        max_length=80,
        required=True,
    )

    # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
    def __init__(self, user_id: str, task_id: str, task_title: str):
        """Store the task this custom snooze applies to."""
        super().__init__(timeout=300)
        self.user_id = user_id
        self.task_id = task_id
        self.task_title = task_title

    @handle_errors(
        "submitting custom task reminder snooze", context={"component": "discord"}
    )
    async def on_submit(self, interaction: discord.Interaction) -> None:
        """Snooze the reminder until the typed time."""
        if not await _require_task_owner(interaction, self.user_id):
            return
        await interaction.response.defer(ephemeral=True)
        from communication.message_processing.interaction_manager import (
            handle_user_message,
        )
        from core import get_user_id_by_identifier

        internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
        if not internal_user_id:
            await interaction.followup.send(
                "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                ephemeral=True,
            )
            return
        when = str(self.when_input.value or "").strip()
        response = handle_user_message(
            internal_user_id,
            f"snooze task {self.task_id} until {when}",
            "discord",
        )
        await interaction.followup.send(response.message, ephemeral=True)


@handle_errors("creating task breakdown view", default_return=None)
def get_task_simplify_view(
    user_id: str,
    task_id: str,
    task_title: str,
    steps: list[str] | None = None,
) -> Optional["discord.ui.View"]:
    """Create buttons that save suggested steps under the original task."""
    cleaned = [str(step).strip() for step in steps or [] if str(step).strip()][:5]

    class TaskBreakdownView(discord.ui.View):
        # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
        def __init__(self, user_id: str, task_id: str, task_title: str, steps: list[str]):
            """Store the suggested steps for this task."""
            super().__init__(timeout=300)
            self.user_id = user_id
            self.task_id = task_id
            self.task_title = task_title
            self.steps = steps
            if steps:
                self.add_item(_StepSelect(self))
            else:
                self.remove_item(self.add_all)

        @handle_errors("checking task breakdown owner", default_return=False)
        async def interaction_check(self, interaction: discord.Interaction) -> bool:
            """Keep suggested steps attached to their requesting account."""
            from core import get_user_id_by_identifier

            if get_user_id_by_identifier(str(interaction.user.id)) != self.user_id:
                await interaction.response.send_message(
                    "These steps belong to another account.", ephemeral=True
                )
                return False
            if self.is_finished():
                await interaction.response.send_message(
                    "This review has ended. Open the task again to add steps.", ephemeral=True
                )
                return False
            return True

        @handle_errors("finishing task step review", default_return=None)
        def finish_review(self) -> None:
            """Disable this review and clear only its matching text prompt."""
            from communication.command_handlers.task_handler import PENDING_SIMPLIFY

            pending = PENDING_SIMPLIFY.get(self.user_id) or {}
            if pending.get("task_id") == self.task_id and pending.get("steps") == self.steps:
                PENDING_SIMPLIFY.pop(self.user_id, None)
            for child in self.children:
                if isinstance(child, (discord.ui.Button, discord.ui.Select)):
                    child.disabled = True
            self.stop()

        @handle_errors("adding chosen task steps", context={"component": "discord"})
        async def add_steps(
            self, interaction: discord.Interaction, titles: list[str]
        ) -> None:
            """Save the chosen steps under the original task."""
            await interaction.response.defer(ephemeral=True)
            from core import get_user_id_by_identifier
            from tasks.task_breakdown import add_task_subtasks

            internal_user_id = get_user_id_by_identifier(str(interaction.user.id))
            if internal_user_id != self.user_id:
                await interaction.followup.send(
                    "❌ MHM could not find an account linked to your Discord profile, so this button did not submit a change. Send /start to create or link an account, then try the command again.",
                    ephemeral=True,
                )
                return
            result = add_task_subtasks(internal_user_id, self.task_id, titles)
            message = result.message if result else (
                "I couldn't confirm which steps were added. Check 'list tasks' before adding them again."
            )
            if result and result.success:
                self.finish_review()
                await interaction.edit_original_response(view=self)
            await interaction.followup.send(message, ephemeral=True)

        @discord.ui.button(label="Add all", style=discord.ButtonStyle.primary, row=1)
        @handle_errors("adding all suggested task steps", context={"component": "discord"})
        async def add_all(
            self, interaction: discord.Interaction, button: discord.ui.Button
        ):
            """Save every suggested step."""
            await self.add_steps(interaction, list(self.steps))

        @discord.ui.button(label="Add my own step", style=discord.ButtonStyle.secondary, row=1)
        @handle_errors("opening custom task step", context={"component": "discord"})
        async def own_step(self, interaction: discord.Interaction, button: discord.ui.Button):
            """Let the user write a step without a model request."""
            await interaction.response.send_modal(_OwnStepModal(self))

        @discord.ui.button(label="Cancel", style=discord.ButtonStyle.secondary, row=1)
        @handle_errors("cancelling task step review", context={"component": "discord"})
        async def cancel(self, interaction: discord.Interaction, button: discord.ui.Button):
            """Dismiss suggestions without changing the task."""
            self.finish_review()
            await interaction.response.edit_message(
                content="Okay, I left the task as it is.", view=self
            )

    class _OwnStepModal(discord.ui.Modal, title="Add my own step"):
        """Save a user-written step using the same validation as suggested steps."""

        step_input = discord.ui.TextInput(
            label="One small action", placeholder="Find the dentist's phone number",
            max_length=120, required=True,
        )

        # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
        def __init__(self, parent_view: TaskBreakdownView):
            super().__init__(timeout=300)
            self.parent_view = parent_view

        @handle_errors("saving custom task step", context={"component": "discord"})
        async def on_submit(self, interaction: discord.Interaction) -> None:
            """Require the original owner and an open review before saving."""
            if await self.parent_view.interaction_check(interaction):
                await self.parent_view.add_steps(interaction, [str(self.step_input.value).strip()])

    class _StepSelect(discord.ui.Select):
        # ERROR_HANDLING_EXCLUDE: Simple constructor that only sets attributes
        def __init__(self, parent_view: TaskBreakdownView):
            """Offer the suggested steps, with all of them selected."""
            options = [
                discord.SelectOption(label=step[:100], value=str(index), default=True)
                for index, step in enumerate(parent_view.steps)
            ]
            super().__init__(
                placeholder="Add selected steps",
                min_values=1,
                max_values=len(options),
                options=options,
                row=0,
            )
            self.parent_view = parent_view

        @handle_errors("adding selected task steps", context={"component": "discord"})
        async def callback(self, interaction: discord.Interaction) -> None:
            """Save the steps the user left selected."""
            titles = [
                self.parent_view.steps[int(value)]
                for value in self.values
                if str(value).isdigit() and int(value) < len(self.parent_view.steps)
            ]
            await self.parent_view.add_steps(interaction, titles)

    return TaskBreakdownView(user_id, task_id, task_title, cleaned)
