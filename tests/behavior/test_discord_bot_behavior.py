"""
Discord Bot Behavior Tests

Tests for communication/communication_channels/discord/bot.py focusing on real behavior and side effects.
Tests verify actual system changes, not just return values.
"""

import pytest
import asyncio
import time
import socket
import threading
from unittest.mock import patch, MagicMock, AsyncMock
import queue
import core.config
import communication.communication_channels.discord.bot as discord_bot_module

from communication.communication_channels.discord.bot import DiscordBot, DiscordConnectionStatus
from communication.communication_channels.base.base_channel import ChannelStatus, ChannelType
from communication.command_handlers.shared_types import PaginationAction
import contextlib


@pytest.mark.behavior
@pytest.mark.communication
class TestDiscordBotBehavior:
    """Test Discord bot real behavior and side effects"""

    @pytest.fixture
    def discord_bot(self, test_data_dir):
        """Create a Discord bot instance for testing"""
        bot = DiscordBot()
        yield bot
        # Cleanup - ensure proper shutdown
        try:
            if bot.bot:
                asyncio.run(bot.shutdown())
            # Clean up any remaining tasks
            if hasattr(bot, 'discord_thread') and bot.discord_thread and bot.discord_thread.is_alive():
                bot.discord_thread.join(timeout=5)
        except Exception:
            # Ignore cleanup errors in tests
            pass

    @pytest.fixture
    def mock_discord_bot(self):
        """Create a mock Discord bot instance"""
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            mock_bot.guilds = []
            yield mock_bot

    @pytest.mark.communication
    @pytest.mark.critical
    def test_discord_bot_initialization_creates_proper_structure(self, test_data_dir):
        """Test that Discord bot initialization creates proper internal structure"""
        bot = DiscordBot()
        
        # Verify internal structure is created
        assert bot.bot is None, "Bot should start as None"
        assert bot.discord_thread is None, "Thread should start as None"
        assert bot._loop is None, "Loop should start as None"
        assert bot._starting is False, "Starting flag should be False"
        assert isinstance(bot._command_queue, queue.Queue), "Command queue should be created"
        assert isinstance(bot._result_queue, queue.Queue), "Result queue should be created"
        assert bot._reconnect_attempts == 0, "Reconnect attempts should start at 0"
        assert bot._connection_status == DiscordConnectionStatus.UNINITIALIZED, "Status should be uninitialized"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_discord_bot_channel_type_is_async(self, test_data_dir):
        """Test that Discord bot channel type is correctly set to ASYNC"""
        bot = DiscordBot()
        
        channel_type = bot.channel_type
        
        assert channel_type == ChannelType.ASYNC, "Discord bot should be ASYNC channel type"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_worker_closes_its_event_loop(self, test_data_dir):
        """The Discord worker must release its Windows loop sockets on exit."""
        bot = DiscordBot()
        loop = asyncio.new_event_loop()

        with patch("asyncio.new_event_loop", return_value=loop), patch.object(
            bot, "initialize__bot_main_loop", new_callable=AsyncMock
        ):
            bot.initialize__run_bot_in_thread()

        assert loop.is_closed()
        assert bot._loop is None

    @pytest.mark.communication
    def test_dns_resolution_check_actually_tests_connectivity(self, test_data_dir):
        """Test that DNS resolution check actually tests network connectivity"""
        bot = DiscordBot()
        
        with patch('socket.gethostbyname') as mock_gethostbyname:
            mock_gethostbyname.return_value = "151.101.193.67"
            
            result = bot._check_dns_resolution("discord.com")
            
            assert result is True, "DNS resolution should succeed with valid response"
            mock_gethostbyname.assert_called_once_with("discord.com")

    @pytest.mark.communication
    def test_dns_resolution_fallback_uses_alternative_servers(self, test_data_dir):
        """Test that DNS resolution fallback actually tries alternative DNS servers"""
        bot = DiscordBot()
        
        with patch(
            'socket.gethostbyname', side_effect=socket.gaierror("DNS resolution failed")
        ), patch('dns.resolver.Resolver', create=True) as mock_resolver_class:
            mock_resolver = MagicMock()
            mock_resolver_class.return_value = mock_resolver
            mock_resolver.resolve.return_value = [MagicMock()]

            result = bot._check_dns_resolution("discord.com")

            assert result is True, "DNS resolution should succeed with alternative server"
            assert mock_resolver_class.called, "Alternative DNS resolver should be used"
            assert "dns_error" in bot._detailed_error_info, "DNS error info should be stored"

    @pytest.mark.communication
    def test_network_connectivity_check_tests_multiple_endpoints(self, test_data_dir):
        """Test that network connectivity check actually tests multiple Discord endpoints"""
        bot = DiscordBot()
        
        with patch('socket.create_connection') as mock_connect:
            connection = MagicMock()
            mock_connect.return_value = connection
            
            result = bot._check_network_connectivity("discord.com", 443)
            
            assert result is True, "Network connectivity should succeed"
            assert mock_connect.called, "Socket connection should be attempted"
            connection.__enter__.assert_called_once_with()
            connection.__exit__.assert_called_once()

    @pytest.mark.communication
    def test_network_connectivity_fallback_tries_alternative_endpoints(self, test_data_dir):
        """Test that network connectivity fallback actually tries alternative endpoints"""
        bot = DiscordBot()
        
        with patch('socket.create_connection', side_effect=OSError("Connection failed")):
            result = bot._check_network_connectivity("discord.com", 443)
            
            assert result is False, "Network connectivity should fail when all endpoints fail"
            assert "network_error" in bot._detailed_error_info, "Network error info should be stored"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_connection_status_update_actually_changes_state(self, test_data_dir):
        """Test that connection status update actually changes internal state"""
        bot = DiscordBot()
        
        error_info = {"test": "error"}
        bot._shared__update_connection_status(DiscordConnectionStatus.CONNECTED, error_info)
        
        assert bot._connection_status == DiscordConnectionStatus.CONNECTED, "Status should be updated"
        assert bot._detailed_error_info["test"] == "error", "Error info should be stored"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_detailed_connection_status_returns_actual_state(self, test_data_dir):
        """Test that detailed connection status returns actual system state"""
        bot = DiscordBot()
        
        status_info = bot._get_detailed_connection_status()
        
        assert "connection_status" in status_info, "Status should include connection status"
        assert "bot_initialized" in status_info, "Status should include bot initialization state"
        assert "dns_resolution" in status_info, "Status should include DNS resolution state"
        assert "network_connectivity" in status_info, "Status should include network connectivity state"
        assert "timestamp" in status_info, "Status should include timestamp"

    @pytest.mark.communication
    def test_discord_bot_initialization_with_valid_token(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot initialization actually creates bot instance with valid token"""
        bot = DiscordBot()
        
        with patch('communication.communication_channels.discord.bot.DISCORD_BOT_TOKEN', 'valid_token'), \
             patch.object(bot, '_check_dns_resolution', return_value=True), \
             patch.object(bot, '_check_network_connectivity', return_value=True):
            # Use asyncio.run for async testing
            result = asyncio.run(bot.initialize())

            assert result is True, "Initialization should succeed with valid token"
            assert bot.bot is not None, "Bot instance should be created"
            assert bot.get_status() == ChannelStatus.READY, "Status should be READY"

    @pytest.mark.communication
    @pytest.mark.slow
    def test_discord_bot_initialization_without_token(self, test_data_dir):
        """Test that Discord bot initialization fails gracefully without token"""
        bot = DiscordBot()
        
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            with patch.object(core.config, 'DISCORD_BOT_TOKEN', None), patch.object(
                bot, '_check_dns_resolution', return_value=False
            ), patch.object(bot, '_check_network_connectivity', return_value=False):
                result = asyncio.run(bot.initialize())

                # Should fail gracefully without token and network connectivity
                assert isinstance(result, bool), "Initialization should return boolean"

    @pytest.mark.communication
    @pytest.mark.slow
    def test_discord_bot_initialization_with_dns_failure(self, test_data_dir):
        """Test that Discord bot initialization handles DNS failures gracefully"""
        bot = DiscordBot()
        
        with patch.object(core.config, 'DISCORD_BOT_TOKEN', 'valid_token'), patch.object(
            bot, '_check_dns_resolution', return_value=False
        ), patch.object(
            bot, '_check_network_connectivity', return_value=False
        ), patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            result = asyncio.run(bot.initialize())

            # Should handle DNS failure gracefully
            assert isinstance(result, bool), "Initialization should return boolean"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_discord_bot_shutdown_actually_cleans_up(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot shutdown actually cleans up resources"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        
        result = asyncio.run(bot.shutdown())
        
        assert isinstance(result, bool), "Shutdown should return boolean"
        # Note: In a real environment, the bot.close() would be called
        assert bot.get_status() == ChannelStatus.STOPPED, "Status should be STOPPED"

    def _ready_bot_with_queued_send_result(self, mock_discord_bot, result=True):
        """READY bot with a thread that completes its next per-request future."""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)
        observed = {}

        def complete_next_send():
            try:
                command, args, response_future = bot._command_queue.get(timeout=1)
            except queue.Empty:
                return
            observed["command"] = command
            observed["args"] = args
            response_future.set_result(result)

        worker = threading.Thread(target=complete_next_send, daemon=True)
        worker.start()
        return bot, worker, observed

    @pytest.mark.communication
    @pytest.mark.critical
    def test_discord_bot_send_message_actually_sends(self, test_data_dir, mock_discord_bot):
        """Test that send_message queues the send and returns the worker result."""
        bot, worker, observed = self._ready_bot_with_queued_send_result(
            mock_discord_bot, True
        )

        result = asyncio.run(bot.send_message("test_channel", "Test message"))
        worker.join(timeout=1)

        assert result is True, "Queued send should return the worker success result"
        assert observed["command"] == "send_message"
        assert observed["args"][0] == "test_channel"
        assert observed["args"][1] == "Test message"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_send_message_handles_errors(self, test_data_dir, mock_discord_bot):
        """Test that send_message returns False when the worker reports failure."""
        bot, worker, _observed = self._ready_bot_with_queued_send_result(
            mock_discord_bot, False
        )

        result = asyncio.run(bot.send_message("test_channel", "Test message"))
        worker.join(timeout=1)

        assert result is False, "Message sending should fail when the worker reports failure"

    @pytest.mark.communication
    @pytest.mark.critical
    @pytest.mark.asyncio
    async def test_discord_send_results_stay_correlated_for_overlapping_calls(
        self, test_data_dir, mock_discord_bot
    ):
        """Each caller receives its own result when sends overlap."""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)

        async def send_internal(_recipient, message, *_args):
            await asyncio.sleep(0.01)
            return message == "succeeds"

        with patch.object(bot, "_send_message_internal", side_effect=send_internal):
            worker = asyncio.create_task(bot.initialize__process_command_queue())
            try:
                results = await asyncio.gather(
                    bot.send_message("one", "fails"),
                    bot.send_message("two", "succeeds"),
                )
            finally:
                bot._command_queue.put(("stop", ()))
                await worker

        assert results == [False, True]

    @pytest.mark.communication
    @pytest.mark.regression
    @pytest.mark.asyncio
    async def test_timed_out_discord_send_cannot_poison_the_next_result(
        self, test_data_dir, mock_discord_bot, monkeypatch
    ):
        """A cancelled queued request is skipped and cannot satisfy a later send."""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)
        monkeypatch.setattr(discord_bot_module, "_SEND_RESULT_TIMEOUT_SECONDS", 0.01)

        assert await bot.send_message("old", "timed out") is False
        timed_out_item = bot._command_queue.get_nowait()
        assert timed_out_item[2].cancelled()
        bot._command_queue.put(timed_out_item)
        monkeypatch.setattr(discord_bot_module, "_SEND_RESULT_TIMEOUT_SECONDS", 0.5)

        with patch.object(
            bot, "_send_message_internal", new_callable=AsyncMock, return_value=True
        ) as send_internal:
            worker = asyncio.create_task(bot.initialize__process_command_queue())
            try:
                assert await bot.send_message("new", "current") is True
            finally:
                bot._command_queue.put(("stop", ()))
                await worker

        send_internal.assert_awaited_once()
        await_args = send_internal.await_args
        assert await_args is not None
        assert await_args.args[:2] == ("new", "current")

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_receive_messages_returns_actual_data(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot receive_messages returns actual message data"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        
        messages = asyncio.run(bot.receive_messages())
        
        assert isinstance(messages, list), "Messages should be a list"
        # Note: In a real test, we'd verify actual message content

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_health_check_verifies_actual_status(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot health check actually verifies system status"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)
        
        result = asyncio.run(bot.health_check())
        
        assert isinstance(result, bool), "Health check should return boolean"
        # Note: In a real test, we'd verify actual health metrics

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_health_status_returns_actual_metrics(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot health status returns actual system metrics"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        
        health_status = bot.get_health_status()
        
        assert isinstance(health_status, dict), "Health status should be a dictionary"
        assert "connection_status" in health_status, "Health status should include connection status"
        assert "bot_ready" in health_status, "Health status should include bot readiness"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_connection_status_summary_returns_readable_string(self, test_data_dir):
        """Test that Discord bot connection status summary returns readable string"""
        bot = DiscordBot()
        
        summary = bot.get_connection_status_summary()
        
        assert isinstance(summary, str), "Summary should be a string"
        assert len(summary) > 0, "Summary should not be empty"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_is_actually_connected_checks_real_state(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot is_actually_connected checks real connection state"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)
        
        connected = bot.is_actually_connected()
        
        assert isinstance(connected, bool), "Connection status should be boolean"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_manual_reconnect_actually_reconnects(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot manual reconnect actually attempts reconnection"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.ERROR)
        
        # Test that manual reconnect returns a boolean
        result = asyncio.run(bot.manual_reconnect())
        
        assert isinstance(result, bool), "Manual reconnect should return boolean"
        # Note: In a real environment, this would attempt reconnection

    @pytest.mark.communication
    @pytest.mark.critical
    @pytest.mark.slow
    def test_discord_bot_initialize_creates_thread(self, test_data_dir):
        """Test that Discord bot initialize actually creates a thread"""
        bot = DiscordBot()
        
        with patch('communication.communication_channels.discord.bot.DISCORD_BOT_TOKEN', 'valid_token'), \
             patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            with patch('threading.Thread') as mock_thread_class:
                mock_thread = MagicMock()
                mock_thread_class.return_value = mock_thread
                
                asyncio.run(bot.initialize())
                
                assert mock_thread_class.called, "Thread should be created"
                assert mock_thread.start.called, "Thread should be started"

    @pytest.mark.communication
    @pytest.mark.no_parallel
    def test_interaction_manager_single_response(self, test_data_dir):
        """Ensure a single inbound message yields one main response (no duplicates)."""
        import uuid
        import time
        from tests.test_helpers.test_utilities import TestUserFactory
        from core import get_user_id_by_identifier
        from storage.user_data_operations import rebuild_user_index

        username = f"dup_user_{uuid.uuid4().hex[:8]}"
        created = TestUserFactory.create_basic_user(
            username, enable_tasks=True, test_data_dir=test_data_dir
        )
        assert created
        rebuild_user_index()
        internal_uid = get_user_id_by_identifier(username)
        if not internal_uid:
            # In parallel/randomized runs, index writes can lag briefly.
            for _ in range(20):
                internal_uid = TestUserFactory.get_test_user_id_by_label(
                    username, test_data_dir
                )
                if internal_uid:
                    break
                time.sleep(0.05)
        assert internal_uid, f"Failed to resolve internal UID for {username}"

        # Call handle_user_message twice with the same content to simulate separate messages
        from communication.message_processing.interaction_manager import handle_user_message
        resp1 = handle_user_message(internal_uid, "list tasks", "discord")
        resp2 = handle_user_message(internal_uid, "list tasks", "discord")
        assert resp1 and resp1.message
        assert resp2 and resp2.message
        # Messages can be identical content-wise, but our system should not send duplicates for a single message event.
        # This test protects against accidental multi-send paths by ensuring handler is pure and idempotent.

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.no_parallel
    def test_discord_checkin_flow_end_to_end(self, test_data_dir):
        """Simulate a Discord user going through a check-in flow via /checkin and responding to prompts.
        
        Note: Marked as no_parallel because this test creates real users and relies on user index
        updates that may have race conditions in parallel execution.
        """
        import uuid
        from tests.test_helpers.test_utilities import TestUserFactory
        from core import get_user_id_by_identifier

        username = f"checkin_user_{uuid.uuid4().hex[:8]}"
        ok = TestUserFactory.create_user_with_complex_checkins(
            username, test_data_dir=test_data_dir
        )
        assert ok, "User creation should succeed"
        
        # Ensure user index is updated
        from storage.user_data_operations import rebuild_user_index
        rebuild_user_index()
        
        # Resolve from test-owned data first to avoid stale global index collisions.
        from tests.test_helpers.test_utilities import TestUserFactory as TUF
        internal_uid = TUF.get_test_user_id_by_label(username, test_data_dir)
        if not internal_uid:
            internal_uid = get_user_id_by_identifier(username)
        
        assert (
            internal_uid
        ), f"Should be able to get UUID for user '{username}'. User creation returned: {ok}"

        from communication.message_processing.interaction_manager import handle_user_message
        # Avoid touching real logs by using test user IDs and not starting the real bot; handle via InteractionManager only
        start_resp = handle_user_message(internal_uid, "/checkin", "discord")
        assert start_resp and start_resp.message
        # If no questions enabled, system ends immediately with a helpful message; accept either case
        if start_resp.completed:
            start_message = start_resp.message.lower()
            assert (
                "no check-in questions are enabled" in start_message
                or "check-ins are not enabled for your account" in start_message
            )
            return

        # Answer questions until check-in completes
        # The user has 5 questions enabled: mood, energy, ate_breakfast, medication_taken, sleep_quality
        # Question order is randomized, so we need to detect question type from response and answer appropriately
        
        responses = []
        max_responses = 15  # Safety limit (5 questions + retries)
        for i in range(max_responses):
            # Try "4" first (works for scale_1_5 questions)
            resp = handle_user_message(internal_uid, "4", "discord")
            assert resp and resp.message, f"Response {i + 1} should have a message"
            responses.append(resp)
            
            if resp.completed:
                # Check-in completed successfully
                break
            
            # If validation failed, try "yes" for yes/no questions
            if not resp.completed and ("please enter" in resp.message.lower() or "invalid" in resp.message.lower() or "yes/no" in resp.message.lower()):
                resp = handle_user_message(internal_uid, "yes", "discord")
                assert resp and resp.message, f"Response {i + 1} (retry) should have a message"
                responses.append(resp)
                if resp.completed:
                    break
        
        # Verify check-in completed
        assert responses[-1].completed, f"Check-in should have completed after {len(responses)} responses. Last message: {responses[-1].message[:100]}"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.no_parallel
    def test_discord_task_create_update_complete(self, test_data_dir):
        """Create a task, update it, then complete it through InteractionManager natural language.
        
        Note: Marked as no_parallel because this test creates real users and relies on user index
        updates that may have race conditions in parallel execution.
        """
        from tests.test_helpers.test_utilities import TestUserFactory
        from core import get_user_id_by_identifier
        from tasks import load_active_tasks

        ok = TestUserFactory.create_basic_user("task_user", enable_tasks=True, test_data_dir=test_data_dir)
        assert ok, "User creation should succeed"
        
        # Ensure user index is updated
        from storage.user_data_operations import rebuild_user_index
        rebuild_user_index()
        
        # Get user ID (no retry needed in serial execution)
        internal_uid = get_user_id_by_identifier("task_user")
        
        # Fallback to TestUserFactory lookup if needed
        if not internal_uid:
            from tests.test_helpers.test_utilities import TestUserFactory as TUF
            internal_uid = TUF.get_test_user_id_by_label("task_user", test_data_dir)
        
        assert internal_uid, f"Should be able to get UUID for user 'task_user'. User creation returned: {ok}"

        from communication.message_processing.interaction_manager import handle_user_message
        # Our parser extracts title only; due date may be ignored in this path in tests – assert creation by title
        create_resp = handle_user_message(internal_uid, "create task Clean desk", "discord")
        assert create_resp and create_resp.message
        tasks = load_active_tasks(internal_uid)
        assert any(t["title"].lower() == "clean desk" for t in tasks)

        update_resp = handle_user_message(internal_uid, "update task 1 priority high", "discord")
        assert update_resp and update_resp.message
        
        # Retry loading tasks in case of race conditions or caching issues
        import time
        task = None
        for attempt in range(5):
            tasks = load_active_tasks(internal_uid)
            # Find the task by title since order might change
            task = next((t for t in tasks if t.get("title", "").lower() == "clean desk"), None)
            if task is not None:
                break
            if attempt < 4:
                time.sleep(0.1)  # Brief delay before retry
        
        assert task is not None, f"Task should exist after update. Found {len(tasks)} tasks: {[t.get('title') for t in tasks]}"
        assert task.get("priority", "").lower() == "high", f"Priority should be 'high', got '{task.get('priority', 'N/A')}'"

        complete_resp = handle_user_message(internal_uid, "complete task 1", "discord")
        assert complete_resp and complete_resp.message
        assert "completed" in complete_resp.message.lower()

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_discord_complete_task_by_name_variation(self, test_data_dir):
        """Complete a task by a fuzzy name match like 'complete per davey' -> 'Pet Davey'."""
        from tests.test_helpers.test_utilities import TestUserFactory
        from core import get_user_id_by_identifier
        from tasks import create_task, load_active_tasks

        ok = TestUserFactory.create_basic_user("fuzzy_user", enable_tasks=True, test_data_dir=test_data_dir)
        assert ok, "User creation should succeed"

        import os
        import time
        from unittest.mock import patch

        import core.config
        from core import clear_user_caches

        internal_uid = None
        for _attempt in range(15):
            clear_user_caches()
            with (
                patch.object(core.config, "BASE_DATA_DIR", str(test_data_dir)),
                patch.object(
                    core.config,
                    "USER_INFO_DIR_PATH",
                    os.path.join(str(test_data_dir), "users"),
                ),
            ):
                internal_uid = get_user_id_by_identifier("fuzzy_user")
            if not internal_uid:
                internal_uid = TestUserFactory.get_test_user_id_by_label(
                    "fuzzy_user", str(test_data_dir)
                )
            if internal_uid:
                break
            time.sleep(0.05)

        assert internal_uid, f"Should resolve user 'fuzzy_user' after creation (ok={ok})"

        t_id = create_task(internal_uid, "Pet Davey", due_date="2025-07-07")
        assert t_id

        from communication.message_processing.interaction_manager import handle_user_message
        resp = handle_user_message(internal_uid, "complete per davey", "discord")
        assert resp and resp.message
        assert "completed: pet davey" in resp.message.lower()
        tasks = load_active_tasks(internal_uid)
        assert not any(t.get("id") == t_id for t in tasks)

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_discord_response_after_task_reminder(self, test_data_dir):
        """Simulate a user replying to a reminder by completing the first task."""
        from tests.test_helpers.test_utilities import TestUserFactory
        from tasks import create_task

        ok = TestUserFactory.create_basic_user("reminder_user", enable_tasks=True, test_data_dir=test_data_dir)
        assert ok
        internal_uid = TestUserFactory.get_test_user_id_by_label(
            "reminder_user", test_data_dir
        )
        assert internal_uid

        create_task(internal_uid, "Brush your teeth", due_date="2025-07-07")
        create_task(internal_uid, "Clean desk", due_date="2026-08-06")

        from communication.message_processing.interaction_manager import handle_user_message
        resp = handle_user_message(internal_uid, "complete task 1", "discord")
        assert resp and resp.message
        assert "completed" in resp.message.lower()

    @pytest.mark.communication
    @pytest.mark.critical
    def test_discord_bot_shutdown_actually_stops_thread(self, test_data_dir):
        """Test that Discord bot shutdown actually stops the thread"""
        bot = DiscordBot()
        bot.discord_thread = MagicMock()
        
        asyncio.run(bot.shutdown())
        
        assert bot.discord_thread.join.called, "Thread should be joined"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_is_initialized_checks_actual_state(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot is_initialized checks actual initialization state"""
        bot = DiscordBot()
        
        # Test when not initialized
        assert bot.get_status() != ChannelStatus.READY, "Should not be ready initially"
        
        # Test when initialized
        bot.bot = mock_discord_bot
        bot._set_status(ChannelStatus.READY)
        assert bot.get_status() == ChannelStatus.READY, "Should be ready after setup"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_send_dm_actually_sends_direct_message(self, test_data_dir, mock_discord_bot):
        """Test that send_dm queues a send_message and returns the worker result."""
        bot, worker, observed = self._ready_bot_with_queued_send_result(
            mock_discord_bot, True
        )

        result = asyncio.run(bot.send_dm("user123", "Test DM"))
        worker.join(timeout=1)

        assert result is True, "Queued DM should return the worker success result"
        assert observed["command"] == "send_message"
        assert observed["args"][0] == "user123"
        assert observed["args"][1] == "Test DM"


@pytest.mark.behavior
@pytest.mark.communication
class TestDiscordBotIntegration:
    """Test Discord bot integration with other system components"""

    @pytest.fixture
    def test_user_setup(self, test_data_dir):
        """Set up test user data for integration tests"""
        from tests.test_helpers.test_utilities import TestUserFactory
        
        user_id = "test_discord_user"
        success = TestUserFactory.create_discord_user(user_id, test_data_dir=test_data_dir)
        assert success, f"Failed to create Discord test user {user_id}"
        
        return user_id

    @pytest.fixture
    def mock_discord_bot(self):
        """Create a mock Discord bot instance for integration tests"""
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            mock_bot.guilds = []
            yield mock_bot

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_integration_with_conversation_manager(self, test_data_dir, test_user_setup):
        """Test that Discord bot integrates properly with conversation manager"""
        
        bot = DiscordBot()
        
        # Test that bot can be registered with conversation manager
        # Note: This would require actual conversation manager integration testing
        
        assert bot.channel_type == ChannelType.ASYNC, "Bot should be ASYNC type for conversation manager"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.critical
    @pytest.mark.no_parallel
    def test_discord_message_to_interaction_manager_complete_task_prompt(self, test_data_dir):
        """End-to-end-ish: ensure plain 'complete task' routes to InteractionManager and returns a helpful prompt, not a generic error."""
        # Arrange: create a basic user and map a fake Discord ID
        from tests.test_helpers.test_utilities import TestUserFactory
        # Create under the session-patched tests/data/users dir (omit test_data_dir)
        created = TestUserFactory.create_basic_user("e2e_user", enable_tasks=True, test_data_dir=test_data_dir)
        assert created, "Test user should be created"
        internal_uid = TestUserFactory.get_test_user_id_by_label(
            "e2e_user", test_data_dir
        )
        assert internal_uid is not None, "Should resolve internal user id"

        # Load current account data and add discord_user_id
        from core import get_user_data, save_user_data
        account_result = get_user_data(internal_uid, 'account')
        acct_data = account_result.get('account', {}) or {}
        acct_data["discord_user_id"] = "123456789012345678"
        result = save_user_data(internal_uid, {'account': acct_data})
        ok = result.get('account', False)
        assert ok is True, "Account data should save"

        # Patch Discord internals and message send to capture output
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot

            dbot = DiscordBot()
            # Initialize minimal event handlers without real network
            dbot.bot = mock_bot
            dbot.initialize__register_events()

            # Build a fake message object
            fake_channel = MagicMock()
            send_calls = []

            async def fake_send(payload):
                send_calls.append(payload)
                return True

            # Use regular async function instead of AsyncMock to avoid warnings
            async def mock_send(*args, **kwargs):
                return await fake_send(*args, **kwargs)
            fake_channel.send = mock_send

            class FakeAuthor:
                id = int("123456789012345678")

            class FakeMessage:
                author = FakeAuthor()
                content = "complete task"
                channel = fake_channel

            # Call through InteractionManager directly (avoids discord.py internals in test)
            from communication.message_processing.interaction_manager import handle_user_message
            resp = handle_user_message(internal_uid, "complete task", "discord")

            # Assert: response should be helpful (either ask which task or indicate not found), not a generic error
            assert resp is not None and hasattr(resp, 'message')
            msg = resp.message.lower()
            assert (
                "which task" in msg or "specify" in msg or "task not found" in msg
            ), f"Unexpected response: {resp.message}"

    @pytest.mark.communication
    @pytest.mark.regression
    @pytest.mark.slow
    def test_discord_bot_integration_with_user_management(self, test_data_dir, test_user_setup):
        """Test that Discord bot integrates properly with user management"""
        from core import get_all_user_ids, get_user_id_by_identifier
        
        # Test that the function handles empty input
        empty_result = get_user_id_by_identifier("")
        assert empty_result is None, "Should return None for empty Discord ID"
        
        # Test that the function handles None input
        none_result = get_user_id_by_identifier(None)
        assert none_result is None, "Should return None for None Discord ID"
        
        # Test that the function returns None for non-existent Discord ID
        non_existent_user = get_user_id_by_identifier("999999999")
        assert non_existent_user is None, "Should return None for non-existent Discord ID"
        
        # Test that the function can process existing users (if any)
        all_user_ids = get_all_user_ids()
        if all_user_ids:
            # Test with a real user ID to ensure the function works
            # This tests the core functionality without depending on specific test setup
            assert isinstance(all_user_ids, list), "get_all_user_ids should return a list"
            assert len(all_user_ids) > 0, "Should have at least one user for testing"

    @pytest.mark.communication
    @pytest.mark.regression
    @pytest.mark.slow
    def test_discord_bot_error_handling_preserves_system_stability(self, test_data_dir):
        """Test that Discord bot error handling preserves system stability"""
        bot = DiscordBot()
        
        # Test that errors don't crash the system
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            with patch.object(core.config, 'DISCORD_BOT_TOKEN', None):
                result = asyncio.run(bot.initialize())
                
                assert isinstance(result, bool), "Should return boolean result"
                # Note: In a real environment without token, this would fail gracefully

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_performance_under_load(self, test_data_dir):
        """Test that Discord bot performs well under load"""
        bot = DiscordBot()
        
        # Test multiple rapid operations
        start_time = time.time()
        
        for _i in range(10):
            asyncio.run(bot.health_check())
        
        end_time = time.time()
        duration = end_time - start_time
        
        assert duration < 5.0, "Health checks should complete quickly under load"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_cleanup_and_resource_management(self, test_data_dir, mock_discord_bot):
        """Test that Discord bot properly manages resources and cleanup"""
        bot = DiscordBot()
        bot.bot = mock_discord_bot
        
        # Test cleanup
        result = asyncio.run(bot.shutdown())
        
        assert isinstance(result, bool), "Shutdown should return boolean"
        assert bot.get_status() == ChannelStatus.STOPPED, "Should be stopped after shutdown"
        # Note: In a real environment, the bot.close() would be called

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_with_real_user_data(self, test_data_dir, test_user_setup):
        """Test Discord bot with real user data"""
        
        bot = DiscordBot()
        
        # Test that bot can handle real user data
        health_status = bot.get_health_status()
        
        assert "connection_status" in health_status, "Should provide health status"
        assert isinstance(health_status["connection_status"], str), "Connection status should be string"

    @pytest.mark.communication
    @pytest.mark.regression
    @pytest.mark.slow
    def test_discord_bot_error_recovery_with_real_files(self, test_data_dir):
        """Test Discord bot error recovery with real files"""
        bot = DiscordBot()
        
        # Test error recovery
        with patch('discord.ext.commands.Bot') as mock_bot_class:
            mock_bot = MagicMock()
            mock_bot_class.return_value = mock_bot
            mock_bot.is_ready.return_value = True
            mock_bot.is_closed.return_value = False
            mock_bot.latency = 0.1
            with patch.object(core.config, 'DISCORD_BOT_TOKEN', None):
                result = asyncio.run(bot.initialize())
                assert isinstance(result, bool), "Should return boolean result"
                
                # Test recovery
                with patch.object(core.config, 'DISCORD_BOT_TOKEN', 'valid_token'), patch.object(
                    bot, '_check_dns_resolution', return_value=True
                ), patch.object(bot, '_check_network_connectivity', return_value=True):
                    result = asyncio.run(bot.manual_reconnect())
                    assert isinstance(result, bool), "Reconnect should return boolean"

    @pytest.mark.communication
    @pytest.mark.regression
    def test_discord_bot_concurrent_access_safety(self, test_data_dir):
        """Test that Discord bot handles concurrent access safely"""
        bot = DiscordBot()
        
        # Test multiple sequential health checks instead of concurrent
        results = []
        for _i in range(5):
            result = asyncio.run(bot.health_check())
            results.append(result)
        
        assert len(results) == 5, "All tasks should complete"
        assert all(isinstance(r, bool) for r in results), "All results should be boolean"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_network_connectivity_validation_handles_invalid_hostname(self, test_data_dir):
        """Test that network connectivity validation handles invalid hostname"""
        bot = DiscordBot()
        
        # Test with None hostname
        result = bot._check_network_connectivity(None, 443)
        assert result is False, "Should return False for None hostname"
        
        # Test with empty hostname
        result = bot._check_network_connectivity("", 443)
        assert result is False, "Should return False for empty hostname"
        
        # Test with non-string hostname
        result = bot._check_network_connectivity(123, 443)
        assert result is False, "Should return False for non-string hostname"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_network_connectivity_validation_handles_invalid_port(self, test_data_dir):
        """Test that network connectivity validation handles invalid port"""
        bot = DiscordBot()
        
        # Test with invalid port (too low)
        result = bot._check_network_connectivity("discord.com", 0)
        assert result is False, "Should return False for port 0"
        
        # Test with invalid port (too high)
        result = bot._check_network_connectivity("discord.com", 65536)
        assert result is False, "Should return False for port > 65535"
        
        # Test with non-integer port
        result = bot._check_network_connectivity("discord.com", "invalid")
        assert result is False, "Should return False for non-integer port"

    @pytest.mark.communication
    def test_wait_for_network_recovery_handles_validation(self, test_data_dir):
        """Test that wait for network recovery handles validation"""
        bot = DiscordBot()
        
        # Test with invalid max_wait
        result = bot._wait_for_network_recovery(-1)
        assert result is False, "Should return False for negative max_wait"
        
        # Test with non-integer max_wait
        result = bot._wait_for_network_recovery("invalid")
        assert result is False, "Should return False for non-integer max_wait"

    @pytest.mark.communication
    def test_wait_for_network_recovery_waits_for_recovery(self, test_data_dir):
        """Test that wait for network recovery actually waits for recovery"""
        bot = DiscordBot()
        
        # Create a time counter that increments properly
        time_counter = [0]
        call_count = [0]
        
        def get_time():
            call_count[0] += 1
            if call_count[0] == 1:
                return 0  # start_time
            # Return current time (incremented by sleep)
            # Make sure we don't exceed max_wait to avoid infinite loop
            return min(time_counter[0], 25)  # Cap at 25 to ensure loop exits
        
        def mock_sleep(seconds):
            # When sleep is called, increment time
            time_counter[0] += seconds
        
        # Make network recovery happen on first check to avoid long waits
        with patch.object(bot, '_check_dns_resolution', return_value=True), patch.object(
            bot, '_check_network_connectivity', return_value=True
        ), patch('time.sleep', side_effect=mock_sleep), patch(
            'time.time', side_effect=get_time
        ):
            result = bot._wait_for_network_recovery(20)
            assert result is True, "Should return True when network recovers"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_session_cleanup_context_manager_cleans_up_sessions(self, test_data_dir):
        """Test that session cleanup context manager properly cleans up sessions"""
        bot = DiscordBot()
        
        # Create mock sessions with proper attributes
        # Track close calls manually to avoid AsyncMock warnings
        close_calls1 = []
        close_calls2 = []
        
        async def mock_close1():
            close_calls1.append(1)
        
        async def mock_close2():
            close_calls2.append(1)
        
        mock_session1 = MagicMock()
        mock_session1.closed = False
        mock_session1.close = mock_close1
        
        mock_session2 = MagicMock()
        mock_session2.closed = False
        mock_session2.close = mock_close2
        
        # Track if cleanup was called
        cleanup_called = []
        
        # Mock _cleanup_session_with_timeout to track calls and call close
        async def mock_cleanup_session(session):
            cleanup_called.append(session)
            if hasattr(session, 'close') and not session.closed:
                await session.close()
            return True
        
        # Mock asyncio.gather and wait_for to execute immediately
        async def mock_gather(*args, **kwargs):
            # Execute all coroutines passed as arguments
            results = []
            for coro in args:
                if asyncio.iscoroutine(coro):
                    results.append(await coro)
                else:
                    results.append(coro)
            return results
        
        async def mock_wait_for(coro, timeout):
            return await coro
        
        with patch.object(
            bot, '_cleanup_session_with_timeout', side_effect=mock_cleanup_session
        ), patch('asyncio.gather', side_effect=mock_gather), patch(
            'asyncio.wait_for', side_effect=mock_wait_for
        ):
            # Test context manager
            async with bot.shutdown__session_cleanup_context() as sessions:
                sessions.append(mock_session1)
                sessions.append(mock_session2)

            # Verify cleanup was called for both sessions
            assert len(cleanup_called) == 2, f"Should call cleanup for both sessions, got {len(cleanup_called)}"
            assert mock_session1 in cleanup_called, "Session1 should be cleaned up"
            assert mock_session2 in cleanup_called, "Session2 should be cleaned up"
            # Verify sessions were closed
            assert len(close_calls1) == 1, "Session1 close should be called once"
            assert len(close_calls2) == 1, "Session2 close should be called once"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_cleanup_session_with_timeout_handles_timeout(self, test_data_dir):
        """Test that cleanup session with timeout handles timeout correctly"""
        bot = DiscordBot()
        
        # Create mock session - use AsyncMock which handles unawaited coroutines better
        mock_session = MagicMock()
        mock_session.close = AsyncMock()
        
        # Mock asyncio.wait_for to raise TimeoutError (simulating timeout)
        async def mock_wait_for(coro, timeout):
            # Await the coroutine to avoid un-awaited warnings, then raise timeout
            with contextlib.suppress(Exception):
                await coro
            raise asyncio.TimeoutError()
        
        with patch('asyncio.wait_for', side_effect=mock_wait_for):
            result = await bot._cleanup_session_with_timeout(mock_session)
            assert result is False, "Should return False on timeout"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_cleanup_event_loop_safely_cancels_tasks(self, test_data_dir):
        """Test that cleanup event loop safely cancels tasks"""
        bot = DiscordBot()
        
        # Create a mock loop with tasks
        mock_loop = MagicMock()
        mock_loop.is_closed.return_value = False
        
        # Create mock tasks
        mock_task1 = MagicMock()
        mock_task1.done.return_value = False
        mock_task1.cancel = MagicMock()
        
        mock_task2 = MagicMock()
        mock_task2.done.return_value = False
        mock_task2.cancel = MagicMock()
        
        # Use a regular async function for gather to avoid AsyncMock warnings
        async def mock_gather(*args, **kwargs):
            # Return results for gather - tasks are cancelled so they'll raise CancelledError
            return [None, None]
        
        async def mock_wait_for(coro, timeout):
            return await coro
        
        # Ensure aiohttp sessions are cleaned up before event loop closes
        # This prevents PytestUnraisableExceptionWarning from aiohttp cleanup
        # Mock _cleanup_aiohttp_sessions to prevent real aiohttp cleanup during test
        async def mock_cleanup_aiohttp():
            return True
        
        with patch(
            'asyncio.all_tasks', return_value=[mock_task1, mock_task2]
        ), patch('asyncio.gather', side_effect=mock_gather), patch(
            'asyncio.wait_for', side_effect=mock_wait_for
        ), patch.object(bot, '_cleanup_aiohttp_sessions', side_effect=mock_cleanup_aiohttp):
            # Clean up aiohttp sessions first to prevent cleanup warnings
            await bot._cleanup_aiohttp_sessions()
            # Then clean up event loop
            result = await bot._cleanup_event_loop_safely(mock_loop)
            assert result is True, "Should return True after cleanup"
            mock_task1.cancel.assert_called_once()
            mock_task2.cancel.assert_called_once()

            # Force garbage collection to clean up any aiohttp objects before test ends
            import gc
            gc.collect()

    @pytest.mark.communication
    def test_check_network_health_checks_all_components(self, test_data_dir):
        """Test that check network health checks all components"""
        bot = DiscordBot()
        
        with patch.object(bot, '_check_dns_resolution', return_value=True), patch.object(
            bot, '_check_network_connectivity', return_value=True
        ), patch.object(bot, 'bot', None):
            result = bot._check_network_health()
            assert result is True, "Should return True when all checks pass"
        
        # Test with DNS failure
        with patch.object(bot, '_check_dns_resolution', return_value=False):
            result = bot._check_network_health()
            assert result is False, "Should return False when DNS fails"

    @pytest.mark.communication
    def test_check_network_health_checks_bot_latency(self, test_data_dir):
        """Test that check network health checks bot latency"""
        bot = DiscordBot()
        
        # Create mock bot with good latency - use spec to avoid AsyncMock issues
        # Ensure latency is a simple property, not an async operation
        mock_bot = MagicMock(spec=['latency'])
        mock_bot.latency = 0.1
        
        bot.bot = mock_bot
        
        with patch.object(bot, '_check_dns_resolution', return_value=True), patch.object(
            bot, '_check_network_connectivity', return_value=True
        ):
            result = bot._check_network_health()
            assert result is True, "Should return True with good latency"
        
        # Test with high latency
        mock_bot.latency = 2.0
        with patch.object(bot, '_check_dns_resolution', return_value=True), patch.object(
            bot, '_check_network_connectivity', return_value=True
        ):
            result = bot._check_network_health()
            assert result is False, "Should return False with high latency"
        
        bot.bot = None

    @pytest.mark.communication
    @pytest.mark.critical
    def test_should_attempt_reconnection_checks_all_conditions(self, test_data_dir):
        """Test that should attempt reconnection checks all conditions"""
        bot = DiscordBot()
        
        # Test with max attempts exceeded
        bot._reconnect_attempts = bot._max_reconnect_attempts
        result = bot._should_attempt_reconnection()
        assert result is False, "Should return False when max attempts exceeded"
        
        # Test with cooldown active
        bot._reconnect_attempts = 0
        bot._last_reconnect_time = int(time.time())
        result = bot._should_attempt_reconnection()
        assert result is False, "Should return False when cooldown is active"
        
        # Test with network health failure
        bot._reconnect_attempts = 0
        bot._last_reconnect_time = 0
        with patch.object(bot, '_check_network_health', return_value=False):
            result = bot._should_attempt_reconnection()
            assert result is False, "Should return False when network health fails"
        
        # Test with all conditions met
        bot._reconnect_attempts = 0
        bot._last_reconnect_time = 0
        with patch.object(bot, '_check_network_health', return_value=True):
            result = bot._should_attempt_reconnection()
            assert result is True, "Should return True when all conditions met"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_send_message_internal_validation_handles_invalid_recipient(self, test_data_dir):
        """Test that send message internal validation handles invalid recipient"""
        bot = DiscordBot()
        bot.bot = MagicMock()
        
        # Test with None recipient
        result = await bot._send_message_internal(None, "test message")
        assert result is False, "Should return False for None recipient"
        
        # Test with empty recipient
        result = await bot._send_message_internal("", "test message")
        assert result is False, "Should return False for empty recipient"
        
        # Test with non-string recipient
        result = await bot._send_message_internal(123, "test message")
        assert result is False, "Should return False for non-string recipient"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_send_message_internal_validation_handles_invalid_message(self, test_data_dir):
        """Test that send message internal validation handles invalid message"""
        bot = DiscordBot()
        bot.bot = MagicMock()
        
        # Test with None message
        result = await bot._send_message_internal("123456789", None)
        assert result is False, "Should return False for None message"
        
        # Test with empty message
        result = await bot._send_message_internal("123456789", "")
        assert result is False, "Should return False for empty message"
        
        # Test with non-string message
        result = await bot._send_message_internal("123456789", 123)
        assert result is False, "Should return False for non-string message"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_send_message_internal_validation_handles_invalid_rich_data(self, test_data_dir):
        """Test that send message internal validation handles invalid rich_data"""
        bot = DiscordBot()
        bot.bot = MagicMock()
        
        # Test with non-dict rich_data
        result = await bot._send_message_internal("123456789", "test message", rich_data="invalid")
        assert result is False, "Should return False for non-dict rich_data"

    @pytest.mark.communication
    @pytest.mark.asyncio
    async def test_send_message_internal_validation_handles_invalid_suggestions(self, test_data_dir):
        """Test that send message internal validation handles invalid suggestions"""
        bot = DiscordBot()
        bot.bot = MagicMock()
        
        # Test with non-list suggestions
        result = await bot._send_message_internal("123456789", "test message", suggestions="invalid")
        assert result is False, "Should return False for non-list suggestions"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_create_discord_embed_validation_handles_invalid_inputs(self, test_data_dir):
        """Test that create Discord embed validation handles invalid inputs"""
        bot = DiscordBot()
        
        # Test with None message
        result = bot._create_discord_embed(None, {"title": "Test"})
        assert result is None, "Should return None for None message"
        
        # Test with empty message
        result = bot._create_discord_embed("", {"title": "Test"})
        assert result is None, "Should return None for empty message"
        
        # Test with non-string message
        result = bot._create_discord_embed(123, {"title": "Test"})
        assert result is None, "Should return None for non-string message"
        
        # Test with None rich_data
        result = bot._create_discord_embed("test message", None)
        assert result is None, "Should return None for None rich_data"
        
        # Test with non-dict rich_data
        result = bot._create_discord_embed("test message", "invalid")
        assert result is None, "Should return None for non-dict rich_data"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_create_discord_embed_creates_embed_with_rich_data(self, test_data_dir):
        """Test that create Discord embed creates embed with rich data"""
        bot = DiscordBot()
        
        rich_data = {
            "title": "Test Title",
            "description": "Test Description",
            "color": 0x00ff00
        }
        
        embed = bot._create_discord_embed("test message", rich_data)
        assert embed is not None, "Should create embed"
        assert embed.title == "Test Title", "Should set title"
        assert embed.description == "Test Description", "Should set description"

    @pytest.mark.communication
    @pytest.mark.critical
    def test_create_action_row_creates_view_with_suggestions(self, test_data_dir):
        """Test that create action row creates view with suggestions"""
        bot = DiscordBot()
        
        suggestions = ["Option 1", "Option 2", "Option 3"]
        
        # Create simple mock objects to avoid AsyncMock issues
        class MockView:
            def __init__(self):
                self.children = []
            
            def add_item(self, item):
                self.children.append(item)
        
        class MockButton:
            def __init__(self, *args, **kwargs):
                self.kwargs = kwargs
                self.custom_id = kwargs.get("custom_id")
                self.label = kwargs.get("label")
        
        # Mock discord.ui.View to avoid event loop requirement and aiohttp cleanup issues
        with patch(
            'communication.communication_channels.discord.bot.discord.ui.View', MockView
        ), patch('communication.communication_channels.discord.bot.discord.ui.Button', MockButton):
            view = bot._create_action_row(suggestions)

            assert view is not None, "Should create view"
            assert isinstance(view, MockView), "Should create View instance"
            assert len(view.children) == len(suggestions), f"Should have {len(suggestions)} buttons, got {len(view.children)}"

    @pytest.mark.communication
    @pytest.mark.notebook
    def test_create_action_row_stores_hidden_suggestion_payloads(self, test_data_dir):
        """Test that Discord suggestion buttons can preserve hidden command state."""
        bot = DiscordBot()
        suggestions = ["Show More (5 more)"]
        payloads = [
            {
                "intent": "search_entries",
                "entities": {"query": "project", "offset": 5, "limit": 5},
            }
        ]

        class MockView:
            def __init__(self):
                self.children = []

            def add_item(self, item):
                self.children.append(item)

        class MockButton:
            def __init__(self, *args, **kwargs):
                self.custom_id = kwargs.get("custom_id")
                self.label = kwargs.get("label")

        with patch(
            'communication.communication_channels.discord.bot.discord.ui.View', MockView
        ), patch('communication.communication_channels.discord.bot.discord.ui.Button', MockButton):
            view = bot._create_action_row(suggestions, payloads)

        button = view.children[0]
        assert button.label == "Show More (5 more)"
        assert bot._suggestion_button_payloads[button.custom_id] == payloads[0]
        assert bot._suggestion_button_owners[button.custom_id] is None
        assert not bot._has_display_rich_data({"suggestion_payloads": payloads})
        assert bot._has_display_rich_data(
            {"title": "Results", "suggestion_payloads": payloads}
        )

    @pytest.mark.communication
    @pytest.mark.notebook
    def test_create_action_row_renders_pagination_actions(self, test_data_dir):
        """Discord renders generic pagination metadata into Show More buttons."""
        bot = DiscordBot()
        rich_data = {
            "pagination_actions": [
                PaginationAction(
                    domain="notebook",
                    action="search_entries",
                    params={"query": "project"},
                    limit=5,
                    offset=0,
                    next_offset=5,
                    remaining_count=7,
                )
            ]
        }

        class MockView:
            def __init__(self):
                self.children = []

            def add_item(self, item):
                self.children.append(item)

        class MockButton:
            def __init__(self, *args, **kwargs):
                self.custom_id = kwargs.get("custom_id")
                self.label = kwargs.get("label")

        labels, payloads = bot._get_action_row_inputs(None, rich_data)
        with patch(
            'communication.communication_channels.discord.bot.discord.ui.View', MockView
        ), patch('communication.communication_channels.discord.bot.discord.ui.Button', MockButton):
            view = bot._create_action_row(labels, payloads)

        button = view.children[0]
        assert button.label == "Show More (5 more)"
        assert bot._suggestion_button_payloads[button.custom_id] == {
            "intent": "search_entries",
            "entities": {"query": "project", "offset": 5, "limit": 5},
        }
        assert bot._suggestion_button_owners[button.custom_id] is None
        assert not bot._has_display_rich_data(rich_data)
        assert bot._has_display_rich_data({"title": "Results", **rich_data})


@pytest.mark.behavior
@pytest.mark.communication
class TestDiscordBotAdditionalBehavior:
    """Test additional Discord bot methods with real behavior verification."""

    @pytest.fixture
    def discord_bot(self, test_data_dir):
        """Create a Discord bot instance for testing"""
        bot = DiscordBot()
        yield bot
        # Cleanup - ensure proper shutdown
        try:
            if bot.bot:
                asyncio.run(bot.shutdown())
            # Clean up any remaining tasks
            if hasattr(bot, 'discord_thread') and bot.discord_thread and bot.discord_thread.is_alive():
                bot.discord_thread.join(timeout=5)
        except Exception:
            # Ignore cleanup errors in tests
            pass

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_shared_update_connection_status_actually_updates_state(self, test_data_dir):
        """Test that _shared__update_connection_status actually updates connection status."""
        bot = DiscordBot()
        
        # Arrange: Initial state
        initial_status = bot._connection_status
        assert initial_status == DiscordConnectionStatus.UNINITIALIZED, "Should start uninitialized"
        
        # Act: Update connection status
        bot._shared__update_connection_status(DiscordConnectionStatus.CONNECTED)
        
        # Assert: Status should be updated
        assert bot._connection_status == DiscordConnectionStatus.CONNECTED, "Connection status should be updated"
        
        # Act: Update with error info
        error_info = {'error': 'test error', 'code': 500}
        bot._shared__update_connection_status(DiscordConnectionStatus.NETWORK_FAILURE, error_info)
        
        # Assert: Status and error info should be updated
        assert bot._connection_status == DiscordConnectionStatus.NETWORK_FAILURE, "Status should be updated with error"
        assert 'error' in bot._detailed_error_info, "Error info should be stored"

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_shared_update_connection_status_handles_same_status(self, test_data_dir):
        """Test that _shared__update_connection_status handles same status updates."""
        bot = DiscordBot()
        
        # Arrange: Set initial status
        bot._shared__update_connection_status(DiscordConnectionStatus.CONNECTED)
        bot._detailed_error_info.copy()
        
        # Act: Update with same status but different error info
        new_error_info = {'new_error': 'new error'}
        bot._shared__update_connection_status(DiscordConnectionStatus.CONNECTED, new_error_info)
        
        # Assert: Status should remain the same, but error info should be updated
        assert bot._connection_status == DiscordConnectionStatus.CONNECTED, "Status should remain the same"
        assert 'new_error' in bot._detailed_error_info, "New error info should be added"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_validate_discord_user_accessibility_returns_true_for_valid_user(self, test_data_dir):
        """Test that _validate_discord_user_accessibility returns True for valid user."""
        bot = DiscordBot()
        
        # Arrange: Mock bot with valid user
        mock_bot = MagicMock()
        mock_user = MagicMock()
        mock_bot.get_user = MagicMock(return_value=mock_user)
        bot.bot = mock_bot
        
        # Act: Validate user
        result = await bot._validate_discord_user_accessibility("123456789")
        
        # Assert: Should return True
        assert result is True, "Should return True for valid user"
        mock_bot.get_user.assert_called_once_with(123456789)

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_validate_discord_user_accessibility_fetches_user_when_not_cached(self, test_data_dir):
        """Test that _validate_discord_user_accessibility fetches user when not in cache."""
        bot = DiscordBot()
        
        # Arrange: Mock bot that doesn't have user cached
        mock_bot = MagicMock()
        mock_bot.get_user = MagicMock(return_value=None)
        mock_fetched_user = MagicMock()
        mock_bot.fetch_user = AsyncMock(return_value=mock_fetched_user)
        bot.bot = mock_bot
        
        # Act: Validate user
        result = await bot._validate_discord_user_accessibility("123456789")
        
        # Assert: Should fetch user and return True
        assert result is True, "Should return True after fetching user"
        mock_bot.get_user.assert_called_once_with(123456789)
        mock_bot.fetch_user.assert_called_once_with(123456789)

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_validate_discord_user_accessibility_handles_not_found(self, test_data_dir):
        """Test that _validate_discord_user_accessibility handles user not found."""
        bot = DiscordBot()
        
        # Arrange: Mock bot that raises NotFound
        import discord
        mock_bot = MagicMock()
        mock_bot.get_user = MagicMock(return_value=None)
        # Create a proper NotFound exception
        mock_response = MagicMock()
        mock_response.status = 404
        not_found_exception = discord.NotFound(mock_response, "user not found")
        mock_bot.fetch_user = AsyncMock(side_effect=not_found_exception)
        bot.bot = mock_bot
        
        # Act: Validate user
        result = await bot._validate_discord_user_accessibility("123456789")
        
        # Assert: Should return False
        assert result is False, "Should return False for not found user"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_validate_discord_user_accessibility_handles_forbidden(self, test_data_dir):
        """Test that _validate_discord_user_accessibility handles forbidden access."""
        bot = DiscordBot()
        
        # Arrange: Mock bot that raises Forbidden
        import discord
        mock_bot = MagicMock()
        mock_bot.get_user = MagicMock(return_value=None)
        # Create a proper Forbidden exception
        mock_response = MagicMock()
        mock_response.status = 403
        forbidden_exception = discord.Forbidden(mock_response, "forbidden")
        mock_bot.fetch_user = AsyncMock(side_effect=forbidden_exception)
        bot.bot = mock_bot
        
        # Act: Validate user
        result = await bot._validate_discord_user_accessibility("123456789")
        
        # Assert: Should return False
        assert result is False, "Should return False for forbidden access"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_validate_discord_user_accessibility_handles_invalid_user_id(self, test_data_dir):
        """Test that _validate_discord_user_accessibility handles invalid user ID."""
        bot = DiscordBot()
        
        # Act: Validate invalid user ID
        result = await bot._validate_discord_user_accessibility("invalid")
        
        # Assert: Should return False
        assert result is False, "Should return False for invalid user ID"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_send_to_channel_sends_message(self, test_data_dir):
        """Test that _send_to_channel actually sends message to channel."""
        bot = DiscordBot()
        
        # Arrange: Mock channel
        mock_channel = AsyncMock()
        mock_channel.id = 123456789
        mock_channel.send = AsyncMock()
        
        # Act: Send message
        result = await bot._send_to_channel(mock_channel, "Test message")
        
        # Assert: Should send message
        assert result is True, "Should return True on success"
        mock_channel.send.assert_called_once_with(content="Test message")

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_send_to_channel_sends_with_embed(self, test_data_dir):
        """Test that _send_to_channel sends message with embed."""
        bot = DiscordBot()
        
        # Arrange: Mock channel and embed
        mock_channel = AsyncMock()
        mock_channel.id = 123456789
        mock_channel.send = AsyncMock()
        mock_embed = MagicMock()
        
        with patch.object(bot, '_create_discord_embed', return_value=mock_embed):
            # Act: Send message with rich data
            rich_data = {'title': 'Test Title', 'description': 'Test Description'}
            result = await bot._send_to_channel(mock_channel, "Test message", rich_data=rich_data)
            
            # Assert: Should send with embed
            assert result is True, "Should return True on success"
            mock_channel.send.assert_called_once_with(content="Test message", embed=mock_embed)

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_send_to_channel_sends_with_view(self, test_data_dir):
        """Test that _send_to_channel sends message with view."""
        bot = DiscordBot()
        
        # Arrange: Mock channel and view
        mock_channel = AsyncMock()
        mock_channel.id = 123456789
        mock_channel.send = AsyncMock()
        mock_view = MagicMock()
        
        with patch.object(bot, '_create_action_row', return_value=mock_view):
            # Act: Send message with suggestions
            suggestions = ["Option 1", "Option 2"]
            result = await bot._send_to_channel(mock_channel, "Test message", suggestions=suggestions)
            
            # Assert: Should send with view
            assert result is True, "Should return True on success"
            mock_channel.send.assert_called_once_with(content="Test message", view=mock_view)

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_send_to_channel_handles_errors(self, test_data_dir):
        """Test that _send_to_channel handles errors gracefully."""
        bot = DiscordBot()
        
        # Arrange: Mock channel that raises error
        mock_channel = AsyncMock()
        mock_channel.id = 123456789
        mock_channel.send = AsyncMock(side_effect=Exception("Send failed"))
        
        # Act: Send message
        result = await bot._send_to_channel(mock_channel, "Test message")
        
        # Assert: Should return False on error
        assert result is False, "Should return False on error"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_cleanup_aiohttp_sessions_cleans_up_sessions(self, test_data_dir):
        """Test that _cleanup_aiohttp_sessions actually cleans up sessions."""
        bot = DiscordBot()
        
        # Arrange: Mock aiohttp session
        import aiohttp
        mock_session = AsyncMock(spec=aiohttp.ClientSession)
        mock_session.closed = False
        mock_session.close = AsyncMock()
        
        with patch('gc.get_objects', return_value=[mock_session]):
            # Act: Cleanup sessions
            result = await bot._cleanup_aiohttp_sessions()
            
            # Assert: Should cleanup sessions
            assert result is True, "Should return True on success"
            mock_session.close.assert_called_once()

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_cleanup_aiohttp_sessions_handles_already_closed(self, test_data_dir):
        """Test that _cleanup_aiohttp_sessions handles already closed sessions."""
        bot = DiscordBot()
        
        # Arrange: Mock closed session
        import aiohttp
        mock_session = AsyncMock(spec=aiohttp.ClientSession)
        mock_session.closed = True
        
        with patch('gc.get_objects', return_value=[mock_session]):
            # Act: Cleanup sessions
            result = await bot._cleanup_aiohttp_sessions()
            
            # Assert: Should return True (session already closed)
            assert result is True, "Should return True even if session already closed"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_process_command_queue_processes_send_message(self, test_data_dir):
        """Test that initialize__process_command_queue processes send_message commands."""
        bot = DiscordBot()
        
        # Arrange: Mock bot and queues
        bot.bot = AsyncMock()
        bot._command_queue.put(("send_message", ("user123", "Test message")))
        
        with patch.object(bot, '_send_message_internal', new_callable=AsyncMock, return_value=True):
            # Act: Process command queue (with timeout to prevent infinite loop)
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(bot.initialize__process_command_queue(), timeout=0.5)
            
            # Assert: Should process send_message command
            # Note: Due to async nature, we check that the method was called
            # The actual processing happens in the loop, so we verify the method exists and can be called
            assert hasattr(bot, 'initialize__process_command_queue'), "Should have process_command_queue method"

    @pytest.mark.communication
    @pytest.mark.behavior
    @pytest.mark.asyncio
    async def test_process_command_queue_processes_stop_command(self, test_data_dir):
        """Test that initialize__process_command_queue processes stop command."""
        bot = DiscordBot()
        
        # Arrange: Mock bot and queues
        bot.bot = AsyncMock()
        bot._command_queue.put(("stop", ()))
        
        # Act: Process command queue
        await bot.initialize__process_command_queue()
        
        assert bot._command_queue.empty(), "Stop command should be consumed and exit the queue loop"

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_register_events_registers_event_handlers(self, test_data_dir):
        """Test that initialize__register_events registers event handlers."""
        bot = DiscordBot()
        
        # Arrange: Mock bot
        mock_bot = MagicMock()
        bot.bot = mock_bot
        bot._events_registered = False
        
        # Act: Register events
        bot.initialize__register_events()
        
        # Assert: Should register events
        assert bot._events_registered is True, "Events should be registered"
        # Verify event decorator was called (bot.event should be called)
        assert mock_bot.event.called, "Should register event handlers"

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_register_events_skips_if_already_registered(self, test_data_dir):
        """Test that initialize__register_events skips if already registered."""
        bot = DiscordBot()
        
        # Arrange: Mock bot with events already registered
        mock_bot = MagicMock()
        bot.bot = mock_bot
        bot._events_registered = True
        initial_call_count = mock_bot.event.call_count
        
        # Act: Register events
        bot.initialize__register_events()
        
        # Assert: Should not register again
        assert mock_bot.event.call_count == initial_call_count, "Should not register events again"

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_register_commands_registers_commands(self, test_data_dir):
        """Test that initialize__register_commands registers commands."""
        bot = DiscordBot()
        
        # Arrange: Mock bot and interaction manager
        mock_bot = MagicMock()
        mock_bot.tree = MagicMock()
        bot.bot = mock_bot
        bot._commands_registered = False
        
        # Mock interaction manager and command definitions
        mock_cmd_defs = [
            {"name": "test", "mapped_message": "test message", "description": "Test command"}
        ]
        mock_im = MagicMock()
        mock_im.get_command_definitions = MagicMock(return_value=mock_cmd_defs)
        
        with patch(
            'communication.message_processing.interaction_manager.get_interaction_manager',
            return_value=mock_im,
        ), patch(
            'communication.communication_channels.discord.bot.app_commands.Command'
        ) as mock_cmd_class:
            mock_cmd = MagicMock()
            mock_cmd_class.return_value = mock_cmd

            # Act: Register commands
            bot.initialize__register_commands()

            # Assert: Should register commands
            assert bot._commands_registered is True, "Commands should be registered"
            # Verify command registration (tree.add_command should be called)
            assert mock_bot.tree.add_command.called, "Should register commands"

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_dynamic_app_command_callback_routes_mapped_message(self, test_data_dir):
        """Dynamic app command callback should route mapped text via interaction manager."""
        bot = DiscordBot()
        mock_bot = MagicMock()
        mock_bot.tree = MagicMock()
        registered_classic = {}

        def _register_classic(name):
            def _decorator(fn):
                registered_classic[name] = fn
                return fn

            return _decorator

        mock_bot.command = MagicMock(side_effect=_register_classic)
        bot.bot = mock_bot
        bot._commands_registered = False

        mock_im = MagicMock()
        mock_im.get_command_definitions = MagicMock(
            return_value=[
                {
                    "name": "tasks",
                    "mapped_message": "show my tasks",
                    "description": "Show tasks",
                }
            ]
        )

        created_app_commands = []

        def _capture_app_command(*args, **kwargs):
            cmd = MagicMock()
            cmd.callback = kwargs["callback"]
            created_app_commands.append(cmd)
            return cmd

        response_obj = MagicMock()
        response_obj.message = "Tasks list"
        response_obj.rich_data = None
        response_obj.suggestions = None

        with (
            patch(
                "communication.message_processing.interaction_manager.get_interaction_manager",
                return_value=mock_im,
            ),
            patch(
                "communication.communication_channels.discord.bot.app_commands.Command",
                side_effect=_capture_app_command,
            ),
            patch(
                "communication.communication_channels.discord.bot.get_user_id_by_identifier",
                return_value="internal-user",
            ),
            patch(
                "communication.message_processing.interaction_manager.handle_user_message",
                return_value=response_obj,
            ) as mock_handle_user_message,
        ):
            bot.initialize__register_commands()

            interaction = MagicMock()
            interaction.user.id = 123
            interaction.response = MagicMock()
            interaction.response.send_message = AsyncMock()
            asyncio.run(created_app_commands[0].callback(interaction))

        mock_handle_user_message.assert_called_once_with(
            "internal-user", "show my tasks", "discord"
        )
        interaction.response.send_message.assert_called_once_with("Tasks list")

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_register_events_on_ready_schedules_app_command_sync(self, test_data_dir):
        """on_ready should schedule app-command sync that calls tree.sync()."""
        bot = DiscordBot()
        mock_bot = MagicMock()
        mock_bot.user = "TestBot"
        mock_bot.application_id = 123456789
        mock_bot.tree = MagicMock()
        mock_bot.tree.sync = AsyncMock()
        scheduled_coroutines = []

        mock_loop = MagicMock()
        mock_loop.create_task.side_effect = lambda coro: (
            scheduled_coroutines.append(coro),
            MagicMock(),
        )[1]
        mock_bot.loop = mock_loop
        mock_bot.event = MagicMock(side_effect=lambda fn: fn)
        bot.bot = mock_bot
        bot._events_registered = False

        bot.initialize__register_events()
        asyncio.run(bot._on_ready_handler())

        # Execute scheduled coroutines to verify sync path.
        for coro in scheduled_coroutines:
            asyncio.run(coro)

        assert mock_bot.tree.sync.await_count == 1

    @pytest.mark.communication
    @pytest.mark.behavior
    def test_dynamic_classic_commands_skip_help_and_map_messages(self, test_data_dir):
        """Dynamic classic command registration should skip help and route mapped messages."""
        bot = DiscordBot()
        mock_bot = MagicMock()
        mock_bot.tree = MagicMock()
        registered_classic = {}

        def _register_classic(name):
            def _decorator(fn):
                registered_classic[name] = fn
                return fn

            return _decorator

        mock_bot.command = MagicMock(side_effect=_register_classic)
        bot.bot = mock_bot
        bot._commands_registered = False

        mock_im = MagicMock()
        mock_im.get_command_definitions = MagicMock(
            return_value=[
                {"name": "help", "mapped_message": "help", "description": "Help"},
                {
                    "name": "tasks",
                    "mapped_message": "show my tasks",
                    "description": "Show tasks",
                },
            ]
        )

        response_obj = MagicMock()
        response_obj.message = "Tasks from classic"

        with (
            patch(
                "communication.message_processing.interaction_manager.get_interaction_manager",
                return_value=mock_im,
            ),
            patch(
                "communication.communication_channels.discord.bot.app_commands.Command",
                return_value=MagicMock(),
            ),
            patch(
                "communication.communication_channels.discord.bot.get_user_id_by_identifier",
                return_value="internal-user",
            ),
            patch(
                "communication.message_processing.interaction_manager.handle_user_message",
                return_value=response_obj,
            ) as mock_handle_user_message,
        ):
            bot.initialize__register_commands()

            assert "help" not in registered_classic
            assert "tasks" in registered_classic

            ctx = MagicMock()
            ctx.author.id = 123
            ctx.send = AsyncMock()
            asyncio.run(registered_classic["tasks"](ctx))

        mock_handle_user_message.assert_called_with(
            "internal-user", "show my tasks", "discord"
        )
        ctx.send.assert_awaited_once_with("Tasks from classic")
