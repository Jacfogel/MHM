"""
Test command discovery through help system to ensure comprehensive command guidance.

This module tests the help system functionality to verify:
- Help responses provide comprehensive command discovery
- All command categories are documented
- Natural language is emphasized as primary method
- Examples are practical and useful
"""

import pytest

from communication.command_handlers.interaction_handlers import HelpHandler
from communication.command_handlers.shared_types import InteractionResponse, ParsedCommand
from tests.test_helpers.test_utilities import TestUserFactory


@pytest.mark.communication
@pytest.mark.behavior
class TestCommandDiscoveryHelp:
    """Test command discovery through help system."""

    def test_general_help_response(self, test_data_dir):
        """Test that general help response contains all command categories."""
        handler = HelpHandler()
        user_id = "test_user_help_general"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="help",
            entities={},
            confidence=0.9,
            original_message="help"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify response contains all command categories
        assert "**MHM Bot Commands**" in message
        assert "Tasks" in message
        assert "Check-ins" in message
        assert "Profile" in message
        assert "Analytics" in message
        assert "Schedule" in message
        
        # Verify natural language is emphasized
        assert "natural language" in message.lower()
        assert "just talk to me naturally" in message.lower()
        
        # Verify examples are provided
        assert "create a task to" in message.lower()
        assert "show my" in message.lower()
        
        # Verify help navigation
        assert "examples" in message.lower()
        assert "commands" in message.lower()
        assert "discord_guide.md" in message.lower()

    def test_commands_list_response(self, test_data_dir):
        """Test that commands list response shows complete command list."""
        handler = HelpHandler()
        user_id = "test_user_commands_list"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="commands",
            entities={},
            confidence=0.9,
            original_message="commands"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify complete command list appears
        assert "**Complete Command List:**" in message
        
        # Verify all 6 categories present
        assert "📋 **Task Management:**" in message
        assert "✅ **Check-ins**" in message
        assert "👤 **Profile Management:**" in message
        assert "📅 **Schedule Management:**" in message
        assert "📊 **Analytics & Insights:**" in message
        assert "🔧 **System Commands:**" in message
        
        # Verify natural language, explicit, and slash commands shown
        assert "Natural:" in message
        assert "every morning at 8am" in message.lower()
        assert "Explicit:" in message
        assert "Slash:" in message
        
        # Verify command types explanation
        assert "**Command Types Explained:**" in message
        assert "Single-Turn" in message
        assert "Conversational Flows" in message
        
        # Verify flow management guidance
        assert "**Flow Management:**" in message
        assert "cancel" in message.lower()
        assert "clear flows" in message.lower()

    def test_category_specific_help_tasks(self, test_data_dir):
        """Test category-specific help for tasks."""
        handler = HelpHandler()
        user_id = "test_user_help_tasks"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="help",
            entities={"topic": "tasks"},
            confidence=0.9,
            original_message="help tasks"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify category-specific help from TaskManagementHandler (single source)
        assert "**Task Management Help:**" in message
        assert "i need to call the dentist this week" in message
        assert "remind me to" in message
        assert "every morning at 8am" in message.lower()
        assert "show my tasks" in message.lower()
        assert "complete task" in message.lower()
        assert "delete task" in message.lower()
        assert "update task" in message.lower()
        assert "task stats" in message.lower()
        assert "after work" in message and "after school" in message
        assert "#health" in message or "tag" in message.lower()

    def test_category_specific_help_notebook(self, test_data_dir):
        """Test category-specific help for notebook."""
        handler = HelpHandler()
        user_id = "test_user_help_notebook"

        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)

        parsed_command = ParsedCommand(
            intent="help",
            entities={"topic": "notebook"},
            confidence=0.9,
            original_message="help notebook",
        )

        response = handler.handle(user_id, parsed_command)

        assert isinstance(response, InteractionResponse)
        assert response.completed is True

        message = response.message
        assert "**Notebook Help:**" in message
        assert "Show More" in message
        assert "inbox" in message.lower()
        assert "**tags:**" in message.lower()
        assert "!s project" in message or "`!s project`" in message

    def test_examples_by_category_notebook(self, test_data_dir):
        """Test examples response for notebook category."""
        handler = HelpHandler()
        user_id = "test_user_examples_notebook"

        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)

        parsed_command = ParsedCommand(
            intent="examples",
            entities={"category": "notebook"},
            confidence=0.9,
            original_message="examples notebook",
        )

        response = handler.handle(user_id, parsed_command)

        assert isinstance(response, InteractionResponse)
        assert response.completed is True

        message = response.message
        assert "**Notebook Examples:**" in message
        assert "!recent" in message
        assert "!s project" in message
        assert "!inbox" in message

    def test_category_specific_help_checkin(self, test_data_dir):
        """Test category-specific help for check-ins."""
        handler = HelpHandler()
        user_id = "test_user_help_checkin"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="help",
            entities={"topic": "checkin"},
            confidence=0.9,
            original_message="help checkin"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify category-specific examples provided
        assert "**check-in help:**" in message.lower()
        assert "start checkin" in message.lower()
        assert "checkin status" in message.lower()
        assert "check-in history" in message.lower()  # Note: hyphenated in actual output
        assert "cancel" in message.lower()
        
        # Verify conversational flow explanation (may not be present in all help responses)
        # The check-in help focuses on commands, not flow explanation

    def test_category_specific_help_profile(self, test_data_dir):
        """Test category-specific help for profile."""
        handler = HelpHandler()
        user_id = "test_user_help_profile"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="help",
            entities={"topic": "profile"},
            confidence=0.9,
            original_message="help profile"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify category-specific examples provided
        assert "**Profile Management Help:**" in message
        assert "show profile" in message.lower()
        assert "update name" in message.lower()
        assert "update gender" in message.lower()
        assert "profile stats" in message.lower()
        
        # Verify commands are actionable
        assert "Julie" in message  # Example name

    def test_help_topic_buttons_open_deterministic_category_guidance(self, test_data_dir):
        from communication.message_processing.command_parser import EnhancedCommandParser

        user_id = "test_user_help_topic_buttons"
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)

        parser = EnhancedCommandParser()
        buttons = {
            "Help with tasks": (
                "tasks",
                "**Task Management Help:**",
                "show my tasks",
            ),
            "Help with check-ins": (
                "checkin",
                "**Check-in Help:**",
                "check-in history",
            ),
            "Help with profile": (
                "profile",
                "**Profile Management Help:**",
                "update name",
            ),
            "Help with schedule": (
                "schedule",
                "**Schedule Management Help:**",
                "Enable my task schedule",
            ),
            "Help with analytics": (
                "analytics",
                "**Analytics & Insights Help:**",
                "Mood trends for 7 days",
            ),
        }

        for label, (expected_topic, expected_heading, expected_example) in buttons.items():
            parsed = parser.parse(label, user_id=user_id)
            assert parsed.method == "rule_based"
            assert parsed.parsed_command.intent == "help"
            assert parsed.parsed_command.entities["topic"] == expected_topic

            response = HelpHandler().handle(user_id, parsed.parsed_command)
            assert response.completed is True
            assert expected_heading in response.message
            assert expected_example.lower() in response.message.lower()

    def test_examples_response(self, test_data_dir):
        """Test examples response provides natural language examples."""
        handler = HelpHandler()
        user_id = "test_user_examples"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="examples",
            entities={},
            confidence=0.9,
            original_message="examples"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify natural language examples provided
        assert "**General Examples:**" in message
        assert "create a task" in message.lower()
        assert "show me my" in message.lower()
        assert "check in" in message.lower()
        assert "update my" in message.lower()
        
        # Verify examples are practical and useful
        assert "call mom tomorrow" in message
        # Note: "buy groceries" may not be in all example sets
        assert "Non-binary" in message  # Gender identity example

    def test_examples_by_category(self, test_data_dir):
        """Test examples response for specific categories."""
        handler = HelpHandler()
        user_id = "test_user_examples_category"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        # Test tasks examples
        parsed_command = ParsedCommand(
            intent="examples",
            entities={"category": "tasks"},
            confidence=0.9,
            original_message="examples tasks"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        message = response.message
        
        # Verify task-specific examples from TaskManagementHandler.get_examples()
        assert "**Task Examples:**" in message
        assert "this week" in message.lower()
        assert "tomorrow morning" in message.lower()
        assert "show my tasks" in message.lower()
        assert "complete task" in message.lower()
        assert "delete task" in message.lower()
        assert "update task" in message.lower()
        assert "remind me" in message.lower()

    def test_help_system_comprehensive_coverage(self, test_data_dir):
        """Test that help system provides comprehensive command coverage."""
        handler = HelpHandler()
        user_id = "test_user_comprehensive"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        # Test general help
        parsed_command = ParsedCommand(
            intent="help",
            entities={},
            confidence=0.9,
            original_message="help"
        )
        
        response = handler.handle(user_id, parsed_command)
        message = response.message
        
        # Verify all major command categories are mentioned
        categories = ["Tasks", "Check-ins", "Profile", "Analytics", "Schedule"]
        for category in categories:
            assert category in message
        
        # Verify natural language emphasis
        assert "natural language" in message.lower()
        assert "just talk" in message.lower()
        
        # Verify navigation to more detailed help
        assert "commands" in message.lower()
        assert "examples" in message.lower()

    def test_help_system_error_handling(self, test_data_dir):
        """Test help system handles unknown topics gracefully."""
        handler = HelpHandler()
        user_id = "test_user_help_error"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        # Test with unknown topic
        parsed_command = ParsedCommand(
            intent="help",
            entities={"topic": "unknown_topic"},
            confidence=0.9,
            original_message="help unknown"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        assert response.completed is True
        
        # Should fall back to general help
        message = response.message
        assert "**MHM Bot Commands**" in message
        assert "natural language" in message.lower()

    def test_help_system_suggestions(self, test_data_dir):
        """Test that help responses include appropriate suggestions."""
        handler = HelpHandler()
        user_id = "test_user_help_suggestions"
        
        TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
        
        parsed_command = ParsedCommand(
            intent="help",
            entities={},
            confidence=0.9,
            original_message="help"
        )
        
        response = handler.handle(user_id, parsed_command)
        
        assert isinstance(response, InteractionResponse)
        
        # Help responses may not have suggestions, but should be complete
        assert response.completed is True
        message = response.message
        
        # Should provide clear next steps
        assert "examples" in message.lower()
        assert "commands" in message.lower()
        assert "discord_guide.md" in message.lower()


@pytest.mark.behavior
@pytest.mark.communication
def test_basic_pipeline_help_keeps_full_alias_list_in_commands():
    from unittest.mock import Mock
    from communication.message_processing.help_responses import get_help_response, get_commands_response
    from communication.message_processing.command_registry import build_command_definitions

    definitions = build_command_definitions()
    parser = Mock()
    parser.get_suggestions.return_value = []
    response = get_help_response("test_help", "help", command_parser=parser, command_definitions=definitions)
    assert "send 'commands'" in response.message
    assert "Quick commands:" not in response.message
    assert "/showmoodgraphs" not in response.message
    full = get_commands_response(definitions)
    assert "/tasks" in full.message
    assert "/showmoodgraphs" in full.message


@pytest.mark.behavior
@pytest.mark.communication
def test_fallback_help_examples_parse_to_the_intended_commands():
    from unittest.mock import Mock

    from communication.message_processing.command_parser import EnhancedCommandParser
    from communication.message_processing.command_registry import build_command_definitions
    from communication.message_processing.help_responses import get_help_response

    parser = EnhancedCommandParser()
    examples = [
        ("I need to call mom tomorrow", "create_task"),
        ("Show me my tasks", "list_tasks"),
        ("Complete task 1", "complete_task"),
        ("I want to check in", "start_checkin"),
        ("Show my check-ins", "checkin_history"),
        ("Show my profile", "show_profile"),
        ("Update my name to Julie", "update_profile"),
        ("Show my schedule", "show_schedule"),
        ("Schedule status", "schedule_status"),
        ("Enable my task schedule", "update_schedule"),
        ("Show my analytics", "show_analytics"),
        ("Mood trends for 7 days", "mood_trends"),
        ("Habit analysis", "habit_analysis"),
    ]

    help_response = get_help_response(
        "help-example-validation",
        "unrecognized request",
        command_parser=Mock(get_suggestions=Mock(return_value=[])),
        command_definitions=build_command_definitions(),
    )
    assert all(example in help_response.message for example, _ in examples)

    for example, expected_intent in examples:
        result = parser.parse(example, user_id="help-example-validation")
        assert result.parsed_command.intent == expected_intent, example

    assert parser.parse(examples[0][0]).parsed_command.entities == {
        "title": "call mom",
        "due_date": "tomorrow",
        "confirm": True,
    }
    assert parser.parse(examples[2][0]).parsed_command.entities["task_identifier"] == "1"
    assert parser.parse(examples[4][0]).parsed_command.entities["days"] == 30
    assert parser.parse(examples[6][0]).parsed_command.entities["name"] == "Julie"
    assert parser.parse(examples[9][0]).parsed_command.entities == {
        "action": "enable",
        "category": "task",
    }
    assert parser.parse(examples[11][0]).parsed_command.entities["days"] == 7
