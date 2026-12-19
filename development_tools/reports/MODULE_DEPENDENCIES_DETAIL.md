# Module Dependencies - MHM Project

> **File**: `development_tools/reports/MODULE_DEPENDENCIES_DETAIL.md`
> **Generated**: This file is auto-generated. Do not edit manually.
> **Last Generated**: 2026-12-19 12:54:07
> **Source**: `python development_tools/generate_module_dependencies.py` - Module Dependencies Generator
> **Audience**: Human developer and AI collaborators  
> **Purpose**: Complete dependency map for all modules in the MHM codebase  
> **Status**: **ACTIVE** - Hybrid auto-generated and manually enhanced  

> **See [README.md](../README.md) for complete navigation and project overview**
> **See [ARCHITECTURE.md](../ARCHITECTURE.md) for system architecture and design**
> **See [TODO.md](../TODO.md) for current documentation priorities**

## Overview

### Module Dependencies Coverage: 100.0% - COMPLETED
- **Files Scanned**: 337
- **Total Imports Found**: 3097
- **Dependencies Documented**: 337 (100% coverage)
- **Standard Library Imports**: 874 (28.2%)
- **Third-Party Imports**: 244 (7.9%)
- **Local Imports**: 1979 (63.9%)
- **Last Updated**: 2026-12-19

**Status**: COMPLETED - All module dependencies have been documented with detailed dependency and usage information.

**Note**: This dependency map uses a hybrid approach. Automated analysis discovers dependencies while manual enhancements record intent and reverse dependencies.

## Import Statistics

- **Standard Library**: 874 imports (28.2%)
- **Third-Party**: 244 imports (7.9%)
- **Local**: 1979 imports (63.9%)

## Module Dependencies by Directory

### `ai/` - AI services and support modules

#### `ai/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_planner (ActionPlanner, get_action_planner, parse_action_plan_from_text)` (NEW)
    - `ai.chat.chatbot (AIChatBotSingleton, get_ai_chatbot)` (NEW)
    - `ai.chat.interaction_types (AIInteractionType, interaction_type_for_mode)` (NEW)
    - `ai.chat.response_generator (ResponseGenerator, get_response_generator)` (NEW)
    - `ai.client.cache_manager (CacheEntry, ContextCache, ResponseCache, get_context_cache, get_response_cache)` (NEW)
    - `ai.context.analytics (CheckinAnalysis, ContextAnalysis, analyze_checkin_entries)` (NEW)
    - `ai.context.assembly (assemble_action_result_messages, assemble_comprehensive_messages, build_context_parts)` (NEW)
    - `ai.context.history (ConversationHistory, ConversationMessage, ConversationSession, get_conversation_history)` (NEW)
    - `ai.context.service (AIContextEnvelope, AIContextSection, build_ai_context_envelope)` (NEW)
    - `ai.fallback (FallbackCategory, FallbackResponses, build_contextual_fallback, get_fallback_responses)` (NEW)
    - `ai.prompts.action_catalog (AIActionCatalog, AIActionDefinition, AIActionField, AIActionPlan, AIActionRequest, build_action_catalog, get_action_catalog)` (NEW)
    - `ai.prompts.command_interpreter (CommandInterpreter, get_command_interpreter)` (NEW)
    - `ai.prompts.command_registry (format_command_actions_for_prompt, get_command_intent_names, inject_command_actions_into_prompt)` (NEW)
    - `ai.prompts.flows (PRODUCT_AI_PROMPT_FLOWS, ProductAIPromptFlow, get_product_ai_prompt_flow)` (NEW)
    - `ai.prompts.manager (PromptManager, PromptTemplate, get_prompt_manager)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.chat.action_planner, ai.chat.chatbot, ai.chat.interaction_types, ai.chat.response_generator, ai.client.cache_manager, ai.context.analytics, ai.context.assembly, ai.context.history, ai.context.service, ai.fallback, ai.prompts.action_catalog, ai.prompts.command_interpreter, ai.prompts.command_registry, ai.prompts.flows, ai.prompts.manager

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_boundaries (FALSE_CRUD_SUCCESS_SUBSTRINGS, find_false_crud_claims, response_has_false_crud_claim)` (NEW)
    - `ai.chat.action_planner (ActionPlanner, answer_only_plan, clarify_plan, get_action_planner, parse_action_plan_from_text)` (NEW)
    - `ai.chat.chatbot (AIChatBotSingleton, get_ai_chatbot)` (NEW)
    - `ai.chat.interaction_types (AIInteractionType, interaction_type_for_mode)` (NEW)
    - `ai.chat.response_generator (ResponseGenerator, get_response_generator)` (NEW)
    - `ai.chat.response_postprocess (clean_system_prompt_leaks, collapse_salutation_newlines, keep_first_personalized_block, normalize_personalized_greeting, smart_truncate_response, strip_instruction_tuning_markers, strip_letter_signoffs, strip_ungrounded_checkin_claims)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.chat.action_boundaries, ai.chat.action_planner, ai.chat.chatbot, ai.chat.interaction_types, ai.chat.response_generator, ai.chat.response_postprocess

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/action_boundaries.py`
- **Purpose**: Communication channel implementation for action_boundaries
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re (Pattern, re)`
- **Used by**:
  - `ai/chat/__init__.py`
  - `ai/chat/chatbot.py`
  - `ai/chat/conversation_coherence.py`
  - `ai/chat/response_postprocess.py`
  - `ai/chat/wellness_status.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: ai/chat/__init__.py, ai/chat/chatbot.py, ai/chat/conversation_coherence.py, ai/chat/response_postprocess.py, ai/chat/wellness_status.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/action_planner.py`
- **Purpose**: Communication channel implementation for action_planner
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `ai.client.openai_client (call_openai_api)` (NEW)
    - `ai.context.phraser (phrase_current_datetime_context)` (NEW)
    - `ai.prompts.action_catalog (AIActionCatalog, AIActionPlan, AIActionRequest, ResponseIntent, get_action_catalog)` (NEW)
    - `ai.prompts.command_registry (canonicalize_intent_name)` (NEW)
    - `ai.prompts.planning (build_planning_system_prompt)` (NEW)
    - `ai.usage_policy (AIUsageFeature, is_ai_usage_allowed)` (NEW)
    - `core.config (AI_ACTION_PLAN_MIN_CONFIDENCE, AI_COMMAND_PARSING_TIMEOUT, AI_COMMAND_TEMPERATURE)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.response_tracking (get_recent_chat_interactions)` (NEW)
    - `tasks.task_reference (action_accepts_pronoun_task, is_pronoun_task_identifier, message_uses_task_pronoun)` (NEW)
    - `user.context_manager (user_context_manager)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Iterable)`
    - `json`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/__init__.py`
  - `ai/prompts/command_interpreter.py`
  - `communication/message_processing/action_plan_executor.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, ai.client.openai_client, ai.context.phraser, ai.prompts.action_catalog, ai.prompts.command_registry, ai.prompts.planning, ai.usage_policy, core.config, core.error_handling, core.logger, core.response_tracking, tasks.task_reference, user.context_manager
- Removed: ai/__init__.py, ai/chat/__init__.py, ai/prompts/command_interpreter.py, collections.abc, communication/message_processing/action_plan_executor.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/chatbot.py`
- **Purpose**: Communication channel implementation for chatbot
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_boundaries (UNCLEAR_USER_INPUT_REPLY, is_uninterpretable_user_prompt)` (NEW)
    - `ai.chat.conversation_coherence (align_response_to_conversation_topic)` (NEW)
    - `ai.chat.interaction_types (AIInteractionType, interaction_type_for_mode)` (NEW)
    - `ai.chat.profile_message_variety (build_profile_variety_prompt)` (NEW)
    - `ai.chat.response_generator (get_response_generator)` (NEW)
    - `ai.chat.response_postprocess (clean_system_prompt_leaks, collapse_persona_definition_echo, collapse_salutation_newlines, keep_first_personalized_block, normalize_personalized_greeting, polish_greeting_response, repair_action_status_reply, repair_command_clarification_reply, repair_direct_fact_reply, repair_direct_helpful_reply, repair_emotional_support_reply, repair_focus_reply, repair_short_story_mismatch, repair_simple_arithmetic_reply, repair_symbol_only_topic_reply, repair_unexecuted_chat_create_reply, repair_vague_capabilities_reply, sanitize_false_crud_claims, smart_truncate_response, strip_instruction_tuning_markers, strip_letter_signoffs, strip_ungrounded_checkin_claims, trim_verbose_reply_for_simple_prompt)` (NEW)
    - `ai.chat.wellness_status (build_honest_wellness_status_reply, context_has_wellness_data, is_wellness_status_question, reinforce_wellness_honesty_if_needed)` (NEW)
    - `ai.client.cache_manager (get_response_cache)` (NEW)
    - `ai.client.openai_client (OpenAICompletion, call_openai_api, complete_openai_chat, test_openai_connection)` (NEW)
    - `ai.context.service (build_ai_context_envelope)` (NEW)
    - `ai.fallback (data_access, get_fallback_responses)` (NEW)
    - `ai.fallback.conversational (reply_cites_checkin_statistics, simple_greeting_text)` (NEW)
    - `ai.fallback.profile_helpers (load_user_context, name_prefix_from_context, preferred_name_from_context)` (NEW)
    - `ai.prompts.command_interpreter (get_command_interpreter)` (NEW)
    - `ai.prompts.manager (MINIMAL_CHAT_SYSTEM_PROMPT, get_persona_prompt_text, get_prompt_manager)` (NEW)
    - `ai.usage_policy (AIUsageFeature, get_ai_usage_policy_status, is_ai_usage_allowed, usage_feature_for_response_mode)` (NEW)
    - `core.config (AI_CACHE_RESPONSES, AI_CHAT_TEMPERATURE, AI_CLARIFICATION_TEMPERATURE, AI_COMMAND_TEMPERATURE, AI_CONTEXTUAL_RESPONSE_TIMEOUT, AI_MAX_RESPONSE_LENGTH, AI_MAX_RESPONSE_TOKENS, AI_MAX_RESPONSE_WORDS, AI_PERSONALIZED_MESSAGE_TIMEOUT, AI_QUICK_RESPONSE_TIMEOUT, AI_SYSTEM_PROMPT_PATH, AI_TIMEOUT_SECONDS, AI_USE_CUSTOM_PROMPT, OPENAI_BASE_URL, OPENAI_MODEL)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.health_context_builder (PERSONALIZED_PROFILE_CONTEXT_MAX_CHARS, PERSONALIZED_WELLNESS_CONTEXT_MAX_CHARS, build_personalized_checkin_context, build_personalized_google_health_context, build_personalized_profile_context)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.response_tracking (store_chat_interaction)` (NEW)
    - `integrations.google_health.sync_manager (refresh_health_for_message)` (NEW)
    - `user.context_manager (user_context_manager)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `collections`
    - `json`
    - `os`
    - `threading`
    - `uuid`
  - **Third-party**:
    - `psutil`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/__init__.py`
  - `ai/chat/action_planner.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/conversation_flow_manager.py`
  - `communication/message_processing/interaction_manager.py`
  - `messages/message_reactions.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_effort.py`

**Dependency Changes**:
- Added: ai.chat.action_boundaries, ai.chat.conversation_coherence, ai.chat.interaction_types, ai.chat.profile_message_variety, ai.chat.response_generator, ai.chat.response_postprocess, ai.chat.wellness_status, ai.client.cache_manager, ai.client.openai_client, ai.context.service, ai.fallback, ai.fallback.conversational, ai.fallback.profile_helpers, ai.prompts.command_interpreter, ai.prompts.manager, ai.usage_policy, core.config, core.error_handling, core.health_context_builder, core.logger, core.response_tracking, integrations.google_health.sync_manager, user.context_manager
- Removed: ai/__init__.py, ai/chat/__init__.py, ai/chat/action_planner.py, communication/core/channel_orchestrator.py, communication/message_processing/command_parser.py, communication/message_processing/conversation_flow_manager.py, communication/message_processing/interaction_manager.py, messages/message_reactions.py, tasks/task_breakdown.py, tasks/task_effort.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/conversation_coherence.py`
- **Purpose**: Communication channel implementation for conversation_coherence
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_boundaries (UNCLEAR_USER_INPUT_REPLY)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/chatbot.py`

**Dependency Changes**:
- Added: ai.chat.action_boundaries, core.error_handling
- Removed: ai/chat/chatbot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/interaction_types.py`
- **Purpose**: Communication channel implementation for interaction_types
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `enum (StrEnum)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/__init__.py`
  - `ai/chat/chatbot.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: ai/__init__.py, ai/chat/__init__.py, ai/chat/chatbot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/profile_message_variety.py`
- **Purpose**: Communication channel implementation for profile_message_variety
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `messages.message_data_manager (get_recent_messages)` (NEW)
  - **Standard Library**:
    - `json`
    - `random`
- **Used by**:
  - `ai/chat/chatbot.py`

**Dependency Changes**:
- Added: core.error_handling, messages.message_data_manager
- Removed: ai/chat/chatbot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/response_generator.py`
- **Purpose**: Communication channel implementation for response_generator
- **Dependencies**:
  - **Local**:
    - `ai.context.assembly (assemble_comprehensive_messages)` (NEW)
    - `ai.prompts.manager (MINIMAL_CHAT_SYSTEM_PROMPT, get_prompt_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/__init__.py`
  - `ai/chat/chatbot.py`

**Dependency Changes**:
- Added: ai.context.assembly, ai.prompts.manager, core.error_handling, core.logger
- Removed: ai/__init__.py, ai/chat/__init__.py, ai/chat/chatbot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/response_postprocess.py`
- **Purpose**: Communication channel implementation for response_postprocess
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_boundaries (UNCLEAR_USER_INPUT_REPLY, find_false_crud_claims)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `re`
- **Used by**:
  - `ai/chat/__init__.py`
  - `ai/chat/chatbot.py`
  - `communication/message_processing/response_enhancer.py`

**Dependency Changes**:
- Added: ai.chat.action_boundaries, core.error_handling
- Removed: ai/chat/__init__.py, ai/chat/chatbot.py, communication/message_processing/response_enhancer.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/chat/wellness_status.py`
- **Purpose**: Communication channel implementation for wellness_status
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_boundaries (UNCLEAR_USER_INPUT_REPLY)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (context_has_usable_health_wellness, health_wellness_snippet_from_context)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/chatbot.py`
  - `ai/context/service.py`

**Dependency Changes**:
- Added: ai.chat.action_boundaries, core.error_handling, core.health_context_builder
- Removed: ai/chat/chatbot.py, ai/context/service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/client/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.client.cache_manager (CacheEntry, ContextCache, ResponseCache, get_context_cache, get_response_cache)` (NEW)
    - `ai.client.openai_client (call_openai_api, test_openai_connection)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.client.cache_manager, ai.client.openai_client

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/client/cache_manager.py`
- **Purpose**: Communication channel implementation for cache_manager
- **Dependencies**:
  - **Local**:
    - `core.config (AI_CACHE_RESPONSES, AI_RESPONSE_CACHE_TTL, CONTEXT_CACHE_MAX_SIZE, CONTEXT_CACHE_TTL)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `copy (deepcopy)`
    - `dataclasses (dataclass, field)`
    - `hashlib`
    - `json`
    - `threading`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/chatbot.py`
  - `ai/client/__init__.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger
- Removed: ai/__init__.py, ai/chat/chatbot.py, ai/client/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/client/openai_client.py`
- **Purpose**: Communication channel implementation for openai_client
- **Dependencies**:
  - **Local**:
    - `ai.usage_policy (AIUsageFeature, is_ai_usage_allowed)` (NEW)
    - `core.config (AI_API_CALL_TIMEOUT, AI_CONNECTION_TEST_TIMEOUT, AI_CONTEXT_TOKENS, OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
  - **Third-party**:
    - `requests`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/client/__init__.py`
  - `communication/message_processing/response_enhancer.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_effort.py`

**Dependency Changes**:
- Added: ai.usage_policy, core.config, core.error_handling, core.logger
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/client/__init__.py, communication/message_processing/response_enhancer.py, tasks/task_breakdown.py, tasks/task_effort.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.context.analytics (CheckinAnalysis, ContextAnalysis, analyze_checkin_entries)` (NEW)
    - `ai.context.assembly (assemble_comprehensive_messages, build_context_parts)` (NEW)
    - `ai.context.history (ConversationHistory, ConversationMessage, ConversationSession, get_conversation_history)` (NEW)
    - `ai.context.service (AIContextEnvelope, AIContextSection, build_ai_context_envelope)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.context.analytics, ai.context.assembly, ai.context.history, ai.context.service

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/analytics.py`
- **Purpose**: Communication channel implementation for analytics
- **Dependencies**:
  - **Local**:
    - `checkins.analysis (CheckinAnalysis, ContextAnalysis, _calculate_wellness_score, _determine_trend, _generate_insights, analyze_checkin_entries, calculate_wellness_score, determine_numeric_trend, generate_insights)` (NEW)
- **Used by**:
  - `ai/__init__.py`
  - `ai/context/__init__.py`
  - `ai/context/phraser.py`
  - `ai/fallback/checkin_summary.py`

**Dependency Changes**:
- Added: checkins.analysis
- Removed: ai/__init__.py, ai/context/__init__.py, ai/context/phraser.py, ai/fallback/checkin_summary.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/assembly.py`
- **Purpose**: Communication channel implementation for assembly
- **Dependencies**:
  - **Local**:
    - `ai.context.phraser (_append_feature_availability_line, _checkin_completed_today, _phrase_feature_status_lines, _phrase_mood_trend, _phrase_recent_checkin_count, _phrase_recent_sent_messages, _phrase_schedule_details, _phrase_task_data, _phrase_task_reminder, _phrase_today_checkin_status, append_current_datetime_context, append_profile_sections, phrase_checkin_summary)` (NEW)
    - `ai.context.service (AIContextEnvelope, build_ai_context_envelope)` (NEW)
    - `ai.prompts.flows (get_product_ai_prompt_flow)` (NEW)
    - `ai.prompts.manager (MINIMAL_CHAT_SYSTEM_PROMPT, get_prompt_manager)` (NEW)
    - `checkins.analysis (analysis_from_structured)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `user.context_manager (user_context_manager)` (NEW)
  - **Standard Library**:
    - `json`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/response_generator.py`
  - `ai/context/__init__.py`
  - `communication/message_processing/response_enhancer.py`

**Dependency Changes**:
- Added: ai.context.phraser, ai.context.service, ai.prompts.flows, ai.prompts.manager, checkins.analysis, core.error_handling, user.context_manager
- Removed: ai/__init__.py, ai/chat/response_generator.py, ai/context/__init__.py, communication/message_processing/response_enhancer.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/chatbot_context.py`
- **Purpose**: Communication channel implementation for chatbot_context
- **Dependencies**:
  - **Local**:
    - `ai.context.service (AIContextEnvelope, build_ai_context_envelope)` (NEW)
    - `checkins.analysis (analysis_from_structured)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (health_wellness_snippet_from_context)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `user/context_manager.py`

**Dependency Changes**:
- Added: ai.context.service, checkins.analysis, core.error_handling, core.health_context_builder, core.logger
- Removed: user/context_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/history.py`
- **Purpose**: Communication channel implementation for history
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_filename)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `datetime`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/context/__init__.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities
- Removed: ai/__init__.py, ai/context/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/lifecycle.py`
- **Purpose**: Communication channel implementation for lifecycle
- **Dependencies**:
  - **Local**:
    - `ai.client (cache_manager)` (NEW)
    - `ai.context (history)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `user.context_manager (user_context_manager)` (NEW)
- **Used by**:
  - `core/response_tracking.py`
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: ai.client, ai.context, core.error_handling, user.context_manager
- Removed: core/response_tracking.py, core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/phraser.py`
- **Purpose**: Communication channel implementation for phraser
- **Dependencies**:
  - **Local**:
    - `ai.context.analytics (ContextAnalysis, analyze_checkin_entries)` (NEW)
    - `checkins.analysis (coerce_yes_no, response_value)` (NEW)
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_recent_checkins, is_user_checkins_enabled)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (build_recent_health_patterns, build_safe_health_guidance_summary)` (NEW)
    - `core.health_signals (health_personalization_allowed)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.time_utilities (TIME_ONLY_MINUTE, format_datetime_for_ai_prompt, format_timestamp, parse_timestamp_full)` (NEW)
    - `messages.message_data_manager (get_recent_messages, is_automated_messages_enabled)` (NEW)
    - `scheduler.user_timezone (localized_now_for_user, resolve_user_timezone_str, user_local_date)` (NEW)
    - `tasks (are_tasks_enabled, get_tasks_due_soon, get_user_task_stats, load_active_tasks)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date)` (NEW)
  - **Standard Library**:
    - `datetime (date)`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/context/assembly.py`
  - `ai/context/service.py`

**Dependency Changes**:
- Added: ai.context.analytics, checkins.analysis, checkins.checkin_data_manager, core, core.error_handling, core.health_context_builder, core.health_signals, core.logger, core.profile_v2_io, core.time_utilities, messages.message_data_manager, scheduler.user_timezone, tasks, tasks.task_data_handlers
- Removed: ai/chat/action_planner.py, ai/context/assembly.py, ai/context/service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/context/service.py`
- **Purpose**: Communication channel implementation for service
- **Dependencies**:
  - **Local**:
    - `ai.chat.wellness_status (is_wellness_status_question)` (NEW)
    - `ai.context.phraser (phrase_current_datetime_context)` (NEW)
    - `ai.prompts.action_catalog (get_action_catalog)` (NEW)
    - `checkins.analysis (analyze_checkin_entries)` (NEW)
    - `checkins.checkin_service (get_checkin_start_status, get_recent_checkin_summary)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.health_context_builder (build_recent_health_patterns, build_safe_health_guidance_summary)` (NEW)
    - `core.health_signals (health_personalization_allowed)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.response_tracking (get_recent_chat_interactions)` (NEW)
    - `core.schedule_utilities (get_active_schedules)` (NEW)
    - `core.time_format_constants (DATE_DISPLAY_WEEKDAY)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIME_ONLY_MINUTE, format_datetime_for_ai_prompt, format_timestamp, now_timestamp_full)` (NEW)
    - `messages.message_data_manager (get_recent_messages, is_automated_messages_enabled, load_user_messages)` (NEW)
    - `notebook (notebook_service)` (NEW)
    - `scheduler.user_timezone (localized_now_for_user, resolve_user_timezone_str)` (NEW)
    - `tasks (are_tasks_enabled, task_service)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass, field)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/chatbot.py`
  - `ai/context/__init__.py`
  - `ai/context/assembly.py`
  - `ai/context/chatbot_context.py`
  - `ai/fallback/context.py`
  - `ai/fallback/coordinator.py`

**Dependency Changes**:
- Added: ai.chat.wellness_status, ai.context.phraser, ai.prompts.action_catalog, checkins.analysis, checkins.checkin_service, core, core.error_handling, core.health_context_builder, core.health_signals, core.profile_v2_io, core.response_tracking, core.schedule_utilities, core.time_format_constants, core.time_utilities, messages.message_data_manager, notebook, scheduler.user_timezone, tasks
- Removed: ai/__init__.py, ai/chat/chatbot.py, ai/context/__init__.py, ai/context/assembly.py, ai/context/chatbot_context.py, ai/fallback/context.py, ai/fallback/coordinator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `ai.fallback.context (FallbackContext, build_fallback_context)` (NEW)
    - `ai.fallback.coordinator (build_contextual_fallback)` (NEW)
    - `ai.fallback.data_access (get_recent_responses, get_user_data)` (NEW)
    - `ai.fallback.personalized (build_personalized_message)` (NEW)
    - `ai.fallback.profile_helpers (personalize_with_profile_name)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.fallback.categories, ai.fallback.context, ai.fallback.coordinator, ai.fallback.data_access, ai.fallback.personalized, ai.fallback.profile_helpers, core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/action_hints.py`
- **Purpose**: Communication channel implementation for action_hints
- **Dependencies**:
  - **Local**:
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `ai.fallback.context (FallbackContext)` (NEW)
    - `ai.prompts.action_catalog (get_action_catalog)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**:
  - `ai/fallback/coordinator.py`

**Dependency Changes**:
- Added: ai.fallback.categories, ai.fallback.context, ai.prompts.action_catalog, core.error_handling
- Removed: ai/fallback/coordinator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/categories.py`
- **Purpose**: Communication channel implementation for categories
- **Dependencies**:
  - **Standard Library**:
    - `enum (Enum)`
- **Used by**:
  - `ai/fallback/__init__.py`
  - `ai/fallback/action_hints.py`
  - `ai/fallback/checkin_summary.py`
  - `ai/fallback/conversational.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/envelope_summaries.py`
  - `ai/fallback/personalized.py`

**Dependency Changes**:
- Removed: ai/fallback/__init__.py, ai/fallback/action_hints.py, ai/fallback/checkin_summary.py, ai/fallback/conversational.py, ai/fallback/coordinator.py, ai/fallback/envelope_summaries.py, ai/fallback/personalized.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/checkin_summary.py`
- **Purpose**: Communication channel implementation for checkin_summary
- **Dependencies**:
  - **Local**:
    - `ai.context.analytics (ContextAnalysis)` (NEW)
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (format_health_guidance_for_user_reply)` (NEW)
  - **Standard Library**:
    - `re`
- **Used by**:
  - `ai/fallback/coordinator.py`
  - `ai/fallback/envelope_summaries.py`

**Dependency Changes**:
- Added: ai.context.analytics, ai.fallback.categories, core.error_handling, core.health_context_builder
- Removed: ai/fallback/coordinator.py, ai/fallback/envelope_summaries.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/context.py`
- **Purpose**: Communication channel implementation for context
- **Dependencies**:
  - **Local**:
    - `ai.context.service (AIContextEnvelope, build_ai_context_envelope)` (NEW)
    - `ai.fallback.profile_helpers (name_prefix_from_context, preferred_name_from_context)` (NEW)
    - `checkins.analysis (analysis_from_structured)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `typing (Any)`
- **Used by**:
  - `ai/fallback/__init__.py`
  - `ai/fallback/action_hints.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/envelope_summaries.py`

**Dependency Changes**:
- Added: ai.context.service, ai.fallback.profile_helpers, checkins.analysis, core.error_handling
- Removed: ai/fallback/__init__.py, ai/fallback/action_hints.py, ai/fallback/coordinator.py, ai/fallback/envelope_summaries.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/conversational.py`
- **Purpose**: Communication channel implementation for conversational
- **Dependencies**:
  - **Local**:
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `re`
- **Used by**:
  - `ai/chat/chatbot.py`
  - `ai/fallback/coordinator.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/response_enhancer.py`

**Dependency Changes**:
- Added: ai.fallback.categories, core.error_handling
- Removed: ai/chat/chatbot.py, ai/fallback/coordinator.py, communication/message_processing/action_plan_executor.py, communication/message_processing/interaction_manager.py, communication/message_processing/response_enhancer.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/coordinator.py`
- **Purpose**: Communication channel implementation for coordinator
- **Dependencies**:
  - **Local**:
    - `ai.context.service (AIContextEnvelope)` (NEW)
    - `ai.fallback.action_hints (try_action_unavailable_response)` (NEW)
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `ai.fallback.checkin_summary (try_checkin_summary_response, try_health_guidance_wellness_response)` (NEW)
    - `ai.fallback.context (FallbackContext, build_fallback_context)` (NEW)
    - `ai.fallback.conversational (default_contextual_response, try_conversational_support, try_new_user_no_context, try_technical_unavailable)` (NEW)
    - `ai.fallback.data_access` (NEW)
    - `ai.fallback.envelope_summaries (try_envelope_summary_response)` (NEW)
    - `ai.fallback.profile_helpers (load_user_context, name_prefix_from_context, preferred_name_from_context)` (NEW)
    - `checkins.analysis (analysis_from_structured)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (health_wellness_snippet_from_context)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**:
  - `ai/fallback/__init__.py`

**Dependency Changes**:
- Added: ai.context.service, ai.fallback.action_hints, ai.fallback.categories, ai.fallback.checkin_summary, ai.fallback.context, ai.fallback.conversational, ai.fallback.data_access, ai.fallback.envelope_summaries, ai.fallback.profile_helpers, checkins.analysis, core.error_handling, core.health_context_builder
- Removed: ai/fallback/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/data_access.py`
- **Purpose**: Communication channel implementation for data_access
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.response_tracking (get_recent_responses)` (NEW)
- **Used by**:
  - `ai/fallback/__init__.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/personalized.py`
  - `ai/fallback/profile_helpers.py`

**Dependency Changes**:
- Added: core, core.response_tracking
- Removed: ai/fallback/__init__.py, ai/fallback/coordinator.py, ai/fallback/personalized.py, ai/fallback/profile_helpers.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/envelope_summaries.py`
- **Purpose**: Communication channel implementation for envelope_summaries
- **Dependencies**:
  - **Local**:
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `ai.fallback.checkin_summary (try_checkin_summary_response)` (NEW)
    - `ai.fallback.context (FallbackContext, analyze_fallback_checkins)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_context_builder (health_wellness_snippet_from_context)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**:
  - `ai/fallback/coordinator.py`

**Dependency Changes**:
- Added: ai.fallback.categories, ai.fallback.checkin_summary, ai.fallback.context, core.error_handling, core.health_context_builder
- Removed: ai/fallback/coordinator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/personalized.py`
- **Purpose**: Communication channel implementation for personalized
- **Dependencies**:
  - **Local**:
    - `ai.fallback.categories (FallbackCategory)` (NEW)
    - `ai.fallback.data_access` (NEW)
    - `ai.fallback.profile_helpers (name_prefix_from_context)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.health_context_builder (build_user_facing_signal_wellness_snippet)` (NEW)
    - `core.health_signals (health_personalization_allowed)` (NEW)
    - `integrations.google_health.sync_manager (refresh_health_for_message)` (NEW)
    - `messages.message_data_manager (get_recent_messages)` (NEW)
  - **Standard Library**:
    - `random`
- **Used by**:
  - `ai/fallback/__init__.py`

**Dependency Changes**:
- Added: ai.fallback.categories, ai.fallback.data_access, ai.fallback.profile_helpers, core.error_handling, core.health_context_builder, core.health_signals, integrations.google_health.sync_manager, messages.message_data_manager
- Removed: ai/fallback/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/fallback/profile_helpers.py`
- **Purpose**: Communication channel implementation for profile_helpers
- **Dependencies**:
  - **Local**:
    - `ai.fallback.data_access` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
- **Used by**:
  - `ai/chat/chatbot.py`
  - `ai/fallback/__init__.py`
  - `ai/fallback/context.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/personalized.py`

**Dependency Changes**:
- Added: ai.fallback.data_access, core.error_handling
- Removed: ai/chat/chatbot.py, ai/fallback/__init__.py, ai/fallback/context.py, ai/fallback/coordinator.py, ai/fallback/personalized.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `ai.prompts.action_catalog (AIActionCatalog, AIActionDefinition, AIActionField, AIActionPlan, AIActionRequest, build_action_catalog, get_action_catalog)` (NEW)
    - `ai.prompts.command_interpreter (CommandInterpreter, get_command_interpreter)` (NEW)
    - `ai.prompts.command_registry (format_command_actions_for_prompt, get_command_intent_names, inject_command_actions_into_prompt)` (NEW)
    - `ai.prompts.flows (PRODUCT_AI_PROMPT_FLOWS, ProductAIPromptFlow, RUNTIME_PROMPT_CATEGORIES, get_product_ai_prompt_flow)` (NEW)
    - `ai.prompts.manager (PromptManager, PromptTemplate, get_prompt_manager)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.prompts.action_catalog, ai.prompts.command_interpreter, ai.prompts.command_registry, ai.prompts.flows, ai.prompts.manager

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/action_catalog.py`
- **Purpose**: Communication channel implementation for action_catalog
- **Dependencies**:
  - **Local**:
    - `ai.prompts.command_registry (get_initialized_command_intent_names)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass, field)`
    - `typing (Any, Literal)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/action_planner.py`
  - `ai/context/service.py`
  - `ai/fallback/action_hints.py`
  - `ai/prompts/__init__.py`
  - `ai/prompts/command_interpreter.py`
  - `ai/prompts/manager.py`
  - `ai/prompts/planning.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/action_request_adapter.py`

**Dependency Changes**:
- Added: ai.prompts.command_registry, core.error_handling
- Removed: ai/__init__.py, ai/chat/action_planner.py, ai/context/service.py, ai/fallback/action_hints.py, ai/prompts/__init__.py, ai/prompts/command_interpreter.py, ai/prompts/manager.py, ai/prompts/planning.py, communication/message_processing/action_plan_executor.py, communication/message_processing/action_request_adapter.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/command_interpreter.py`
- **Purpose**: Communication channel implementation for command_interpreter
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_planner (ActionPlanner)` (NEW)
    - `ai.prompts.action_catalog (get_action_catalog)` (NEW)
    - `ai.prompts.planning (build_planning_system_prompt)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `json`
    - `re`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/chatbot.py`
  - `ai/prompts/__init__.py`

**Dependency Changes**:
- Added: ai.chat.action_planner, ai.prompts.action_catalog, ai.prompts.planning, core.error_handling
- Removed: ai/__init__.py, ai/chat/chatbot.py, ai/prompts/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/command_registry.py`
- **Purpose**: Communication channel implementation for command_registry
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.command_parser (get_enhanced_command_parser, get_rule_based_intent_names)` (NEW)
    - `communication.message_processing.intent_validation (canonicalize_intent_name)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Iterable)`
    - `re`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/action_planner.py`
  - `ai/prompts/__init__.py`
  - `ai/prompts/action_catalog.py`

**Dependency Changes**:
- Added: communication.message_processing.command_parser, communication.message_processing.intent_validation, core.error_handling
- Removed: ai/__init__.py, ai/chat/action_planner.py, ai/prompts/__init__.py, ai/prompts/action_catalog.py, collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/flows.py`
- **Purpose**: Communication channel implementation for flows
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `typing (Literal)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/context/assembly.py`
  - `ai/prompts/__init__.py`
  - `ai/prompts/manager.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: ai/__init__.py, ai/context/assembly.py, ai/prompts/__init__.py, ai/prompts/manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/manager.py`
- **Purpose**: Communication channel implementation for manager
- **Dependencies**:
  - **Local**:
    - `ai.prompts.action_catalog (get_action_catalog)` (NEW)
    - `ai.prompts.flows (RUNTIME_PROMPT_CATEGORIES, get_product_ai_prompt_flow)` (NEW)
    - `ai.prompts.planning (build_planning_system_prompt)` (NEW)
    - `core.config (AI_SYSTEM_PROMPT_PATH, AI_USE_CUSTOM_PROMPT)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.resource_paths (shipped_resource_path)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `ai/__init__.py`
  - `ai/chat/chatbot.py`
  - `ai/chat/response_generator.py`
  - `ai/context/assembly.py`
  - `ai/prompts/__init__.py`

**Dependency Changes**:
- Added: ai.prompts.action_catalog, ai.prompts.flows, ai.prompts.planning, core.config, core.error_handling, core.logger, core.resource_paths
- Removed: ai/__init__.py, ai/chat/chatbot.py, ai/chat/response_generator.py, ai/context/assembly.py, ai/prompts/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/prompts/planning.py`
- **Purpose**: Communication channel implementation for planning
- **Dependencies**:
  - **Local**:
    - `ai.prompts.action_catalog (get_action_catalog)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/prompts/command_interpreter.py`
  - `ai/prompts/manager.py`

**Dependency Changes**:
- Added: ai.prompts.action_catalog, core.error_handling
- Removed: ai/chat/action_planner.py, ai/prompts/command_interpreter.py, ai/prompts/manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ai/usage_policy.py`
- **Purpose**: Communication channel implementation for usage_policy
- **Dependencies**:
  - **Local**:
    - `core.ai_usage_settings (read_ai_usage_settings)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `enum (StrEnum)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/client/openai_client.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/response_enhancer.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_effort.py`

**Dependency Changes**:
- Added: core.ai_usage_settings, core.error_handling
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/client/openai_client.py, communication/message_processing/action_plan_executor.py, communication/message_processing/response_enhancer.py, tasks/task_breakdown.py, tasks/task_effort.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `checkins/`

#### `checkins/__init__.py`
- **Purpose**: Module for checkins/__init__.py
- **Dependencies**:
  - **Third-party**:
    - `analysis (CheckinAnalysis, ContextAnalysis, analyze_checkin_entries)`
    - `checkin_analytics (CheckinAnalytics)`
    - `checkin_data_manager (checkin_runtime_timestamp, get_checkins_by_days, get_recent_checkins, is_user_checkins_enabled, store_checkin_response)`
    - `checkin_dynamic_manager (DynamicCheckinManager)`
    - `checkin_service (CheckinStartStatus, RecentCheckinSummary, checkin_display_date, get_checkin_start_status, get_recent_checkin_summary)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/analysis.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (parse_time_only_minute)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `datetime (timedelta)`
    - `typing (Any)`
- **Used by**:
  - `ai/context/analytics.py`
  - `ai/context/assembly.py`
  - `ai/context/chatbot_context.py`
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `ai/fallback/context.py`
  - `ai/fallback/coordinator.py`
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities
- Removed: ai/context/analytics.py, ai/context/assembly.py, ai/context/chatbot_context.py, ai/context/phraser.py, ai/context/service.py, ai/fallback/context.py, ai/fallback/coordinator.py, checkins/checkin_analytics.py, checkins/checkin_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/checkin_analytics.py`
- **Purpose**: Module for checkins/checkin_analytics.py
- **Dependencies**:
  - **Local**:
    - `checkins.analysis (MIN_CHECKINS_FOR_NAMED_SCORE, analyze_checkin_entries, calculate_sleep_duration, coerce_numeric, coerce_sleep_hours, coerce_yes_no, convert_score_100_to_5, convert_score_5_to_100, determine_numeric_trend, format_wellness_score_report, get_questions_asked, is_answered_value, is_question_asked, response_value, wellness_recommendations, wellness_score_level)` (NEW)
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_checkins_by_days)` (NEW)
    - `checkins.checkin_dynamic_manager (dynamic_checkin_manager)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `statistics`
    - `typing (Any)`
- **Used by**:
  - `core/web_settings.py`
  - `ui/dialogs/user_analytics_dialog.py`

**Dependency Changes**:
- Added: checkins.analysis, checkins.checkin_data_manager, checkins.checkin_dynamic_manager, core, core.error_handling, core.logger, core.time_utilities
- Removed: core/web_settings.py, ui/dialogs/user_analytics_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/checkin_data_manager.py`
- **Purpose**: Module for checkins/checkin_data_manager.py
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_dynamic_manager (dynamic_checkin_manager)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (get_user_file_path, load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_full, parse_timestamp_full, timestamp_sort_key_from_dict)` (NEW)
    - `notebook.notebook_data_manager (create_entry)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (timedelta)`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `ai/context/phraser.py`
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_service.py`
  - `communication/command_handlers/analytics_formatting.py`
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/command_handlers/profile_handler.py`
  - `communication/message_processing/conversation_flow_manager.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/user_suggestions.py`
  - `core/health_context_builder.py`
  - `core/response_tracking.py`
  - `core/web_checkins.py`
  - `storage/user_data_summaries.py`
  - `ui/dialogs/user_analytics_dialog.py`

**Dependency Changes**:
- Added: checkins.checkin_dynamic_manager, core, core.error_handling, core.file_operations, core.logger, core.time_utilities, notebook.notebook_data_manager, storage.user_data_v2_base
- Removed: ai/context/phraser.py, checkins/checkin_analytics.py, checkins/checkin_service.py, communication/command_handlers/analytics_formatting.py, communication/command_handlers/checkin_handler.py, communication/command_handlers/interaction_handlers.py, communication/command_handlers/profile_handler.py, communication/message_processing/conversation_flow_manager.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/user_suggestions.py, core/health_context_builder.py, core/response_tracking.py, core/web_checkins.py, storage/user_data_summaries.py, ui/dialogs/user_analytics_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/checkin_dynamic_manager.py`
- **Purpose**: Module for checkins/checkin_dynamic_manager.py
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_preferences)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `pathlib (Path)`
    - `random`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_data_manager.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `core/web_user_settings.py`
  - `ui/widgets/checkin_settings_widget.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.file_operations, core.logger
- Removed: checkins/checkin_analytics.py, checkins/checkin_data_manager.py, communication/message_processing/flows/checkin_flow.py, core/web_user_settings.py, ui/widgets/checkin_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/checkin_schemas.py`
- **Purpose**: Module for checkins/checkin_schemas.py
- **Dependencies**:
  - **Local**:
    - `core.time_utilities (parse_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION, SourceModel, v2_schema_validation_error)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field, field_validator)`
- **Used by**:
  - `communication/message_processing/flows/checkin_flow.py`
  - `core/web_user_settings.py`
  - `storage/user_data_v2_envelopes.py`
  - `ui/dialogs/checkin_management_dialog.py`
  - `ui/widgets/checkin_settings_widget.py`

**Dependency Changes**:
- Added: core.time_utilities, storage.user_data_v2_base
- Removed: communication/message_processing/flows/checkin_flow.py, core/web_user_settings.py, storage/user_data_v2_envelopes.py, ui/dialogs/checkin_management_dialog.py, ui/widgets/checkin_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `checkins/checkin_service.py`
- **Purpose**: Module for checkins/checkin_service.py
- **Dependencies**:
  - **Local**:
    - `checkins.analysis (coerce_numeric, is_question_asked, response_value)` (NEW)
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_recent_checkins, is_user_checkins_enabled)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (parse_timestamp_full)` (NEW)
    - `scheduler.user_timezone (user_local_date)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `datetime (datetime, timedelta)`
    - `typing (Any)`
- **Used by**:
  - `ai/context/service.py`
  - `communication/command_handlers/checkin_handler.py`
  - `core/message_pressure.py`
  - `core/web_checkins.py`

**Dependency Changes**:
- Added: checkins.analysis, checkins.checkin_data_manager, core.error_handling, core.time_utilities, scheduler.user_timezone
- Removed: ai/context/service.py, communication/command_handlers/checkin_handler.py, core/message_pressure.py, core/web_checkins.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `communication/` - Communication services and orchestration

#### `communication/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `core.channel_monitor (ChannelMonitor)` (NEW)
    - `core.channel_orchestrator (BotInitializationError, CommunicationManager, MessageSendError)` (NEW)
    - `core.factory (ChannelFactory)` (NEW)
    - `core.retry_manager (QueuedMessage, RetryManager)` (NEW)
  - **Third-party**:
    - `command_handlers.analytics_handler (AnalyticsHandler)`
    - `command_handlers.base_handler (InteractionHandler)`
    - `command_handlers.checkin_handler (CheckinHandler)`
    - `command_handlers.interaction_handlers (HelpHandler, get_all_handlers, get_interaction_handler)`
    - `command_handlers.profile_handler (ProfileHandler)`
    - `command_handlers.schedule_handler (ScheduleManagementHandler)`
    - `command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `command_handlers.task_handler (TaskManagementHandler)`
    - `communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)`
    - `communication_channels.base.command_registry (CommandRegistry, DiscordCommandRegistry, EmailCommandRegistry, get_command_registry)`
    - `communication_channels.base.message_formatter (EmailMessageFormatter, MessageFormatter, TextMessageFormatter, get_message_formatter)`
    - `communication_channels.base.rich_formatter (DiscordRichFormatter, EmailRichFormatter, RichFormatter, get_rich_formatter)`
    - `communication_channels.discord.api_client (DiscordAPIClient, MessageData, SendMessageOptions, get_discord_api_client)`
    - `communication_channels.discord.bot (DiscordBot)`
    - `communication_channels.discord.events.status (DiscordConnectionStatus)`
    - `communication_channels.email.bot (EmailBot, EmailBotError)`
    - `message_processing.command_parser (EnhancedCommandParser, ParsingResult, get_enhanced_command_parser, parse_command)`
    - `message_processing.conversation_flow_manager (ConversationManager, conversation_manager)`
    - `message_processing.interaction_manager (CommandDefinition, InteractionManager, get_interaction_manager, handle_user_message)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.channel_monitor, core.channel_orchestrator, core.factory, core.retry_manager
- Removed: command_handlers.analytics_handler, command_handlers.base_handler, command_handlers.checkin_handler, command_handlers.interaction_handlers, command_handlers.profile_handler, command_handlers.schedule_handler, command_handlers.shared_types, command_handlers.task_handler, communication_channels.base.base_channel, communication_channels.base.command_registry, communication_channels.base.message_formatter, communication_channels.base.rich_formatter, communication_channels.discord.api_client, communication_channels.discord.bot, communication_channels.discord.events.status, communication_channels.email.bot, message_processing.command_parser, message_processing.conversation_flow_manager, message_processing.interaction_manager

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Third-party**:
    - `base_handler (InteractionHandler)`
    - `interaction_handlers (get_all_handlers, get_interaction_handler)`
    - `shared_types (InteractionResponse, ParsedCommand)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/account_handler.py`
- **Purpose**: Communication channel implementation for account_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `communication.core.channel_orchestrator (CommunicationManager)`
    - `core (create_new_user, get_user_data, get_user_id_by_identifier, update_user_account)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.user_identity (user_display_label)` (NEW)
    - `storage.user_data_operations (update_user_index)`
  - **Standard Library**:
    - `secrets`
    - `string`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/onboarding/account_flow_handler.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.user_identity
- Removed: communication/communication_channels/discord/onboarding/account_flow_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/analytics_formatting.py`
- **Purpose**: Communication channel implementation for analytics_formatting
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager`
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/checkin_analytics_handler.py`
  - `communication/command_handlers/task_analytics_handler.py`
  - `communication/command_handlers/trend_analytics_handler.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/command_handlers/checkin_analytics_handler.py, communication/command_handlers/task_analytics_handler.py, communication/command_handlers/trend_analytics_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/analytics_handler.py`
- **Purpose**: Communication channel implementation for analytics_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers (checkin_analytics_handler, task_analytics_handler, trend_analytics_handler)` (NEW)
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.command_handlers, core.error_handling

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/base_handler.py`
- **Purpose**: Communication channel implementation for base_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `storage.user_id (is_valid_user_id)` (NEW)
  - **Standard Library**:
    - `abc (ABC, abstractmethod)`
- **Used by**:
  - `communication/command_handlers/account_handler.py`
  - `communication/command_handlers/analytics_handler.py`
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/create_menu_handler.py`
  - `communication/command_handlers/handler_registry.py`
  - `communication/command_handlers/health_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/command_handlers/natural_language_handler.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/profile_handler.py`
  - `communication/command_handlers/schedule_handler.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, storage.user_id
- Removed: communication/command_handlers/account_handler.py, communication/command_handlers/analytics_handler.py, communication/command_handlers/checkin_handler.py, communication/command_handlers/create_menu_handler.py, communication/command_handlers/handler_registry.py, communication/command_handlers/health_handler.py, communication/command_handlers/interaction_handlers.py, communication/command_handlers/natural_language_handler.py, communication/command_handlers/notebook_handler.py, communication/command_handlers/profile_handler.py, communication/command_handlers/schedule_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/checkin_analytics_handler.py`
- **Purpose**: Communication channel implementation for checkin_analytics_handler
- **Dependencies**:
  - **Local**:
    - `checkins (checkin_analytics, checkin_data_manager, checkin_dynamic_manager)` (NEW)
    - `communication.command_handlers.analytics_formatting (AnalyticsFormattingMixin)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `core (core, error_handling, time_utilities)` (NEW)
  - **Standard Library**:
    - `collections (Counter)`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: checkins, communication.command_handlers.analytics_formatting, communication.command_handlers.shared_types, core

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/checkin_handler.py`
- **Purpose**: Communication channel implementation for checkin_handler
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_recent_checkins, is_user_checkins_enabled)`
    - `checkins.checkin_service (checkin_display_date, get_checkin_start_status, get_recent_checkin_summary)`
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `communication.message_processing.conversation_flow_manager (conversation_manager)`
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/create_menu_handler.py`
- **Purpose**: Communication channel implementation for create_menu_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.command_handlers.base_handler, communication.command_handlers.shared_types, core.error_handling

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/handler_registry.py`
- **Purpose**: Communication channel implementation for handler_registry
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `importlib`
- **Used by**:
  - `communication/command_handlers/interaction_handlers.py`

**Dependency Changes**:
- Added: communication.command_handlers.base_handler, core.error_handling, core.logger
- Removed: communication/command_handlers/interaction_handlers.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/health_handler.py`
- **Purpose**: Communication channel implementation for health_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `core.config (is_google_health_enabled)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `integrations.google_health.user_settings (delete_health_integration, enable_health_integration, format_status_text, get_connect_authorization_url, get_connect_readiness, get_health_integration_status, pause_health_integration, run_connect_flow_async, sync_health_integration)`
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.command_handlers.base_handler, communication.command_handlers.shared_types, core.config, core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/interaction_handlers.py`
- **Purpose**: Communication channel implementation for interaction_handlers
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (get_recent_checkins, is_user_checkins_enabled)`
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.handler_registry (get_handler_for_intent, get_loaded_handlers)` (NEW)
    - `communication.command_handlers.notebook_handler (NotebookHandler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `communication.command_handlers.task_handler (TaskManagementHandler)`
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.user_identity (user_display_label)` (NEW)
    - `tasks (load_active_tasks)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/ui/helpers.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/structured_command_dispatcher.py`

**Dependency Changes**:
- Added: communication.command_handlers.handler_registry, communication.command_handlers.notebook_handler, core, core.error_handling, core.logger, core.user_identity, tasks
- Removed: communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/ui/helpers.py, communication/message_processing/command_parser.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/interaction_manager.py, communication/message_processing/structured_command_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/natural_language_handler.py`
- **Purpose**: Communication channel implementation for natural_language_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (apply_natural_language_defaults_update, format_natural_language_defaults_message, get_natural_language_defaults)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.command_handlers.base_handler, communication.command_handlers.shared_types, core.error_handling, core.logger, core.natural_language_defaults

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/notebook_handler.py`
- **Purpose**: Communication channel implementation for notebook_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, PaginationAction, ParsedCommand)`
    - `communication.message_processing.conversation_flow_manager (conversation_manager)`
    - `communication.message_processing.flows.flow_constants (ENTRY_EDIT_SUGGESTIONS, JOURNAL_BODY_SUGGESTIONS, LIST_ITEMS_SUGGESTIONS, NOTEBOOK_BODY_SUGGESTIONS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (display_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.pagination (PageRequest, paginate_items)` (NEW)
    - `core.tags (parse_tags_from_text)` (NEW)
    - `core.time_format_constants (DATE_DISPLAY_MONTH_DAY)` (NEW)
    - `core.time_utilities (format_timestamp, now_datetime_full, parse_timestamp_full)` (NEW)
    - `notebook.notebook_schemas (Entry)`
    - `notebook.notebook_service (AMBIGUOUS_ENTRY_REFERENCE, INVALID_ENTRY_TITLE, INVALID_LIST_ITEM_INDEX, INVALID_LIST_TARGET, MISSING_ENTRY_REFERENCE, add_entry_tags, add_item_to_list, append_entry_body, archive_notebook_entry, create_journal_from_command, create_list_from_command, create_note_from_command, create_quick_note_from_command, delete_list_item, list_archived_entries, list_entries_by_tag, list_inbox_entries, list_pinned_entries, list_recent_entries, pin_notebook_entry, remove_entry_tags, replace_entry_body, resolve_notebook_entry, search_entries_for_display, set_list_item_done)` (NEW)
    - `notebook.notebook_validation (MAX_TITLE_LENGTH)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/interaction_handlers.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_constants, core.error_handling, core.ids, core.logger, core.pagination, core.tags, core.time_format_constants, core.time_utilities, notebook.notebook_service, notebook.notebook_validation
- Removed: collections.abc, communication/command_handlers/interaction_handlers.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/profile_handler.py`
- **Purpose**: Communication channel implementation for profile_handler
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (get_recent_checkins)`
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `tasks` (NEW)
    - `user.profile_service (apply_profile_updates, load_profile_sections)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, tasks, user.profile_service

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/schedule_handler.py`
- **Purpose**: Communication channel implementation for schedule_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.base_handler (InteractionHandler)`
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)`
    - `core (get_user_categories)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (get_schedule_time_periods, set_schedule_periods)` (NEW)
  - **Standard Library**:
    - `re`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.schedule_runtime

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/shared_types.py`
- **Purpose**: Communication channel implementation for shared_types
- **Dependencies**:
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/account_handler.py`
  - `communication/command_handlers/analytics_handler.py`
  - `communication/command_handlers/base_handler.py`
  - `communication/command_handlers/checkin_analytics_handler.py`
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/create_menu_handler.py`
  - `communication/command_handlers/health_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/command_handlers/natural_language_handler.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/profile_handler.py`
  - `communication/command_handlers/schedule_handler.py`
  - `communication/command_handlers/task_analytics_handler.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/command_handlers/trend_analytics_handler.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/onboarding/account_flow_handler.py`
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/communication_channels/discord/ui/helpers.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/action_request_adapter.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/help_responses.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/parsing_shortcuts.py`
  - `communication/message_processing/prefix_command_processor.py`
  - `communication/message_processing/response_enhancer.py`
  - `communication/message_processing/structured_command_dispatcher.py`
  - `communication/message_processing/user_suggestions.py`

**Dependency Changes**:
- Removed: communication/command_handlers/account_handler.py, communication/command_handlers/analytics_handler.py, communication/command_handlers/base_handler.py, communication/command_handlers/checkin_analytics_handler.py, communication/command_handlers/checkin_handler.py, communication/command_handlers/create_menu_handler.py, communication/command_handlers/health_handler.py, communication/command_handlers/interaction_handlers.py, communication/command_handlers/natural_language_handler.py, communication/command_handlers/notebook_handler.py, communication/command_handlers/profile_handler.py, communication/command_handlers/schedule_handler.py, communication/command_handlers/task_analytics_handler.py, communication/command_handlers/task_handler.py, communication/command_handlers/trend_analytics_handler.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/onboarding/account_flow_handler.py, communication/communication_channels/discord/ui/create_item_ui.py, communication/communication_channels/discord/ui/helpers.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/message_processing/action_plan_executor.py, communication/message_processing/action_request_adapter.py, communication/message_processing/command_parser.py, communication/message_processing/email_reply_routing.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/help_responses.py, communication/message_processing/interaction_manager.py, communication/message_processing/parsing_shortcuts.py, communication/message_processing/prefix_command_processor.py, communication/message_processing/response_enhancer.py, communication/message_processing/structured_command_dispatcher.py, communication/message_processing/user_suggestions.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/task_analytics_handler.py`
- **Purpose**: Communication channel implementation for task_analytics_handler
- **Dependencies**:
  - **Local**:
    - `checkins (checkin_analytics)` (NEW)
    - `communication.command_handlers.analytics_formatting (AnalyticsFormattingMixin)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `core (error_handling)` (NEW)
    - `tasks` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: checkins, communication.command_handlers.analytics_formatting, communication.command_handlers.shared_types, core, tasks

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/task_handler.py`
- **Purpose**: Communication channel implementation for task_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (PaginationAction)` (NEW)
    - `communication.message_processing.flows.flow_constants (TASK_DUE_DATE_SUGGESTIONS, TASK_PRIORITY_SUGGESTIONS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.pagination (PageRequest, paginate_items)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
    - `tasks (task_service)` (NEW)
    - `tasks.task_breakdown (add_task_subtasks, suggest_breakdown)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time, runtime_task_recurrence_interval, runtime_task_recurrence_pattern)` (NEW)
    - `tasks.task_occurrence_skip (skip_task_occurrence)` (NEW)
    - `tasks.task_reference (is_pronoun_task_identifier, resolve_lookup_identifier)` (NEW)
    - `tasks.task_reminder_snooze (normalize_snooze_option, snooze_task_reminder, tonight_snooze_label)` (NEW)
  - **Standard Library**:
    - `datetime`
    - `importlib`
    - `re`
    - `typing (Any)`
  - **Third-party**:
    - `base_handler (InteractionHandler, InteractionResponse, ParsedCommand)`
    - `task_analytics_handler (TaskAnalyticsHandler)`
- **Used by**:
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/parsing_shortcuts.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.message_processing.flows.flow_constants, core.error_handling, core.logger, core.pagination, core.time_utilities, tasks, tasks.task_breakdown, tasks.task_data_handlers, tasks.task_occurrence_skip, tasks.task_reference, tasks.task_reminder_snooze
- Removed: communication/command_handlers/interaction_handlers.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/message_processing/email_reply_routing.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/parsing_shortcuts.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/command_handlers/trend_analytics_handler.py`
- **Purpose**: Communication channel implementation for trend_analytics_handler
- **Dependencies**:
  - **Local**:
    - `checkins (checkin_analytics)` (NEW)
    - `communication.command_handlers.analytics_formatting (AnalyticsFormattingMixin)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `core (error_handling)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: checkins, communication.command_handlers.analytics_formatting, communication.command_handlers.shared_types, core

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/base/base_channel.py`
- **Purpose**: Abstract base class for communication channels
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, get_logger)` (NEW)
  - **Standard Library**:
    - `abc (ABC, abstractmethod)`
    - `dataclasses (dataclass)`
    - `enum (Enum)`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/discord/events/connection_health.py`
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/events/protocol.py`
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/sms/bot.py`
  - `communication/communication_channels/website/bot.py`
  - `communication/communication_channels/whatsapp/bot.py`
  - `communication/core/channel_monitor.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/core/factory.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: communication/communication_channels/discord/bot.py, communication/communication_channels/discord/events/connection_health.py, communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/events/protocol.py, communication/communication_channels/email/bot.py, communication/communication_channels/sms/bot.py, communication/communication_channels/website/bot.py, communication/communication_channels/whatsapp/bot.py, communication/core/channel_monitor.py, communication/core/channel_orchestrator.py, communication/core/factory.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/base/command_registry.py`
- **Purpose**: Communication channel implementation for command_registry
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `abc (ABC, abstractmethod)`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass)`
  - **Third-party**:
    - `discord (app_commands)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/base/message_formatter.py`
- **Purpose**: Communication channel implementation for message_formatter
- **Dependencies**:
  - **Local**:
    - `core.error_handling (DataError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `abc (ABC, abstractmethod)`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/base/rich_formatter.py`
- **Purpose**: Communication channel implementation for rich_formatter
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `abc (ABC, abstractmethod)`
    - `typing (Any)`
  - **Third-party**:
    - `discord`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/api_client.py`
- **Purpose**: Communication channel implementation for api_client
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `dataclasses (dataclass)`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `discord`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/bot.py`
- **Purpose**: Communication channel implementation for bot
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)`
    - `communication.communication_channels.discord.events.command_registration (register_discord_commands)` (NEW)
    - `communication.communication_channels.discord.events.connection_health (DiscordConnectionHealthMixin)` (NEW)
    - `communication.communication_channels.discord.events.interaction_router (handle_discord_interaction)` (NEW)
    - `communication.communication_channels.discord.events.lifecycle (handle_disconnect, handle_error, handle_guild_join, run_on_ready_internal)` (NEW)
    - `communication.communication_channels.discord.events.message_handler (handle_discord_message)` (NEW)
    - `communication.communication_channels.discord.events.message_reactions (handle_message_reaction)` (NEW)
    - `communication.communication_channels.discord.events.status (DiscordConnectionStatus)` (NEW)
    - `communication.communication_channels.discord.ui.rich_delivery (DiscordRichDeliveryMixin)` (NEW)
    - `communication.communication_channels.discord.webhooks.tunnel (DiscordWebhookTunnelMixin)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.config (DISCORD_APPLICATION_ID, DISCORD_BOT_TOKEN)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `concurrent.futures`
    - `contextlib`
    - `gc`
    - `queue`
    - `threading`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `aiohttp`
    - `discord (app_commands, discord)`
    - `discord.ext (commands)`
- **Used by**:
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/communication_channels/discord/ui/helpers.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.events.command_registration, communication.communication_channels.discord.events.connection_health, communication.communication_channels.discord.events.interaction_router, communication.communication_channels.discord.events.lifecycle, communication.communication_channels.discord.events.message_handler, communication.communication_channels.discord.events.message_reactions, communication.communication_channels.discord.events.status, communication.communication_channels.discord.ui.rich_delivery, communication.communication_channels.discord.webhooks.tunnel, communication.core.message_send_result, core, core.config, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/ui/create_item_ui.py, communication/communication_channels/discord/ui/helpers.py, communication/communication_channels/discord/ui/task_list_ui.py, concurrent.futures, discord.ext

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/command_registration.py`
- **Purpose**: Communication channel implementation for command_registration
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord (bot)` (NEW)
    - `communication.communication_channels.discord.events.protocol (DiscordHandlerHost)` (NEW)
    - `communication.communication_channels.discord.onboarding.welcome_handler (get_welcome_message_view)` (NEW)
    - `communication.message_processing.interaction_manager (get_interaction_manager, handle_user_message)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `contextlib`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord, communication.communication_channels.discord.events.protocol, communication.communication_channels.discord.onboarding.welcome_handler, communication.message_processing.interaction_manager, core.error_handling
- Removed: communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/connection_health.py`
- **Purpose**: Communication channel implementation for connection_health
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (ChannelStatus)` (NEW)
    - `communication.communication_channels.discord (bot)` (NEW)
    - `communication.communication_channels.discord.events.status (DiscordConnectionStatus)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `collections.abc (Callable)`
    - `socket`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `dns.resolver`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.discord, communication.communication_channels.discord.events.status, core.error_handling, core.logger
- Removed: collections.abc, communication/communication_channels/discord/bot.py, dns.resolver

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/interaction_router.py`
- **Purpose**: Communication channel implementation for interaction_router
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.interaction_handlers (get_interaction_handler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `communication.communication_channels.discord.events.protocol (DiscordHandlerHost)` (NEW)
    - `communication.communication_channels.discord.onboarding.account_flow_handler (start_account_creation_flow, start_account_linking_flow)` (NEW)
    - `communication.communication_channels.discord.onboarding.welcome_handler (get_welcome_message, get_welcome_message_view, has_been_welcomed, mark_as_welcomed)` (NEW)
    - `communication.communication_channels.discord.ui.create_item_ui (handle_create_hub_modal_submit)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.command_handlers.interaction_handlers, communication.command_handlers.shared_types, communication.communication_channels.discord.events.protocol, communication.communication_channels.discord.onboarding.account_flow_handler, communication.communication_channels.discord.onboarding.welcome_handler, communication.communication_channels.discord.ui.create_item_ui, communication.message_processing.interaction_manager, core, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/lifecycle.py`
- **Purpose**: Communication channel implementation for lifecycle
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (ChannelStatus)` (NEW)
    - `communication.communication_channels.discord.events.protocol (DiscordHandlerHost)` (NEW)
    - `communication.communication_channels.discord.events.status (DiscordConnectionStatus)` (NEW)
    - `communication.communication_channels.discord.ui.task_reminder_view (restore_task_reminder_views)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.discord.events.protocol, communication.communication_channels.discord.events.status, communication.communication_channels.discord.ui.task_reminder_view, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/message_handler.py`
- **Purpose**: Communication channel implementation for message_handler
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.events.protocol (DiscordHandlerHost)` (NEW)
    - `communication.communication_channels.discord.onboarding.welcome_handler (get_welcome_message, get_welcome_message_view, has_been_welcomed, mark_as_welcomed)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_data, get_user_id_by_identifier, save_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.events.protocol, communication.communication_channels.discord.onboarding.welcome_handler, communication.message_processing.interaction_manager, core, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/message_reactions.py`
- **Purpose**: Communication channel implementation for message_reactions
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.events.protocol (DiscordHandlerHost)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `messages.message_reactions (apply_message_reaction)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Awaitable, Callable)`
    - `typing (Any, cast)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.events.protocol, core, core.error_handling, core.logger, messages.message_reactions
- Removed: collections.abc, communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/protocol.py`
- **Purpose**: Communication channel implementation for protocol
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (ChannelStatus)` (NEW)
    - `communication.communication_channels.discord.events.status (DiscordConnectionStatus)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Protocol)`
  - **Third-party**:
    - `discord`
    - `discord.ext (commands)`
- **Used by**:
  - `communication/communication_channels/discord/events/command_registration.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/events/message_handler.py`
  - `communication/communication_channels/discord/events/message_reactions.py`

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.discord.events.status
- Removed: communication/communication_channels/discord/events/command_registration.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/events/message_handler.py, communication/communication_channels/discord/events/message_reactions.py, discord.ext

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/events/status.py`
- **Purpose**: Communication channel implementation for status
- **Dependencies**:
  - **Standard Library**:
    - `enum`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/discord/events/connection_health.py`
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/events/protocol.py`

**Dependency Changes**:
- Removed: communication/communication_channels/discord/bot.py, communication/communication_channels/discord/events/connection_health.py, communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/events/protocol.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/interaction_views.py`
- **Purpose**: Communication channel implementation for interaction_views
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.ui.checkin_view (get_checkin_view)` (NEW)
    - `communication.communication_channels.discord.ui.create_item_ui (get_create_hub_view)` (NEW)
    - `communication.communication_channels.discord.ui.task_list_ui (get_task_list_view)` (NEW)
    - `communication.communication_channels.discord.ui.task_reminder_view (get_task_reminder_view, get_task_simplify_view, get_task_snooze_choice_view)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.communication_channels.discord.ui.checkin_view, communication.communication_channels.discord.ui.create_item_ui, communication.communication_channels.discord.ui.task_list_ui, communication.communication_channels.discord.ui.task_reminder_view, core.error_handling

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/onboarding/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/onboarding/account_flow_handler.py`
- **Purpose**: Communication channel implementation for account_flow_handler
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.account_handler (AccountManagementHandler)` (NEW)
    - `communication.command_handlers.shared_types (ParsedCommand)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `storage.user_data_presets (TIMEZONE_OPTIONS)` (NEW)
  - **Standard Library**:
    - `contextlib`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/events/interaction_router.py`

**Dependency Changes**:
- Added: communication.command_handlers.account_handler, communication.command_handlers.shared_types, core.error_handling, core.logger, storage.user_data_presets
- Removed: communication/communication_channels/discord/events/interaction_router.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/onboarding/welcome_handler.py`
- **Purpose**: Communication channel implementation for welcome_handler
- **Dependencies**:
  - **Local**:
    - `communication.core.welcome_manager (clear_welcomed_status, get_returning_discord_user_id, get_welcome_message, has_been_welcomed, mark_as_welcomed)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `typing (TYPE_CHECKING)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/events/command_registration.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/events/message_handler.py`
  - `communication/communication_channels/discord/webhooks/handler.py`

**Dependency Changes**:
- Added: communication.core.welcome_manager, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/events/command_registration.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/events/message_handler.py, communication/communication_channels/discord/webhooks/handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/checkin_view.py`
- **Purpose**: Communication channel implementation for checkin_view
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `typing (Optional)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/interaction_views.py`

**Dependency Changes**:
- Added: communication.message_processing.interaction_manager, core, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/interaction_views.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/create_item_ui.py`
- **Purpose**: Communication channel implementation for create_item_ui
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.communication_channels.discord.bot (DiscordBot)` (NEW)
    - `communication.communication_channels.discord.ui.helpers (deliver_handler_response, internal_user_id, run_discord_handler_intent)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.tags (parse_tags_from_text)` (NEW)
    - `tasks.task_templates (template_form_defaults)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, TYPE_CHECKING)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/interaction_views.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.communication_channels.discord.bot, communication.communication_channels.discord.ui.helpers, core.error_handling, core.logger, core.tags, tasks.task_templates
- Removed: communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/interaction_views.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/helpers.py`
- **Purpose**: Communication channel implementation for helpers
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.interaction_handlers (get_interaction_handler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `communication.communication_channels.discord.bot (DiscordBot)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, TYPE_CHECKING)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`

**Dependency Changes**:
- Added: communication.command_handlers.interaction_handlers, communication.command_handlers.shared_types, communication.communication_channels.discord.bot, core, core.error_handling
- Removed: communication/communication_channels/discord/ui/create_item_ui.py, communication/communication_channels/discord/ui/task_list_ui.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/rich_delivery.py`
- **Purpose**: Communication channel implementation for rich_delivery
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.interaction_view_factory (create_interaction_view)` (NEW)
    - `communication.message_processing.flows.flow_constants (FLOW_CONTROL_SKIP_LABELS, FLOW_UNDO_BUTTON_PREFIX)` (NEW)
    - `core (get_user_data, get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Awaitable)`
    - `typing (Any, cast)`
    - `uuid (uuid4)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.interaction_view_factory, communication.message_processing.flows.flow_constants, core, core.error_handling, core.logger
- Removed: collections.abc, communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/task_list_ui.py`
- **Purpose**: Communication channel implementation for task_list_ui
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.communication_channels.discord.bot (DiscordBot)` (NEW)
    - `communication.communication_channels.discord.ui.helpers (deliver_handler_response, internal_user_id, run_discord_handler_intent)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `communication.message_processing.flows.flow_constants (TASK_DUE_DATE_SUGGESTIONS, TASK_PRIORITY_SUGGESTIONS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `tasks (get_task_by_id, task_service)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `typing (Any, TYPE_CHECKING)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/interaction_views.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.communication_channels.discord.bot, communication.communication_channels.discord.ui.helpers, communication.message_processing.conversation_flow_manager, communication.message_processing.flows.flow_constants, core.error_handling, core.logger, tasks, tasks.task_data_handlers
- Removed: communication/communication_channels/discord/interaction_views.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/ui/task_reminder_view.py`
- **Purpose**: Communication channel implementation for task_reminder_view
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.task_handler (PENDING_SIMPLIFY)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (display_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `tasks.task_breakdown (add_task_subtasks, next_open_step_id)` (NEW)
    - `tasks.task_data_handlers (load_active_tasks, load_completed_tasks)` (NEW)
    - `tasks.task_reminder_snooze (tonight_snooze_label)` (NEW)
  - **Standard Library**:
    - `typing (Optional)`
  - **Third-party**:
    - `discord`
- **Used by**:
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/interaction_views.py`

**Dependency Changes**:
- Added: communication.command_handlers.task_handler, communication.message_processing.interaction_manager, core, core.error_handling, core.ids, core.logger, core.user_management, tasks.task_breakdown, tasks.task_data_handlers, tasks.task_reminder_snooze
- Removed: communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/interaction_views.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/webhooks/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/webhooks/handler.py`
- **Purpose**: Communication channel implementation for handler
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.onboarding.welcome_handler (get_welcome_message, get_welcome_message_view)` (NEW)
    - `communication.core.welcome_manager (clear_welcomed_status, get_returning_discord_user_id, has_been_welcomed, mark_as_welcomed)` (NEW)
    - `core (update_user_account)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (_is_testing_environment, get_component_logger)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `concurrent.futures (Future)`
    - `json`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/webhooks/server.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.onboarding.welcome_handler, communication.core.welcome_manager, core, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/webhooks/server.py, concurrent.futures

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/webhooks/server.py`
- **Purpose**: Communication channel implementation for server
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.webhooks.handler (handle_webhook_event, parse_webhook_event)` (NEW)
    - `core.config (DISCORD_PUBLIC_KEY)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `http.server (BaseHTTPRequestHandler, HTTPServer)`
    - `json`
    - `threading`
  - **Third-party**:
    - `nacl.exceptions (BadSignatureError)`
    - `nacl.signing (VerifyKey)`
- **Used by**:
  - `communication/communication_channels/discord/webhooks/tunnel.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.webhooks.handler, core.config, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/webhooks/tunnel.py, http.server, nacl.exceptions, nacl.signing

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/discord/webhooks/tunnel.py`
- **Purpose**: Communication channel implementation for tunnel
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.discord.webhooks.server (WebhookServer)` (NEW)
    - `core.config (DISCORD_AUTO_NGROK, DISCORD_WEBHOOK_PORT)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `os`
    - `shutil`
    - `subprocess`
    - `threading`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `psutil`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.discord.webhooks.server, core.config, core.error_handling, core.logger
- Removed: communication/communication_channels/discord/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/email/bot.py`
- **Purpose**: Communication channel implementation for bot
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)`
    - `communication.communication_channels.email.quote_strip (html_to_plain_text)` (NEW)
    - `communication.communication_channels.email.reply_context (normalize_message_id, record_outbound_email)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.config (EMAIL_IMAP_SERVER, EMAIL_SMTP_PASSWORD, EMAIL_SMTP_SERVER, EMAIL_SMTP_USERNAME)` (NEW)
    - `core.error_handling (ConfigurationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `contextlib`
    - `email.header (decode_header, make_header)`
    - `email.message (EmailMessage)`
    - `email.mime.text (MIMEText)`
    - `email.parser (BytesParser)`
    - `email.policy (default)`
    - `email.utils (make_msgid, parseaddr)`
    - `imaplib`
    - `smtplib`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`

**Dependency Changes**:
- Added: communication.communication_channels.email.quote_strip, communication.communication_channels.email.reply_context, communication.core.message_send_result, core, core.channel_access, core.config, core.error_handling, core.logger
- Removed: communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py, email.header, email.message, email.mime.text, email.parser, email.policy, email.utils

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/email/inbound_processor.py`
- **Purpose**: Communication channel implementation for inbound_processor
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.email.quote_strip (strip_quoted_reply)` (NEW)
    - `communication.communication_channels.email.reply_context (find_reply_context, inbound_already_handled, mark_inbound_handled)` (NEW)
    - `communication.message_processing.email_reply_routing (route_checkin_reply, route_task_reply)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_data, get_user_id_by_identifier)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.config (EMAIL_SMTP_USERNAME)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `collections.abc (Callable)`
    - `re`
    - `threading`
    - `typing (Any)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`

**Dependency Changes**:
- Added: communication.communication_channels.email.quote_strip, communication.communication_channels.email.reply_context, communication.message_processing.email_reply_routing, communication.message_processing.interaction_manager, core, core.channel_access, core.config, core.error_handling, core.logger
- Removed: collections.abc, communication/core/channel_orchestrator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/email/quote_strip.py`
- **Purpose**: Communication channel implementation for quote_strip
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
- **Used by**:
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/email/reply_context.py`
- **Purpose**: Communication channel implementation for reply_context
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data, update_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `pathlib (Path)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.time_utilities
- Removed: communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/interaction_view_factory.py`
- **Purpose**: Communication channel implementation for interaction_view_factory
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `importlib`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/ui/rich_delivery.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/communication_channels/discord/ui/rich_delivery.py, communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/sms/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/sms/bot.py`
- **Purpose**: Communication channel implementation for bot
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)` (NEW)
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `communication.communication_channels.sms.server (SmsWebhookServer)` (NEW)
    - `communication.communication_channels.sms.twilio_transport (TwilioTransport)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.config (SMS_SIMULATION_ENABLED, SMS_TWILIO_ENABLED, SMS_WEBHOOK_PORT)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.sms.phone, communication.communication_channels.sms.server, communication.communication_channels.sms.twilio_transport, communication.message_processing.interaction_manager, core, core.config, core.error_handling, core.user_management

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/sms/phone.py`
- **Purpose**: Communication channel implementation for phone
- **Dependencies**:
  - **Standard Library**:
    - `re`
- **Used by**:
  - `communication/communication_channels/sms/bot.py`
  - `communication/communication_channels/sms/twilio_transport.py`
  - `communication/communication_channels/whatsapp/transport.py`
  - `communication/delivery/recipient_resolver.py`
  - `core/sms_enrollment.py`
  - `core/whatsapp_enrollment.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/widgets/channel_selection_widget.py`

**Dependency Changes**:
- Removed: communication/communication_channels/sms/bot.py, communication/communication_channels/sms/twilio_transport.py, communication/communication_channels/whatsapp/transport.py, communication/delivery/recipient_resolver.py, core/sms_enrollment.py, core/whatsapp_enrollment.py, ui/dialogs/channel_management_dialog.py, ui/widgets/channel_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/sms/server.py`
- **Purpose**: Communication channel implementation for server
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `http.server (BaseHTTPRequestHandler, ThreadingHTTPServer)`
    - `threading`
    - `urllib.parse (parse_qsl)`
- **Used by**:
  - `communication/communication_channels/sms/bot.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: communication/communication_channels/sms/bot.py, http.server, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/sms/twilio_transport.py`
- **Purpose**: Communication channel implementation for twilio_transport
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `communication.message_processing.phone_reply_routing (route_phone_reply)` (NEW)
    - `core (config)` (NEW)
    - `core.error_handling (ConfigurationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.sms_enrollment (sms_user_for_phone)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
  - **Standard Library**:
    - `re`
    - `threading`
    - `urllib.parse (urlsplit)`
  - **Third-party**:
    - `twilio.base.exceptions (TwilioRestException)`
    - `twilio.http.http_client (TwilioHttpClient)`
    - `twilio.request_validator (RequestValidator)`
    - `twilio.rest (Client)`
- **Used by**:
  - `communication/communication_channels/sms/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, communication.message_processing.phone_reply_routing, core, core.error_handling, core.logger, core.sms_enrollment, storage.sms_state
- Removed: communication/communication_channels/sms/bot.py, twilio.base.exceptions, twilio.http.http_client, twilio.request_validator, twilio.rest, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/website/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/website/bot.py`
- **Purpose**: Communication channel implementation for bot
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)` (NEW)
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.website.inbox, core.error_handling

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/website/inbox.py`
- **Purpose**: Communication channel implementation for inbox
- **Dependencies**:
  - **Local**:
    - `core.config (ensure_user_directory, get_user_file_path)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, update_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.response_tracking (conversation_memory_enabled, get_recent_chat_interactions)` (NEW)
    - `core.time_utilities (now_timestamp_full, timestamp_sort_key_from_dict)` (NEW)
    - `core.user_lifecycle (is_user_deleted, user_lifecycle_lock)` (NEW)
    - `messages.message_data_manager (get_recent_messages)` (NEW)
  - **Standard Library**:
    - `os`
    - `secrets`
- **Used by**:
  - `communication/communication_channels/website/bot.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/message_dispatcher.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/web_chat.py`
  - `core/web_privacy.py`
  - `integrations/google_health/notifications.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.response_tracking, core.time_utilities, core.user_lifecycle, messages.message_data_manager
- Removed: communication/communication_channels/website/bot.py, communication/core/channel_orchestrator.py, communication/delivery/message_dispatcher.py, communication/message_processing/interaction_manager.py, communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py, core/web_chat.py, core/web_privacy.py, integrations/google_health/notifications.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/whatsapp/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/whatsapp/bot.py`
- **Purpose**: Communication channel implementation for bot
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus, ChannelType)` (NEW)
    - `communication.communication_channels.whatsapp.server (WhatsAppWebhookServer)` (NEW)
    - `communication.communication_channels.whatsapp.transport (MetaTransport)` (NEW)
    - `core.config (WHATSAPP_WEBHOOK_PORT)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.communication_channels.base.base_channel, communication.communication_channels.whatsapp.server, communication.communication_channels.whatsapp.transport, core.config, core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/whatsapp/server.py`
- **Purpose**: Communication channel implementation for server
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `hmac`
    - `http.server (BaseHTTPRequestHandler, ThreadingHTTPServer)`
    - `threading`
    - `urllib.parse (parse_qs, urlsplit)`
- **Used by**:
  - `communication/communication_channels/whatsapp/bot.py`

**Dependency Changes**:
- Added: core, core.error_handling
- Removed: communication/communication_channels/whatsapp/bot.py, http.server, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/communication_channels/whatsapp/transport.py`
- **Purpose**: Communication channel implementation for transport
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `communication.message_processing.phone_reply_routing (route_phone_reply)` (NEW)
    - `core (config)` (NEW)
    - `core.error_handling (CommunicationError, ConfigurationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full)` (NEW)
    - `core.whatsapp_enrollment (whatsapp_available, whatsapp_user_for_phone)` (NEW)
    - `storage.whatsapp_state (WhatsAppState)` (NEW)
  - **Standard Library**:
    - `hashlib`
    - `hmac`
    - `json`
    - `re`
    - `secrets`
    - `threading`
    - `typing (Any)`
  - **Third-party**:
    - `requests`
- **Used by**:
  - `communication/communication_channels/whatsapp/bot.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, communication.message_processing.phone_reply_routing, core, core.error_handling, core.logger, core.time_utilities, core.whatsapp_enrollment, storage.whatsapp_state
- Removed: communication/communication_channels/whatsapp/bot.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Standard Library**:
    - `importlib.util`
    - `sys`
  - **Third-party**:
    - `channel_monitor (ChannelMonitor)`
    - `factory (ChannelFactory)`
    - `retry_manager (QueuedMessage, RetryManager)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: importlib.util

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/channel_monitor.py`
- **Purpose**: Communication channel implementation for channel_monitor
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel)`
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full)` (NEW)
  - **Standard Library**:
    - `threading`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities
- Removed: communication/core/channel_orchestrator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/channel_orchestrator.py`
- **Purpose**: Communication channel implementation for channel_orchestrator
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig, ChannelStatus)`
    - `communication.communication_channels.email.inbound_processor (EmailInboundProcessor)` (NEW)
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `communication.core.channel_monitor (ChannelMonitor)`
    - `communication.core.factory (ChannelFactory)`
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED, MessageSendResult)` (NEW)
    - `communication.core.retry_manager (RetryManager)`
    - `communication.delivery.message_dispatcher (PredefinedMessageDispatcher)` (NEW)
    - `communication.delivery.recipient_resolver (RecipientResolver)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)`
    - `communication.reminders.checkin_prompt_dispatcher (CheckinPromptDispatcher)` (NEW)
    - `communication.reminders.reminder_dispatcher (TASK_REMINDER_CATEGORY, TaskReminderDispatcher)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.channel_access (delivery_channel_allowed)` (NEW)
    - `core.config (AI_PERSONALIZED_MESSAGE_TIMEOUT, DISCORD_BOT_TOKEN, EMAIL_SMTP_SERVER, SMS_SIMULATION_ENABLED, SMS_TWILIO_ENABLED, WHATSAPP_ENABLED, get_available_channels)` (NEW)
    - `core.error_handling (handle_communication_error, handle_errors, handle_network_error)` (NEW)
    - `core.logger (force_restart_logging, get_component_logger)` (NEW)
    - `core.message_pressure (scheduled_message_pressure_prefix, user_quiet_mode_is_active)` (NEW)
    - `core.network_probe (wait_for_network)` (NEW)
    - `core.schedule_runtime (get_current_time_periods_with_validation)` (NEW)
    - `messages.message_data_manager (get_personalized_message_source, is_ai_generated_message_category, is_personalized_message_category_available, store_sent_message)`
    - `messages.message_reactions (personalized_reaction_instructions, text_is_retired)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `contextlib`
    - `threading`
    - `time`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `communication/command_handlers/account_handler.py`
  - `core/service.py`
  - `integrations/google_health/notifications.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, communication.communication_channels.email.inbound_processor, communication.communication_channels.website.inbox, communication.core.message_send_result, communication.delivery.message_dispatcher, communication.delivery.recipient_resolver, communication.reminders.checkin_prompt_dispatcher, communication.reminders.reminder_dispatcher, core, core.channel_access, core.config, core.error_handling, core.logger, core.message_pressure, core.network_probe, core.schedule_runtime, messages.message_reactions
- Removed: communication/command_handlers/account_handler.py, core/service.py, integrations/google_health/notifications.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/factory.py`
- **Purpose**: Communication channel implementation for factory
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.base.base_channel (BaseChannel, ChannelConfig)`
    - `core.config` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `importlib`
- **Used by**:
  - `communication/core/channel_orchestrator.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger
- Removed: communication/core/channel_orchestrator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/message_send_result.py`
- **Purpose**: Communication channel implementation for message_send_result
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
- **Used by**:
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/email/bot.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/message_dispatcher.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `integrations/google_health/notifications.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/communication_channels/discord/bot.py, communication/communication_channels/email/bot.py, communication/core/channel_orchestrator.py, communication/delivery/message_dispatcher.py, communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py, integrations/google_health/notifications.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/retry_manager.py`
- **Purpose**: Communication channel implementation for retry_manager
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `datetime`
    - `queue`
    - `threading`
    - `time`
- **Used by**:
  - `communication/core/channel_orchestrator.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities
- Removed: communication/core/channel_orchestrator.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/core/welcome_manager.py`
- **Purpose**: Communication channel implementation for welcome_manager
- **Dependencies**:
  - **Local**:
    - `core (get_user_id_by_identifier)` (NEW)
    - `core.config (BASE_DATA_DIR)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full, now_timestamp_utc_iso)` (NEW)
    - `storage.runtime_state_storage (get_runtime_state_path, load_runtime_state_json, save_runtime_state_json)`
    - `storage.user_data_read (get_user_data)` (NEW)
  - **Standard Library**:
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/onboarding/welcome_handler.py`
  - `communication/communication_channels/discord/webhooks/handler.py`

**Dependency Changes**:
- Added: core, core.config, core.error_handling, core.logger, core.time_utilities, storage.user_data_read
- Removed: communication/communication_channels/discord/onboarding/welcome_handler.py, communication/communication_channels/discord/webhooks/handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/delivery/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `communication.delivery.message_dispatcher (PredefinedMessageDispatcher)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.delivery.message_dispatcher

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/delivery/message_dispatcher.py`
- **Purpose**: Communication channel implementation for message_dispatcher
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (get_current_day_names, get_current_time_periods_with_validation)` (NEW)
    - `messages.message_data_manager (get_recent_messages, load_user_messages, store_sent_message)`
    - `messages.message_reactions (exclude_retired_messages)` (NEW)
    - `messages.message_service (message_schedule_matches_current_window)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `random`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/__init__.py`

**Dependency Changes**:
- Added: communication.communication_channels.website.inbox, communication.core.message_send_result, core.error_handling, core.logger, core.schedule_runtime, messages.message_reactions, messages.message_service
- Removed: communication/core/channel_orchestrator.py, communication/delivery/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/delivery/recipient_resolver.py`
- **Purpose**: Communication channel implementation for recipient_resolver
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `integrations/google_health/notifications.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, core, core.error_handling, core.logger
- Removed: communication/core/channel_orchestrator.py, integrations/google_health/notifications.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Third-party**:
    - `interaction_manager (CommandDefinition, InteractionManager, get_interaction_manager, handle_user_message)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/action_plan_executor.py`
- **Purpose**: Communication channel implementation for action_plan_executor
- **Dependencies**:
  - **Local**:
    - `ai.chat.action_planner (get_action_planner)` (NEW)
    - `ai.fallback.conversational (is_simple_greeting, reply_cites_checkin_statistics)` (NEW)
    - `ai.prompts.action_catalog (AIActionPlan, AIActionRequest)` (NEW)
    - `ai.usage_policy (AIUsageFeature, is_ai_usage_allowed)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.message_processing.response_enhancer (_should_skip_ai_enhancement, generate_result_text)` (NEW)
    - `communication.message_processing.structured_command_dispatcher (dispatch_structured_command)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `importlib (import_module)`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: ai.chat.action_planner, ai.fallback.conversational, ai.prompts.action_catalog, ai.usage_policy, communication.command_handlers.shared_types, communication.message_processing.response_enhancer, communication.message_processing.structured_command_dispatcher, core.error_handling, core.logger
- Removed: communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/action_request_adapter.py`
- **Purpose**: Communication channel implementation for action_request_adapter
- **Dependencies**:
  - **Local**:
    - `ai.prompts.action_catalog (AIActionRequest)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `communication.message_processing.command_parser (ParsingResult)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: ai.prompts.action_catalog, communication.command_handlers.shared_types, communication.message_processing.command_parser, core.error_handling

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/command_parser.py`
- **Purpose**: Communication channel implementation for command_parser
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `communication.command_handlers.interaction_handlers (get_all_handlers)`
    - `communication.command_handlers.shared_types (ParsedCommand)`
    - `communication.message_processing.intent_validation (canonicalize_intent_name, is_valid_intent)`
    - `communication.message_processing.task_phrase_parser (extract_task_entities)` (NEW)
    - `core.config (AI_AI_ENHANCED_CONFIDENCE_THRESHOLD, AI_AI_PARSING_BASE_CONFIDENCE, AI_AI_PARSING_PARTIAL_CONFIDENCE, AI_COMMAND_PARSING_TIMEOUT, AI_RULE_BASED_FALLBACK_THRESHOLD, AI_RULE_BASED_HIGH_CONFIDENCE_THRESHOLD)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.tags (normalize_tags, parse_tags_from_text)` (NEW)
    - `tasks.task_link_helpers (parse_link_remainder, restore_url_case)` (NEW)
    - `tasks.task_reference (is_pronoun_task_identifier)` (NEW)
    - `tasks.task_reminder_snooze (normalize_snooze_option)` (NEW)
  - **Standard Library**:
    - `contextlib (suppress)`
    - `dataclasses (dataclass)`
    - `json`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/prompts/command_registry.py`
  - `communication/message_processing/action_request_adapter.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/parsing_shortcuts.py`
  - `communication/message_processing/structured_command_dispatcher.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, communication.message_processing.task_phrase_parser, core.config, core.error_handling, core.logger, core.tags, tasks.task_link_helpers, tasks.task_reference, tasks.task_reminder_snooze
- Removed: ai/prompts/command_registry.py, communication/message_processing/action_request_adapter.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/interaction_manager.py, communication/message_processing/parsing_shortcuts.py, communication/message_processing/structured_command_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/command_registry.py`
- **Purpose**: Communication channel implementation for command_registry
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
- **Used by**:
  - `communication/message_processing/help_responses.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/message_route_classifier.py`
  - `communication/message_processing/prefix_command_processor.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/message_processing/help_responses.py, communication/message_processing/interaction_manager.py, communication/message_processing/message_route_classifier.py, communication/message_processing/prefix_command_processor.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/conversation_flow_manager.py`
- **Purpose**: Communication channel implementation for conversation_flow_manager
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `checkins.checkin_data_manager (is_user_checkins_enabled)`
    - `communication.message_processing.flows.checkin_flow (CheckinFlowMixin)` (NEW)
    - `communication.message_processing.flows.flow_constants (FLOW_CHECKIN, FLOW_ENTRY_EDIT, FLOW_JOURNAL_BODY, FLOW_LIST_ITEMS, FLOW_NONE, FLOW_NOTE_BODY, FLOW_TASK_DUE_DATE, FLOW_TASK_PRIORITY, FLOW_TASK_REMINDER)` (NEW)
    - `communication.message_processing.flows.note_flow (NoteFlowMixin)` (NEW)
    - `communication.message_processing.flows.task_flow (TaskFlowMixin)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `importlib`
- **Used by**:
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/parsing_shortcuts.py`
  - `communication/message_processing/prefix_command_processor.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `core/service_requests.py`
  - `core/web_account_service.py`
  - `core/web_checkins.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, communication.message_processing.flows.checkin_flow, communication.message_processing.flows.flow_constants, communication.message_processing.flows.note_flow, communication.message_processing.flows.task_flow, core.error_handling, core.logger
- Removed: communication/command_handlers/checkin_handler.py, communication/command_handlers/notebook_handler.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/core/channel_orchestrator.py, communication/message_processing/email_reply_routing.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/interaction_manager.py, communication/message_processing/parsing_shortcuts.py, communication/message_processing/prefix_command_processor.py, communication/reminders/checkin_prompt_dispatcher.py, core/service_requests.py, core/web_account_service.py, core/web_checkins.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/email_reply_routing.py`
- **Purpose**: Communication channel implementation for email_reply_routing
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `communication.command_handlers.task_handler (PENDING_SIMPLIFY, TaskManagementHandler)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `tasks.task_breakdown (next_open_step_id)` (NEW)
    - `tasks.task_reminder_snooze (normalize_snooze_option)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
- **Used by**:
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/message_processing/phone_reply_routing.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.command_handlers.task_handler, communication.message_processing.conversation_flow_manager, core.error_handling, core.logger, tasks.task_breakdown, tasks.task_reminder_snooze
- Removed: communication/communication_channels/email/inbound_processor.py, communication/message_processing/phone_reply_routing.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flow_message_dispatcher.py`
- **Purpose**: Communication channel implementation for flow_message_dispatcher
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.message_processing.command_parser (ParsingResult)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `communication.message_processing.flows.flow_command_helpers (FLOW_DISPATCH_KEYWORDS)` (NEW)
    - `communication.message_processing.flows.flow_constants (ENTRY_EDIT_SUGGESTIONS, FLOW_ENTRY_EDIT, FLOW_JOURNAL_BODY, FLOW_LIST_ITEMS, FLOW_NOTE_BODY, FLOW_TASK_DUE_DATE, FLOW_TASK_PRIORITY, FLOW_TASK_REMINDER, JOURNAL_BODY_SUGGESTIONS, LIST_ITEMS_SUGGESTIONS, NOTEBOOK_BODY_SUGGESTIONS, TASK_DUE_DATE_SUGGESTIONS, TASK_PRIORITY_SUGGESTIONS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `tasks.task_reference (is_pronoun_task_identifier)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
- **Used by**:
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.message_processing.command_parser, communication.message_processing.conversation_flow_manager, communication.message_processing.flows.flow_command_helpers, communication.message_processing.flows.flow_constants, core.error_handling, core.logger, tasks.task_reference
- Removed: communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/checkin_flow.py`
- **Purpose**: Communication channel implementation for checkin_flow
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (get_recent_checkins, store_checkin_response)` (NEW)
    - `checkins.checkin_dynamic_manager (dynamic_checkin_manager)` (NEW)
    - `checkins.checkin_schemas (DEFAULT_MAX_QUESTIONS, DEFAULT_MIN_QUESTIONS)` (NEW)
    - `communication.command_handlers.interaction_handlers (get_interaction_handler)` (NEW)
    - `communication.command_handlers.shared_types (ParsedCommand)` (NEW)
    - `communication.command_handlers.task_handler (TaskManagementHandler)` (NEW)
    - `communication.message_processing.flows.flow_constants (CHECKIN_INACTIVITY_MINUTES, CHECKIN_START, FLOW_CHECKIN, QUESTION_STATES)` (NEW)
    - `communication.message_processing.flows.flow_state (FlowStateMixin)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `contextlib (suppress)`
    - `copy (deepcopy)`
    - `datetime (timedelta)`
    - `hashlib`
    - `importlib`
    - `json`
    - `random`
    - `uuid`
- **Used by**:
  - `communication/message_processing/conversation_flow_manager.py`

**Dependency Changes**:
- Added: checkins.checkin_data_manager, checkins.checkin_dynamic_manager, checkins.checkin_schemas, communication.command_handlers.interaction_handlers, communication.command_handlers.shared_types, communication.command_handlers.task_handler, communication.message_processing.flows.flow_constants, communication.message_processing.flows.flow_state, core, core.error_handling, core.logger, core.time_utilities
- Removed: communication/message_processing/conversation_flow_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/flow_command_helpers.py`
- **Purpose**: Communication channel implementation for flow_command_helpers
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.flows.flow_constants (CONVERSATION_FLOW_TIMEOUT_MINUTES)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass)`
    - `datetime (timedelta)`
    - `re`
- **Used by**:
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/flows/flow_control_mixin.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_constants, core.time_utilities
- Removed: collections.abc, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/flows/flow_control_mixin.py, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/flow_constants.py`
- **Purpose**: Communication channel implementation for flow_constants
- **Dependencies**: None (no imports)
- **Used by**:
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/discord/ui/rich_delivery.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/message_processing/conversation_flow_manager.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/flows/flow_command_helpers.py`
  - `communication/message_processing/flows/flow_control_mixin.py`
  - `communication/message_processing/flows/flow_state.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`
  - `core/web_account_service.py`

**Dependency Changes**:
- Removed: communication/command_handlers/notebook_handler.py, communication/command_handlers/task_handler.py, communication/communication_channels/discord/ui/rich_delivery.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/message_processing/conversation_flow_manager.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/flows/flow_command_helpers.py, communication/message_processing/flows/flow_control_mixin.py, communication/message_processing/flows/flow_state.py, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py, core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/flow_control_mixin.py`
- **Purpose**: Communication channel implementation for flow_control_mixin
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.flows.flow_command_helpers (FlowControlHandlers, is_flow_expired, try_flow_control_command)` (NEW)
    - `communication.message_processing.flows.flow_constants (CONVERSATION_FLOW_TIMEOUT_MINUTES)` (NEW)
    - `communication.message_processing.flows.flow_state (FlowStateMixin)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `dataclasses (replace)`
- **Used by**:
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_command_helpers, communication.message_processing.flows.flow_constants, communication.message_processing.flows.flow_state, core.logger
- Removed: collections.abc, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/flow_state.py`
- **Purpose**: Communication channel implementation for flow_state
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.flows.flow_constants (CHECKIN_INACTIVITY_MINUTES, FLOW_CHECKIN, FLOW_NONE, POST_FLOW_COOLDOWN_MINUTES)` (NEW)
    - `core.config (BASE_DATA_DIR)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
    - `storage.runtime_state_storage (get_runtime_state_path, load_runtime_state_json, save_runtime_state_json)` (NEW)
  - **Standard Library**:
    - `datetime (timedelta)`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/flows/flow_control_mixin.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_constants, core.config, core.error_handling, core.logger, core.time_utilities, storage.runtime_state_storage
- Removed: communication/message_processing/flows/checkin_flow.py, communication/message_processing/flows/flow_control_mixin.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/note_flow.py`
- **Purpose**: Communication channel implementation for note_flow
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.flows.flow_command_helpers (ENTRY_EDIT_CANCELLED_MESSAGE, ENTRY_EDIT_CANCEL_KEYWORDS, JOURNAL_FLOW_UNDO_CREATION_KEYWORDS, JOURNAL_NOT_SAVED_TEMPLATE, JOURNAL_SAVED_TITLE_ONLY_TEMPLATE, JOURNAL_SAVED_WITH_BODY_TEMPLATE, LIST_FLOW_UNDO_CREATION_KEYWORDS, LIST_NOT_SAVED_TEMPLATE, LIST_SAVED_TEMPLATE, LIST_STEP_BACK_REMOVED_TEMPLATE, NOTE_FLOW_UNDO_CREATION_KEYWORDS, NOTE_NOT_SAVED_TEMPLATE, NOTE_SAVED_TITLE_ONLY_TEMPLATE, NOTE_SAVED_WITH_BODY_TEMPLATE, is_journal_flow_step_back_message, is_note_flow_step_back_message, is_skip_question_message, is_unrelated_entry_edit_message, is_unrelated_journal_body_message, is_unrelated_list_items_message, is_unrelated_note_body_message, message_matches_keyword)` (NEW)
    - `communication.message_processing.flows.flow_constants (FLOW_ENTRY_EDIT, FLOW_JOURNAL_BODY, FLOW_LIST_ITEMS, FLOW_NOTE_BODY)` (NEW)
    - `communication.message_processing.flows.flow_control_mixin (FlowControlMixin)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (display_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.tags (parse_tags_from_text)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `notebook.notebook_data_manager (create_journal, create_list, create_note)` (NEW)
    - `notebook.notebook_service (append_entry_body, replace_entry_body)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/conversation_flow_manager.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_command_helpers, communication.message_processing.flows.flow_constants, communication.message_processing.flows.flow_control_mixin, core.error_handling, core.ids, core.logger, core.tags, core.time_utilities, notebook.notebook_data_manager, notebook.notebook_service
- Removed: communication/message_processing/conversation_flow_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/flows/task_flow.py`
- **Purpose**: Communication channel implementation for task_flow
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.flows.flow_command_helpers (TASK_NOT_SAVED_MESSAGE, TASK_SAVED_MESSAGE, TASK_STEP_BACK_MESSAGE, is_skip_all_message, is_skip_question_message, is_task_flow_delete_in_progress_message, is_task_flow_step_back_message, is_task_flow_undo_creation_message, is_unrelated_task_due_date_message, is_unrelated_task_priority_message, is_unrelated_task_reminder_message)` (NEW)
    - `communication.message_processing.flows.flow_constants (FLOW_TASK_DUE_DATE, FLOW_TASK_PRIORITY, FLOW_TASK_REMINDER, TASK_REMINDER_DAY_WINDOW_END_HOUR, TASK_REMINDER_DAY_WINDOW_START_HOUR)` (NEW)
    - `communication.message_processing.flows.flow_control_mixin (FlowControlMixin)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIME_ONLY_MINUTE, format_timestamp, now_datetime_full, now_timestamp_full, parse_date_and_time_minute, parse_date_only, parse_flexible_date_only, parse_time_only_minute)` (NEW)
    - `tasks (delete_task, get_task_by_id, update_task)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time, runtime_task_scheduled_reminder_periods)` (NEW)
    - `tasks.task_schemas (VALID_PRIORITIES)` (NEW)
    - `tasks.task_service (parse_relative_date)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `datetime (datetime, timedelta)`
    - `random`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/conversation_flow_manager.py`

**Dependency Changes**:
- Added: communication.message_processing.flows.flow_command_helpers, communication.message_processing.flows.flow_constants, communication.message_processing.flows.flow_control_mixin, core.error_handling, core.logger, core.time_utilities, tasks, tasks.task_data_handlers, tasks.task_schemas, tasks.task_service, tasks.task_time_parsing
- Removed: communication/message_processing/conversation_flow_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/help_responses.py`
- **Purpose**: Communication channel implementation for help_responses
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.message_processing.command_registry (CommandDefinition, command_definitions_as_dicts)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
- **Used by**:
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/structured_command_dispatcher.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.message_processing.command_registry, core.error_handling
- Removed: communication/message_processing/interaction_manager.py, communication/message_processing/structured_command_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/intent_validation.py`
- **Purpose**: Communication channel implementation for intent_validation
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Iterable, Mapping)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/prompts/command_registry.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: ai/prompts/command_registry.py, collections.abc, communication/message_processing/command_parser.py, communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/interaction_manager.py`
- **Purpose**: Communication channel implementation for interaction_manager
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `ai.fallback.conversational (is_simple_greeting)` (NEW)
    - `communication.command_handlers.interaction_handlers (get_all_handlers)`
    - `communication.command_handlers.shared_types (InteractionResponse)`
    - `communication.communication_channels.website.inbox (append_website_chat_exchange)` (NEW)
    - `communication.message_processing.action_plan_executor (handle_message_with_action_planner)` (NEW)
    - `communication.message_processing.command_parser (get_enhanced_command_parser)`
    - `communication.message_processing.command_registry (CommandDefinition, build_command_definitions, build_slash_command_map, command_definitions_as_dicts)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)`
    - `communication.message_processing.flow_message_dispatcher (dispatch_flow_message, reattach_active_task_flow_suggestions)` (NEW)
    - `communication.message_processing.help_responses (get_commands_response, get_help_response)` (NEW)
    - `communication.message_processing.intent_validation (is_valid_intent)`
    - `communication.message_processing.parsing_shortcuts (coerce_unknown_update_task, reinforce_update_task_parsing, try_parsing_shortcuts)` (NEW)
    - `communication.message_processing.prefix_command_processor (process_prefix_command)` (NEW)
    - `communication.message_processing.structured_command_dispatcher (dispatch_structured_command)` (NEW)
    - `communication.message_processing.user_suggestions (augment_suggestions, get_user_suggestions)` (NEW)
    - `core.config (AI_ACTION_PLANNER_ENABLED)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.user_lifecycle (is_user_deleted, user_lifecycle_lock)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/events/command_registration.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/events/message_handler.py`
  - `communication/communication_channels/discord/ui/checkin_view.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/communication_channels/sms/bot.py`
  - `communication/message_processing/phone_reply_routing.py`
  - `core/web_chat.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, ai.fallback.conversational, communication.communication_channels.website.inbox, communication.message_processing.action_plan_executor, communication.message_processing.command_registry, communication.message_processing.flow_message_dispatcher, communication.message_processing.help_responses, communication.message_processing.parsing_shortcuts, communication.message_processing.prefix_command_processor, communication.message_processing.structured_command_dispatcher, communication.message_processing.user_suggestions, core.config, core.error_handling, core.logger, core.user_lifecycle
- Removed: communication/communication_channels/discord/events/command_registration.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/events/message_handler.py, communication/communication_channels/discord/ui/checkin_view.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/communication_channels/email/inbound_processor.py, communication/communication_channels/sms/bot.py, communication/message_processing/phone_reply_routing.py, core/web_chat.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/message_route_classifier.py`
- **Purpose**: Communication channel implementation for message_route_classifier
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.command_registry (CommandDefinition, build_command_definitions, build_slash_command_map, command_definitions_as_dicts, lookup_command_definition)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `enum (Enum)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.message_processing.command_registry, core.error_handling, core.logger

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/parsing_shortcuts.py`
- **Purpose**: Communication channel implementation for parsing_shortcuts
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `communication.command_handlers.task_handler (TaskManagementHandler, handle_pending_restore, handle_pending_simplify, handle_pending_task_action, handle_pending_task_offer)` (NEW)
    - `communication.message_processing.command_parser (ParsingResult)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `re`
- **Used by**:
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.command_handlers.task_handler, communication.message_processing.command_parser, communication.message_processing.conversation_flow_manager, core.error_handling
- Removed: collections.abc, communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/phone_reply_routing.py`
- **Purpose**: Communication channel implementation for phone_reply_routing
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.email_reply_routing (build_task_reply_command, route_checkin_reply, route_task_reply)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `tasks.task_data_manager (get_task_by_id)` (NEW)
  - **Standard Library**:
    - `re`
- **Used by**:
  - `communication/communication_channels/sms/twilio_transport.py`
  - `communication/communication_channels/whatsapp/transport.py`

**Dependency Changes**:
- Added: communication.message_processing.email_reply_routing, communication.message_processing.interaction_manager, core.error_handling, tasks.task_data_manager
- Removed: communication/communication_channels/sms/twilio_transport.py, communication/communication_channels/whatsapp/transport.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/prefix_command_processor.py`
- **Purpose**: Communication channel implementation for prefix_command_processor
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.message_processing.command_registry (CommandDefinition)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `dataclasses (dataclass)`
    - `typing (Literal)`
- **Used by**:
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: communication.command_handlers.shared_types, communication.message_processing.command_registry, communication.message_processing.conversation_flow_manager, core.error_handling, core.logger
- Removed: communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/response_enhancer.py`
- **Purpose**: Communication channel implementation for response_enhancer
- **Dependencies**:
  - **Local**:
    - `ai.chat.response_postprocess (clean_system_prompt_leaks)` (NEW)
    - `ai.client.openai_client (call_openai_api, fit_messages_to_context)` (NEW)
    - `ai.context.assembly (assemble_action_result_messages)` (NEW)
    - `ai.fallback.conversational (reply_cites_checkin_statistics)` (NEW)
    - `ai.usage_policy (AIUsageFeature, is_ai_usage_allowed)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `core.config (AI_MAX_RESPONSE_LENGTH)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
- **Used by**:
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/structured_command_dispatcher.py`

**Dependency Changes**:
- Added: ai.chat.response_postprocess, ai.client.openai_client, ai.context.assembly, ai.fallback.conversational, ai.usage_policy, communication.command_handlers.shared_types, core.config, core.error_handling, core.logger
- Removed: communication/message_processing/action_plan_executor.py, communication/message_processing/structured_command_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/structured_command_dispatcher.py`
- **Purpose**: Communication channel implementation for structured_command_dispatcher
- **Dependencies**:
  - **Local**:
    - `communication.command_handlers.interaction_handlers (get_interaction_handler)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse)` (NEW)
    - `communication.message_processing.command_parser (ParsingResult)` (NEW)
    - `communication.message_processing.help_responses (get_commands_response, get_help_response)` (NEW)
    - `communication.message_processing.response_enhancer (enhance_response_with_ai)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
- **Used by**:
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: communication.command_handlers.interaction_handlers, communication.command_handlers.shared_types, communication.message_processing.command_parser, communication.message_processing.help_responses, communication.message_processing.response_enhancer, core.error_handling, core.logger
- Removed: communication/message_processing/action_plan_executor.py, communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/task_phrase_parser.py`
- **Purpose**: Communication channel implementation for task_phrase_parser
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (get_natural_language_defaults)` (NEW)
    - `core.tags (parse_tags_from_text)` (NEW)
    - `tasks.task_link_helpers (extract_urls_from_text, restore_url_case)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/command_parser.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.natural_language_defaults, core.tags, tasks.task_link_helpers
- Removed: communication/message_processing/command_parser.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/message_processing/user_suggestions.py`
- **Purpose**: Communication channel implementation for user_suggestions
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_recent_checkins, is_user_checkins_enabled)` (NEW)
    - `communication.command_handlers.shared_types (InteractionResponse, ParsedCommand)` (NEW)
    - `core (get_user_categories)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_format_constants (DATE_DISPLAY_MONTH_DAY)` (NEW)
    - `core.time_utilities (format_timestamp, now_datetime_full, parse_date_only, parse_timestamp_full)` (NEW)
    - `tasks (load_active_tasks)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date)` (NEW)
    - `tasks.task_focus (choose_task_focus_for_user)` (NEW)
- **Used by**:
  - `communication/message_processing/interaction_manager.py`

**Dependency Changes**:
- Added: checkins.checkin_data_manager, communication.command_handlers.shared_types, core, core.error_handling, core.time_format_constants, core.time_utilities, tasks, tasks.task_data_handlers, tasks.task_focus
- Removed: communication/message_processing/interaction_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/reminders/__init__.py`
- **Purpose**: Communication channel implementation for __init__
- **Dependencies**:
  - **Local**:
    - `communication.reminders.checkin_prompt_dispatcher (CheckinPromptDispatcher)` (NEW)
    - `communication.reminders.reminder_dispatcher (TaskReminderDispatcher)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.reminders.checkin_prompt_dispatcher, communication.reminders.reminder_dispatcher

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/reminders/checkin_prompt_dispatcher.py`
- **Purpose**: Communication channel implementation for checkin_prompt_dispatcher
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.email.bot (message_id_for_retry)` (NEW)
    - `communication.communication_channels.interaction_view_factory (create_interaction_view)` (NEW)
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `communication.core (channel_orchestrator)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED, MessageSendResult)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `communication/reminders/__init__.py`

**Dependency Changes**:
- Added: communication.communication_channels.email.bot, communication.communication_channels.interaction_view_factory, communication.communication_channels.website.inbox, communication.core, communication.core.message_send_result, communication.message_processing.conversation_flow_manager, core.error_handling, core.logger
- Removed: communication/core/channel_orchestrator.py, communication/reminders/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `communication/reminders/reminder_dispatcher.py`
- **Purpose**: Communication channel implementation for reminder_dispatcher
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.email.bot (message_id_for_retry)` (NEW)
    - `communication.communication_channels.interaction_view_factory (create_interaction_view)` (NEW)
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `communication.core (channel_orchestrator)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED, MessageSendResult)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (display_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.message_pressure (resolve_message_pressure, task_reminder_allowed_during_quiet_mode, user_quiet_mode_is_active)` (NEW)
    - `scheduler.user_timezone (user_local_now_naive)` (NEW)
    - `tasks (are_tasks_enabled, get_task_by_id)` (NEW)
    - `tasks.task_breakdown (next_open_step)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_is_completed)` (NEW)
    - `tasks.task_focus (explain_task_focus)` (NEW)
    - `tasks.task_reminder_deferrals (repeated_deferral_advice)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `communication/reminders/__init__.py`

**Dependency Changes**:
- Added: communication.communication_channels.email.bot, communication.communication_channels.interaction_view_factory, communication.communication_channels.website.inbox, communication.core, communication.core.message_send_result, core.error_handling, core.ids, core.logger, core.message_pressure, scheduler.user_timezone, tasks, tasks.task_breakdown, tasks.task_data_handlers, tasks.task_focus, tasks.task_reminder_deferrals
- Removed: communication/core/channel_orchestrator.py, communication/reminders/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `core/` - Core system modules (foundation)

#### `core/__init__.py`
- **Purpose**: Core system module for __init__
- **Dependencies**:
  - **Local**:
    - `storage.user_data_read (get_user_data)`
  - **Standard Library**:
    - `importlib (import_module)`
    - `typing (Any, TYPE_CHECKING)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/admin_account_provisioning.py`
- **Purpose**: Core system module for admin_account_provisioning
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, get_user_id_by_identifier)` (NEW)
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (create_user_files)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `scheduler.runtime_access (get_scheduler_manager)` (NEW)
    - `storage.user_data_operations (update_user_index)` (NEW)
    - `tasks (add_user_task_tag, setup_default_task_tags)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `pathlib (Path)`
    - `time`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`

**Dependency Changes**:
- Added: core, core.config, core.error_handling, core.file_operations, core.logger, scheduler.runtime_access, storage.user_data_operations, tasks
- Removed: ui/dialogs/account_creator_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/ai_usage_configuration.py`
- **Purpose**: Configuration management and validation
- **Dependencies**:
  - **Local**:
    - `core.error_handling (DataError, handle_errors)` (NEW)
  - **Standard Library**:
    - `json`
    - `pathlib (Path)`
- **Used by**:
  - `core/ai_usage_settings.py`
  - `core/config.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: core/ai_usage_settings.py, core/config.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/ai_usage_settings.py`
- **Purpose**: Core system module for ai_usage_settings
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.ai_usage_configuration (AI_FEATURE_LABELS, AI_SETTINGS_FILE, UNREADABLE_AI_SETTINGS, read_ai_usage_override)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `storage.runtime_state_storage (save_runtime_state_json)` (NEW)
- **Used by**:
  - `ai/usage_policy.py`
  - `ui/dialogs/ai_controls_dialog.py`

**Dependency Changes**:
- Added: core, core.ai_usage_configuration, core.error_handling, storage.runtime_state_storage
- Removed: ai/usage_policy.py, ui/dialogs/ai_controls_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/auto_cleanup.py`
- **Purpose**: Automatic cache cleanup and maintenance
- **Dependencies**:
  - **Local**:
    - `core (get_all_user_ids)` (NEW)
    - `core.backup_manager (cleanup_old_backup_artifacts)` (NEW)
    - `core.config (BASE_DATA_DIR, get_backups_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_datetime_full, now_timestamp_full)` (NEW)
    - `messages.message_data_manager (archive_old_messages)`
    - `storage.phone_state_lifecycle (existing_phone_states)` (NEW)
  - **Standard Library**:
    - `datetime (datetime, timedelta)`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `shutil`
    - `sys`
    - `time`
- **Used by**:
  - `core/service.py`
  - `scheduler/jobs.py`

**Dependency Changes**:
- Added: core, core.backup_manager, core.config, core.error_handling, core.logger, core.time_utilities, storage.phone_state_lifecycle
- Removed: core/service.py, scheduler/jobs.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Automatic cache cleanup and maintenance
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/billing.py`
- **Purpose**: Core system module for billing
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `asyncio`
    - `collections.abc (Callable)`
    - `datetime (datetime, timedelta)`
    - `hashlib`
    - `hmac`
    - `json`
    - `math`
    - `time`
    - `typing (Any)`
    - `urllib.parse (quote)`
  - **Third-party**:
    - `aiohttp`
- **Used by**:
  - `core/billing_notices.py`
  - `core/channel_access.py`
  - `core/file_operations.py`
  - `core/user_management.py`
  - `core/web_account_service.py`
  - `scheduler/manager.py`
  - `scheduler/task_reminders.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.time_utilities
- Removed: collections.abc, core/billing_notices.py, core/channel_access.py, core/file_operations.py, core/user_management.py, core/web_account_service.py, run_stripe_rehearsal.py, scheduler/manager.py, scheduler/task_reminders.py, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/billing_notices.py`
- **Purpose**: Core system module for billing_notices
- **Dependencies**:
  - **Local**:
    - `core (get_all_user_ids, get_user_data, update_user_account)` (NEW)
    - `core.billing (billing_status, has_service_access)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (datetime, timedelta)`
    - `math`
    - `typing (Any)`
- **Used by**:
  - `scheduler/manager.py`

**Dependency Changes**:
- Added: core, core.billing, core.error_handling, core.logger, core.time_utilities
- Removed: scheduler/manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/channel_access.py`
- **Purpose**: Core system module for channel_access
- **Dependencies**:
  - **Local**:
    - `core (config, get_user_data)` (NEW)
    - `core.billing (billing_status)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
- **Used by**:
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/core/channel_orchestrator.py`
  - `core/sms_enrollment.py`
  - `core/web_sms.py`
  - `core/web_user_settings.py`
  - `core/web_whatsapp.py`
  - `core/whatsapp_enrollment.py`
  - `ui/dialogs/channel_management_dialog.py`

**Dependency Changes**:
- Added: core, core.billing, core.error_handling
- Removed: communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py, communication/core/channel_orchestrator.py, core/sms_enrollment.py, core/web_sms.py, core/web_user_settings.py, core/web_whatsapp.py, core/whatsapp_enrollment.py, run_stripe_rehearsal.py, ui/dialogs/channel_management_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/chat_interactions_document.py`
- **Purpose**: Core system module for chat_interactions_document
- **Dependencies**:
  - **Local**:
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `core/error_handling.py`
  - `core/profile_v2_io.py`

**Dependency Changes**:
- Added: core.time_utilities, storage.user_data_v2_base
- Removed: core/error_handling.py, core/profile_v2_io.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/config.py`
- **Purpose**: Configuration management and validation
- **Dependencies**:
  - **Local**:
    - `core.ai_usage_configuration (AI_FEATURE_LABELS, read_ai_usage_override)` (NEW)
    - `core.error_handling (handle_configuration_error, handle_errors)` (NEW)
    - `core.resource_paths (shipped_resource_path)` (NEW)
    - `integrations.google_health.token_crypto (is_valid_fernet_key)`
    - `storage.user_id (is_valid_user_id)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `logging`
    - `os`
    - `pathlib (Path)`
    - `typing (Any)`
  - **Third-party**:
    - `dotenv (dotenv_values, load_dotenv)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/client/cache_manager.py`
  - `ai/client/openai_client.py`
  - `ai/prompts/manager.py`
  - `communication/command_handlers/health_handler.py`
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/discord/webhooks/server.py`
  - `communication/communication_channels/discord/webhooks/tunnel.py`
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/communication_channels/email/reply_context.py`
  - `communication/communication_channels/sms/bot.py`
  - `communication/communication_channels/website/inbox.py`
  - `communication/communication_channels/whatsapp/bot.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/core/factory.py`
  - `communication/core/welcome_manager.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/flows/flow_state.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/response_enhancer.py`
  - `core/admin_account_provisioning.py`
  - `core/auto_cleanup.py`
  - `core/file_operations.py`
  - `core/logger.py`
  - `core/response_tracking.py`
  - `core/service.py`
  - `core/service_utilities.py`
  - `core/tags.py`
  - `core/user_lookup.py`
  - `core/user_management.py`
  - `integrations/google_health/auth.py`
  - `integrations/google_health/client.py`
  - `integrations/google_health/signal_builder.py`
  - `integrations/google_health/sync_manager.py`
  - `integrations/google_health/user_settings.py`
  - `messages/message_data_manager.py`
  - `messages/message_reactions.py`
  - `scheduler/health_sync_jobs.py`
  - `scheduler/health_sync_schedule.py`
  - `scheduler/manager.py`
  - `storage/runtime_state_storage.py`
  - `storage/sms_state.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_operations.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`
  - `storage/user_item_storage.py`
  - `storage/whatsapp_state.py`
  - `tasks/task_breakdown.py`
  - `ui/request_actions.py`

**Dependency Changes**:
- Added: core.ai_usage_configuration, core.error_handling, core.resource_paths, storage.user_id
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/client/cache_manager.py, ai/client/openai_client.py, ai/prompts/manager.py, communication/command_handlers/health_handler.py, communication/communication_channels/discord/bot.py, communication/communication_channels/discord/webhooks/server.py, communication/communication_channels/discord/webhooks/tunnel.py, communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py, communication/communication_channels/email/reply_context.py, communication/communication_channels/sms/bot.py, communication/communication_channels/website/inbox.py, communication/communication_channels/whatsapp/bot.py, communication/core/channel_orchestrator.py, communication/core/factory.py, communication/core/welcome_manager.py, communication/message_processing/command_parser.py, communication/message_processing/flows/flow_state.py, communication/message_processing/interaction_manager.py, communication/message_processing/response_enhancer.py, core/admin_account_provisioning.py, core/auto_cleanup.py, core/file_operations.py, core/logger.py, core/response_tracking.py, core/service.py, core/service_utilities.py, core/tags.py, core/user_lookup.py, core/user_management.py, integrations/google_health/auth.py, integrations/google_health/client.py, integrations/google_health/signal_builder.py, integrations/google_health/sync_manager.py, integrations/google_health/user_settings.py, messages/message_data_manager.py, messages/message_reactions.py, scheduler/health_sync_jobs.py, scheduler/health_sync_schedule.py, scheduler/manager.py, storage/runtime_state_storage.py, storage/sms_state.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_operations.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_validation.py, storage/user_data_write.py, storage/user_item_storage.py, storage/whatsapp_state.py, tasks/task_breakdown.py, ui/request_actions.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Configuration management and validation
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/delivery.py`
- **Purpose**: Core system module for delivery
- **Dependencies**:
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Protocol, runtime_checkable)`
- **Used by**:
  - `core/service_requests.py`
  - `scheduler/manager.py`

**Dependency Changes**:
- Removed: core/service_requests.py, scheduler/manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/error_handling.py`
- **Purpose**: Centralized error handling and recovery
- **Dependencies**:
  - **Local**:
    - `core.chat_interactions_document (build_chat_interactions_document)` (NEW)
    - `core.network_probe (wait_for_network)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_filename, now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `collections.abc (Callable)`
    - `contextlib`
    - `functools`
    - `json`
    - `logging`
    - `os`
    - `shutil`
    - `sys`
    - `threading`
    - `traceback`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/action_boundaries.py`
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/chat/conversation_coherence.py`
  - `ai/chat/interaction_types.py`
  - `ai/chat/profile_message_variety.py`
  - `ai/chat/response_generator.py`
  - `ai/chat/response_postprocess.py`
  - `ai/chat/wellness_status.py`
  - `ai/client/cache_manager.py`
  - `ai/client/openai_client.py`
  - `ai/context/assembly.py`
  - `ai/context/chatbot_context.py`
  - `ai/context/history.py`
  - `ai/context/lifecycle.py`
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `ai/fallback/__init__.py`
  - `ai/fallback/action_hints.py`
  - `ai/fallback/checkin_summary.py`
  - `ai/fallback/context.py`
  - `ai/fallback/conversational.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/envelope_summaries.py`
  - `ai/fallback/personalized.py`
  - `ai/fallback/profile_helpers.py`
  - `ai/prompts/action_catalog.py`
  - `ai/prompts/command_interpreter.py`
  - `ai/prompts/command_registry.py`
  - `ai/prompts/flows.py`
  - `ai/prompts/manager.py`
  - `ai/prompts/planning.py`
  - `ai/usage_policy.py`
  - `checkins/analysis.py`
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_data_manager.py`
  - `checkins/checkin_dynamic_manager.py`
  - `checkins/checkin_service.py`
  - `communication/command_handlers/account_handler.py`
  - `communication/command_handlers/analytics_formatting.py`
  - `communication/command_handlers/analytics_handler.py`
  - `communication/command_handlers/base_handler.py`
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/create_menu_handler.py`
  - `communication/command_handlers/handler_registry.py`
  - `communication/command_handlers/health_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/command_handlers/natural_language_handler.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/profile_handler.py`
  - `communication/command_handlers/schedule_handler.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/base/base_channel.py`
  - `communication/communication_channels/base/command_registry.py`
  - `communication/communication_channels/base/message_formatter.py`
  - `communication/communication_channels/base/rich_formatter.py`
  - `communication/communication_channels/discord/api_client.py`
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/discord/events/command_registration.py`
  - `communication/communication_channels/discord/events/connection_health.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/events/message_handler.py`
  - `communication/communication_channels/discord/events/message_reactions.py`
  - `communication/communication_channels/discord/interaction_views.py`
  - `communication/communication_channels/discord/onboarding/account_flow_handler.py`
  - `communication/communication_channels/discord/onboarding/welcome_handler.py`
  - `communication/communication_channels/discord/ui/checkin_view.py`
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/communication_channels/discord/ui/helpers.py`
  - `communication/communication_channels/discord/ui/rich_delivery.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/communication_channels/discord/webhooks/handler.py`
  - `communication/communication_channels/discord/webhooks/server.py`
  - `communication/communication_channels/discord/webhooks/tunnel.py`
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/communication_channels/email/quote_strip.py`
  - `communication/communication_channels/email/reply_context.py`
  - `communication/communication_channels/interaction_view_factory.py`
  - `communication/communication_channels/sms/bot.py`
  - `communication/communication_channels/sms/server.py`
  - `communication/communication_channels/sms/twilio_transport.py`
  - `communication/communication_channels/website/bot.py`
  - `communication/communication_channels/website/inbox.py`
  - `communication/communication_channels/whatsapp/bot.py`
  - `communication/communication_channels/whatsapp/server.py`
  - `communication/communication_channels/whatsapp/transport.py`
  - `communication/core/channel_monitor.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/core/factory.py`
  - `communication/core/message_send_result.py`
  - `communication/core/retry_manager.py`
  - `communication/core/welcome_manager.py`
  - `communication/delivery/message_dispatcher.py`
  - `communication/delivery/recipient_resolver.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/action_request_adapter.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/command_registry.py`
  - `communication/message_processing/conversation_flow_manager.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/flows/flow_state.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`
  - `communication/message_processing/help_responses.py`
  - `communication/message_processing/intent_validation.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/message_route_classifier.py`
  - `communication/message_processing/parsing_shortcuts.py`
  - `communication/message_processing/phone_reply_routing.py`
  - `communication/message_processing/prefix_command_processor.py`
  - `communication/message_processing/response_enhancer.py`
  - `communication/message_processing/structured_command_dispatcher.py`
  - `communication/message_processing/task_phrase_parser.py`
  - `communication/message_processing/user_suggestions.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/admin_account_provisioning.py`
  - `core/ai_usage_configuration.py`
  - `core/ai_usage_settings.py`
  - `core/auto_cleanup.py`
  - `core/billing.py`
  - `core/billing_notices.py`
  - `core/channel_access.py`
  - `core/config.py`
  - `core/file_auditor.py`
  - `core/file_locking.py`
  - `core/file_operations.py`
  - `core/headless_service.py`
  - `core/health_context_builder.py`
  - `core/health_signals.py`
  - `core/ids.py`
  - `core/launch_env.py`
  - `core/logger.py`
  - `core/message_pressure.py`
  - `core/natural_language_defaults.py`
  - `core/pagination.py`
  - `core/profile_v2_io.py`
  - `core/profile_v2_schemas.py`
  - `core/resource_paths.py`
  - `core/response_tracking.py`
  - `core/schedule_document_defaults.py`
  - `core/schedule_period_normalize.py`
  - `core/schedule_runtime.py`
  - `core/schedule_utilities.py`
  - `core/service.py`
  - `core/service_requests.py`
  - `core/service_utilities.py`
  - `core/sms_enrollment.py`
  - `core/tags.py`
  - `core/ui_management.py`
  - `core/user_identity.py`
  - `core/user_lifecycle.py`
  - `core/user_lookup.py`
  - `core/user_management.py`
  - `core/web_account_service.py`
  - `core/web_assets.py`
  - `core/web_chat.py`
  - `core/web_checkins.py`
  - `core/web_gateway_runtime.py`
  - `core/web_health.py`
  - `core/web_messages.py`
  - `core/web_notes.py`
  - `core/web_privacy.py`
  - `core/web_settings.py`
  - `core/web_sms.py`
  - `core/web_tasks.py`
  - `core/web_user_settings.py`
  - `core/web_whatsapp.py`
  - `core/whatsapp_enrollment.py`
  - `integrations/google_health/auth.py`
  - `integrations/google_health/client.py`
  - `integrations/google_health/data_handlers.py`
  - `integrations/google_health/notifications.py`
  - `integrations/google_health/personalization_rules.py`
  - `integrations/google_health/schemas.py`
  - `integrations/google_health/signal_builder.py`
  - `integrations/google_health/sync_manager.py`
  - `integrations/google_health/testing.py`
  - `integrations/google_health/token_crypto.py`
  - `integrations/google_health/user_settings.py`
  - `messages/message_analytics.py`
  - `messages/message_data_manager.py`
  - `messages/message_reactions.py`
  - `messages/message_service.py`
  - `run_headless_service.py`
  - `scheduler/health_sync_jobs.py`
  - `scheduler/health_sync_schedule.py`
  - `scheduler/jobs.py`
  - `scheduler/maintenance.py`
  - `scheduler/manager.py`
  - `scheduler/runtime_access.py`
  - `scheduler/task_reminders.py`
  - `scheduler/user_timezone.py`
  - `storage/phone_state_lifecycle.py`
  - `storage/pilot_activity.py`
  - `storage/runtime_state_storage.py`
  - `storage/service_flag_storage.py`
  - `storage/sms_state.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_operations.py`
  - `storage/user_data_presets.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_user_info.py`
  - `storage/user_data_v2_base.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`
  - `storage/user_item_storage.py`
  - `storage/whatsapp_state.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_effort.py`
  - `tasks/task_focus.py`
  - `tasks/task_link_helpers.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reference.py`
  - `tasks/task_reminder_deferrals.py`
  - `tasks/task_reminder_delivery.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_reminder_state.py`
  - `tasks/task_service.py`
  - `tasks/task_simplify.py`
  - `tasks/task_tag_helpers.py`
  - `tasks/task_templates.py`
  - `tasks/task_time_parsing.py`
  - `tasks/task_validation.py`
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/admin_panel.py`
  - `ui/dialogs/ai_controls_dialog.py`
  - `ui/dialogs/category_management_dialog.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/dialogs/checkin_management_dialog.py`
  - `ui/dialogs/dialog_helpers.py`
  - `ui/dialogs/google_health_settings_dialog.py`
  - `ui/dialogs/message_editor_dialog.py`
  - `ui/dialogs/natural_language_settings_dialog.py`
  - `ui/dialogs/process_watcher_dialog.py`
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/dialogs/task_completion_dialog.py`
  - `ui/dialogs/task_crud_dialog.py`
  - `ui/dialogs/task_edit_dialog.py`
  - `ui/dialogs/task_management_dialog.py`
  - `ui/dialogs/user_analytics_dialog.py`
  - `ui/dialogs/user_profile_dialog.py`
  - `ui/generate_ui_files.py`
  - `ui/period_row_management.py`
  - `ui/widgets/category_selection_widget.py`
  - `ui/widgets/channel_selection_widget.py`
  - `ui/widgets/checkin_settings_widget.py`
  - `ui/widgets/dynamic_list_container.py`
  - `ui/widgets/dynamic_list_field.py`
  - `ui/widgets/natural_language_settings_widget.py`
  - `ui/widgets/period_row_widget.py`
  - `ui/widgets/tag_widget.py`
  - `ui/widgets/task_settings_widget.py`
  - `ui/widgets/task_template_editor.py`
  - `ui/widgets/user_profile_settings_widget.py`
  - `user/context_manager.py`
  - `user/profile_service.py`
  - `user/user_context.py`
  - `user/user_preferences.py`

**Dependency Changes**:
- Added: core.chat_interactions_document, core.network_probe, core.time_utilities
- Removed: ai/chat/action_boundaries.py, ai/chat/action_planner.py, ai/chat/chatbot.py, ai/chat/conversation_coherence.py, ai/chat/interaction_types.py, ai/chat/profile_message_variety.py, ai/chat/response_generator.py, ai/chat/response_postprocess.py, ai/chat/wellness_status.py, ai/client/cache_manager.py, ai/client/openai_client.py, ai/context/assembly.py, ai/context/chatbot_context.py, ai/context/history.py, ai/context/lifecycle.py, ai/context/phraser.py, ai/context/service.py, ai/fallback/__init__.py, ai/fallback/action_hints.py, ai/fallback/checkin_summary.py, ai/fallback/context.py, ai/fallback/conversational.py, ai/fallback/coordinator.py, ai/fallback/envelope_summaries.py, ai/fallback/personalized.py, ai/fallback/profile_helpers.py, ai/prompts/action_catalog.py, ai/prompts/command_interpreter.py, ai/prompts/command_registry.py, ai/prompts/flows.py, ai/prompts/manager.py, ai/prompts/planning.py, ai/usage_policy.py, checkins/analysis.py, checkins/checkin_analytics.py, checkins/checkin_data_manager.py, checkins/checkin_dynamic_manager.py, checkins/checkin_service.py, collections.abc, communication/command_handlers/account_handler.py, communication/command_handlers/analytics_formatting.py, communication/command_handlers/analytics_handler.py, communication/command_handlers/base_handler.py, communication/command_handlers/checkin_handler.py, communication/command_handlers/create_menu_handler.py, communication/command_handlers/handler_registry.py, communication/command_handlers/health_handler.py, communication/command_handlers/interaction_handlers.py, communication/command_handlers/natural_language_handler.py, communication/command_handlers/notebook_handler.py, communication/command_handlers/profile_handler.py, communication/command_handlers/schedule_handler.py, communication/command_handlers/task_handler.py, communication/communication_channels/base/base_channel.py, communication/communication_channels/base/command_registry.py, communication/communication_channels/base/message_formatter.py, communication/communication_channels/base/rich_formatter.py, communication/communication_channels/discord/api_client.py, communication/communication_channels/discord/bot.py, communication/communication_channels/discord/events/command_registration.py, communication/communication_channels/discord/events/connection_health.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/events/message_handler.py, communication/communication_channels/discord/events/message_reactions.py, communication/communication_channels/discord/interaction_views.py, communication/communication_channels/discord/onboarding/account_flow_handler.py, communication/communication_channels/discord/onboarding/welcome_handler.py, communication/communication_channels/discord/ui/checkin_view.py, communication/communication_channels/discord/ui/create_item_ui.py, communication/communication_channels/discord/ui/helpers.py, communication/communication_channels/discord/ui/rich_delivery.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/communication_channels/discord/webhooks/handler.py, communication/communication_channels/discord/webhooks/server.py, communication/communication_channels/discord/webhooks/tunnel.py, communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py, communication/communication_channels/email/quote_strip.py, communication/communication_channels/email/reply_context.py, communication/communication_channels/interaction_view_factory.py, communication/communication_channels/sms/bot.py, communication/communication_channels/sms/server.py, communication/communication_channels/sms/twilio_transport.py, communication/communication_channels/website/bot.py, communication/communication_channels/website/inbox.py, communication/communication_channels/whatsapp/bot.py, communication/communication_channels/whatsapp/server.py, communication/communication_channels/whatsapp/transport.py, communication/core/channel_monitor.py, communication/core/channel_orchestrator.py, communication/core/factory.py, communication/core/message_send_result.py, communication/core/retry_manager.py, communication/core/welcome_manager.py, communication/delivery/message_dispatcher.py, communication/delivery/recipient_resolver.py, communication/message_processing/action_plan_executor.py, communication/message_processing/action_request_adapter.py, communication/message_processing/command_parser.py, communication/message_processing/command_registry.py, communication/message_processing/conversation_flow_manager.py, communication/message_processing/email_reply_routing.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/flows/flow_state.py, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py, communication/message_processing/help_responses.py, communication/message_processing/intent_validation.py, communication/message_processing/interaction_manager.py, communication/message_processing/message_route_classifier.py, communication/message_processing/parsing_shortcuts.py, communication/message_processing/phone_reply_routing.py, communication/message_processing/prefix_command_processor.py, communication/message_processing/response_enhancer.py, communication/message_processing/structured_command_dispatcher.py, communication/message_processing/task_phrase_parser.py, communication/message_processing/user_suggestions.py, communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py, core/admin_account_provisioning.py, core/ai_usage_configuration.py, core/ai_usage_settings.py, core/auto_cleanup.py, core/billing.py, core/billing_notices.py, core/channel_access.py, core/config.py, core/file_auditor.py, core/file_locking.py, core/file_operations.py, core/headless_service.py, core/health_context_builder.py, core/health_signals.py, core/ids.py, core/launch_env.py, core/logger.py, core/message_pressure.py, core/natural_language_defaults.py, core/pagination.py, core/profile_v2_io.py, core/profile_v2_schemas.py, core/resource_paths.py, core/response_tracking.py, core/schedule_document_defaults.py, core/schedule_period_normalize.py, core/schedule_runtime.py, core/schedule_utilities.py, core/service.py, core/service_requests.py, core/service_utilities.py, core/sms_enrollment.py, core/tags.py, core/ui_management.py, core/user_identity.py, core/user_lifecycle.py, core/user_lookup.py, core/user_management.py, core/web_account_service.py, core/web_assets.py, core/web_chat.py, core/web_checkins.py, core/web_gateway_runtime.py, core/web_health.py, core/web_messages.py, core/web_notes.py, core/web_privacy.py, core/web_settings.py, core/web_sms.py, core/web_tasks.py, core/web_user_settings.py, core/web_whatsapp.py, core/whatsapp_enrollment.py, integrations/google_health/auth.py, integrations/google_health/client.py, integrations/google_health/data_handlers.py, integrations/google_health/notifications.py, integrations/google_health/personalization_rules.py, integrations/google_health/schemas.py, integrations/google_health/signal_builder.py, integrations/google_health/sync_manager.py, integrations/google_health/testing.py, integrations/google_health/token_crypto.py, integrations/google_health/user_settings.py, messages/message_analytics.py, messages/message_data_manager.py, messages/message_reactions.py, messages/message_service.py, run_headless_service.py, run_stripe_rehearsal.py, scheduler/health_sync_jobs.py, scheduler/health_sync_schedule.py, scheduler/jobs.py, scheduler/maintenance.py, scheduler/manager.py, scheduler/runtime_access.py, scheduler/task_reminders.py, scheduler/user_timezone.py, storage/phone_state_lifecycle.py, storage/pilot_activity.py, storage/runtime_state_storage.py, storage/service_flag_storage.py, storage/sms_state.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_operations.py, storage/user_data_presets.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_summaries.py, storage/user_data_user_info.py, storage/user_data_v2_base.py, storage/user_data_validation.py, storage/user_data_write.py, storage/user_item_storage.py, storage/whatsapp_state.py, tasks/task_breakdown.py, tasks/task_data_handlers.py, tasks/task_data_manager.py, tasks/task_effort.py, tasks/task_focus.py, tasks/task_link_helpers.py, tasks/task_occurrence_skip.py, tasks/task_reference.py, tasks/task_reminder_deferrals.py, tasks/task_reminder_delivery.py, tasks/task_reminder_snooze.py, tasks/task_reminder_state.py, tasks/task_service.py, tasks/task_simplify.py, tasks/task_tag_helpers.py, tasks/task_templates.py, tasks/task_time_parsing.py, tasks/task_validation.py, ui/dialogs/account_creator_dialog.py, ui/dialogs/admin_panel.py, ui/dialogs/ai_controls_dialog.py, ui/dialogs/category_management_dialog.py, ui/dialogs/channel_management_dialog.py, ui/dialogs/checkin_management_dialog.py, ui/dialogs/dialog_helpers.py, ui/dialogs/google_health_settings_dialog.py, ui/dialogs/message_editor_dialog.py, ui/dialogs/natural_language_settings_dialog.py, ui/dialogs/process_watcher_dialog.py, ui/dialogs/schedule_editor_dialog.py, ui/dialogs/task_completion_dialog.py, ui/dialogs/task_crud_dialog.py, ui/dialogs/task_edit_dialog.py, ui/dialogs/task_management_dialog.py, ui/dialogs/user_analytics_dialog.py, ui/dialogs/user_profile_dialog.py, ui/generate_ui_files.py, ui/period_row_management.py, ui/widgets/category_selection_widget.py, ui/widgets/channel_selection_widget.py, ui/widgets/checkin_settings_widget.py, ui/widgets/dynamic_list_container.py, ui/widgets/dynamic_list_field.py, ui/widgets/natural_language_settings_widget.py, ui/widgets/period_row_widget.py, ui/widgets/tag_widget.py, ui/widgets/task_settings_widget.py, ui/widgets/task_template_editor.py, ui/widgets/user_profile_settings_widget.py, user/context_manager.py, user/profile_service.py, user/user_context.py, user/user_preferences.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Centralized error handling and recovery
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/file_auditor.py`
- **Purpose**: Core system module for file_auditor
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `contextlib`
    - `os`
    - `traceback`
- **Used by**:
  - `core/file_operations.py`
  - `core/service.py`
  - `storage/service_flag_storage.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: core/file_operations.py, core/service.py, storage/service_flag_storage.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/file_locking.py`
- **Purpose**: Core system module for file_locking
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `contextlib (contextmanager, suppress)`
    - `fcntl`
    - `json`
    - `msvcrt`
    - `os`
    - `pathlib (Path)`
    - `shutil`
    - `sys`
    - `tempfile`
    - `threading`
    - `time`
- **Used by**:
  - `core/file_operations.py`
  - `core/user_lookup.py`
  - `storage/user_data_index.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: core/file_operations.py, core/user_lookup.py, storage/user_data_index.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/file_operations.py`
- **Purpose**: File operations and data management
- **Dependencies**:
  - **Local**:
    - `core.billing (new_account_billing)` (NEW)
    - `core.config (DEFAULT_MESSAGES_DIR_PATH, ensure_user_directory, get_user_data_dir, get_user_file_path)` (NEW)
    - `core.error_handling (FileOperationError, handle_errors, handle_file_error)` (NEW)
    - `core.file_auditor (record_created)` (NEW)
    - `core.file_locking (file_lock)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (schedule_categories, wrap_chat_interactions_for_save, wrap_profile_document_for_save)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)`
    - `tasks.task_schemas (TASKS_V2_FILENAME)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `importlib`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `re`
    - `shutil`
    - `tempfile`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `checkins/checkin_data_manager.py`
  - `checkins/checkin_dynamic_manager.py`
  - `communication/communication_channels/email/reply_context.py`
  - `communication/communication_channels/website/inbox.py`
  - `core/admin_account_provisioning.py`
  - `core/response_tracking.py`
  - `core/service.py`
  - `core/tags.py`
  - `messages/message_data_manager.py`
  - `messages/message_reactions.py`
  - `storage/pilot_activity.py`
  - `storage/runtime_state_storage.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_user_info.py`
  - `storage/user_data_write.py`
  - `storage/user_item_storage.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_reminder_delivery.py`

**Dependency Changes**:
- Added: core.billing, core.config, core.error_handling, core.file_auditor, core.file_locking, core.logger, core.profile_v2_io, core.time_utilities, tasks.task_schemas
- Removed: checkins/checkin_data_manager.py, checkins/checkin_dynamic_manager.py, collections.abc, communication/communication_channels/email/reply_context.py, communication/communication_channels/website/inbox.py, core/admin_account_provisioning.py, core/response_tracking.py, core/service.py, core/tags.py, messages/message_data_manager.py, messages/message_reactions.py, storage/pilot_activity.py, storage/runtime_state_storage.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_summaries.py, storage/user_data_user_info.py, storage/user_data_write.py, storage/user_item_storage.py, tasks/task_data_handlers.py, tasks/task_reminder_delivery.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: File operations and data management
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/headless_service.py`
- **Purpose**: Main service orchestration and management
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.launch_env (prepare_launch_environment, resolve_python_interpreter)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.service_utilities (get_flags_dir, get_service_processes, is_headless_service_running, is_ui_service_running)` (NEW)
    - `storage.service_flag_storage (write_service_flag_json)`
  - **Standard Library**:
    - `argparse`
    - `os`
    - `pathlib (Path)`
    - `subprocess`
    - `sys`
    - `time`
  - **Third-party**:
    - `psutil`
- **Used by**:
  - `run_headless_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.launch_env, core.logger, core.service_utilities
- Removed: run_headless_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/health_context_builder.py`
- **Purpose**: Core system module for health_context_builder
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (get_checkins_by_days)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_signals (get_google_health_feature_state, health_personalization_allowed, is_personalization_active, resolve_active_health_signal)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, parse_timestamp_full)` (NEW)
    - `integrations.google_health.data_handlers (load_health_signals)` (NEW)
    - `integrations.google_health.personalization_rules (GUIDANCE_AVOID_NAG, GUIDANCE_AVOID_PRESSURE, GUIDANCE_GENTLE, GUIDANCE_LIGHT_MOVEMENT, GUIDANCE_LOW_EFFORT, GUIDANCE_REINFORCE, GUIDANCE_SHORT_WALK, GUIDANCE_SMALL_EXPECTATIONS, activity_effort_band)`
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `datetime (timedelta)`
    - `json`
    - `math`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/chatbot.py`
  - `ai/chat/wellness_status.py`
  - `ai/context/chatbot_context.py`
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `ai/fallback/checkin_summary.py`
  - `ai/fallback/coordinator.py`
  - `ai/fallback/envelope_summaries.py`
  - `ai/fallback/personalized.py`

**Dependency Changes**:
- Added: checkins.checkin_data_manager, core, core.error_handling, core.health_signals, core.time_utilities, integrations.google_health.data_handlers
- Removed: ai/chat/chatbot.py, ai/chat/wellness_status.py, ai/context/chatbot_context.py, ai/context/phraser.py, ai/context/service.py, ai/fallback/checkin_summary.py, ai/fallback/coordinator.py, ai/fallback/envelope_summaries.py, ai/fallback/personalized.py, collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/health_signals.py`
- **Purpose**: Core system module for health_signals
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_datetime_full, parse_timestamp_full)` (NEW)
    - `integrations.google_health.data_handlers (load_health_signals)`
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (timedelta)`
    - `typing (Any)`
- **Used by**:
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `ai/fallback/personalized.py`
  - `core/health_context_builder.py`
  - `core/message_pressure.py`
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.time_utilities
- Removed: ai/context/phraser.py, ai/context/service.py, ai/fallback/personalized.py, core/health_context_builder.py, core/message_pressure.py, integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/ids.py`
- **Purpose**: Core system module for ids
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
    - `uuid (NAMESPACE_URL, UUID, uuid5)`
- **Used by**:
  - `communication/command_handlers/notebook_handler.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `messages/message_data_manager.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: communication/command_handlers/notebook_handler.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/message_processing/flows/note_flow.py, communication/reminders/reminder_dispatcher.py, messages/message_data_manager.py, tasks/task_data_handlers.py, tasks/task_data_manager.py, tasks/task_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/launch_env.py`
- **Purpose**: Core system module for launch_env
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `os`
    - `pathlib (Path)`
    - `sys`
- **Used by**:
  - `core/headless_service.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: core/headless_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/logger.py`
- **Purpose**: Logging system configuration and management
- **Dependencies**:
  - **Local**:
    - `core.config` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (format_time_tuple)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `glob`
    - `gzip`
    - `json`
    - `logging`
    - `logging.handlers (RotatingFileHandler, TimedRotatingFileHandler)`
    - `os`
    - `pathlib (Path)`
    - `shutil`
    - `sys`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/chat/response_generator.py`
  - `ai/client/cache_manager.py`
  - `ai/client/openai_client.py`
  - `ai/context/chatbot_context.py`
  - `ai/context/history.py`
  - `ai/context/phraser.py`
  - `ai/fallback/__init__.py`
  - `ai/prompts/manager.py`
  - `checkins/analysis.py`
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_data_manager.py`
  - `checkins/checkin_dynamic_manager.py`
  - `communication/command_handlers/account_handler.py`
  - `communication/command_handlers/base_handler.py`
  - `communication/command_handlers/checkin_handler.py`
  - `communication/command_handlers/handler_registry.py`
  - `communication/command_handlers/health_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `communication/command_handlers/natural_language_handler.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/profile_handler.py`
  - `communication/command_handlers/schedule_handler.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/base/base_channel.py`
  - `communication/communication_channels/base/command_registry.py`
  - `communication/communication_channels/base/message_formatter.py`
  - `communication/communication_channels/base/rich_formatter.py`
  - `communication/communication_channels/discord/api_client.py`
  - `communication/communication_channels/discord/bot.py`
  - `communication/communication_channels/discord/events/connection_health.py`
  - `communication/communication_channels/discord/events/interaction_router.py`
  - `communication/communication_channels/discord/events/lifecycle.py`
  - `communication/communication_channels/discord/events/message_handler.py`
  - `communication/communication_channels/discord/events/message_reactions.py`
  - `communication/communication_channels/discord/onboarding/account_flow_handler.py`
  - `communication/communication_channels/discord/onboarding/welcome_handler.py`
  - `communication/communication_channels/discord/ui/checkin_view.py`
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/communication_channels/discord/ui/rich_delivery.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/communication_channels/discord/webhooks/handler.py`
  - `communication/communication_channels/discord/webhooks/server.py`
  - `communication/communication_channels/discord/webhooks/tunnel.py`
  - `communication/communication_channels/email/bot.py`
  - `communication/communication_channels/email/inbound_processor.py`
  - `communication/communication_channels/email/reply_context.py`
  - `communication/communication_channels/sms/server.py`
  - `communication/communication_channels/sms/twilio_transport.py`
  - `communication/communication_channels/website/inbox.py`
  - `communication/communication_channels/whatsapp/bot.py`
  - `communication/communication_channels/whatsapp/transport.py`
  - `communication/core/channel_monitor.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/core/factory.py`
  - `communication/core/retry_manager.py`
  - `communication/core/welcome_manager.py`
  - `communication/delivery/message_dispatcher.py`
  - `communication/delivery/recipient_resolver.py`
  - `communication/message_processing/action_plan_executor.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/conversation_flow_manager.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/message_processing/flow_message_dispatcher.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/flows/flow_control_mixin.py`
  - `communication/message_processing/flows/flow_state.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`
  - `communication/message_processing/interaction_manager.py`
  - `communication/message_processing/message_route_classifier.py`
  - `communication/message_processing/prefix_command_processor.py`
  - `communication/message_processing/response_enhancer.py`
  - `communication/message_processing/structured_command_dispatcher.py`
  - `communication/message_processing/task_phrase_parser.py`
  - `communication/reminders/checkin_prompt_dispatcher.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/admin_account_provisioning.py`
  - `core/auto_cleanup.py`
  - `core/billing.py`
  - `core/billing_notices.py`
  - `core/file_auditor.py`
  - `core/file_locking.py`
  - `core/file_operations.py`
  - `core/headless_service.py`
  - `core/health_signals.py`
  - `core/ids.py`
  - `core/natural_language_defaults.py`
  - `core/profile_v2_io.py`
  - `core/response_tracking.py`
  - `core/schedule_document_defaults.py`
  - `core/schedule_period_normalize.py`
  - `core/schedule_runtime.py`
  - `core/schedule_utilities.py`
  - `core/service.py`
  - `core/service_requests.py`
  - `core/service_utilities.py`
  - `core/tags.py`
  - `core/user_lookup.py`
  - `core/user_management.py`
  - `core/web_account_service.py`
  - `core/web_gateway_runtime.py`
  - `core/web_user_settings.py`
  - `integrations/google_health/auth.py`
  - `integrations/google_health/client.py`
  - `integrations/google_health/data_handlers.py`
  - `integrations/google_health/notifications.py`
  - `integrations/google_health/signal_builder.py`
  - `integrations/google_health/sync_manager.py`
  - `integrations/google_health/token_crypto.py`
  - `integrations/google_health/user_settings.py`
  - `messages/message_analytics.py`
  - `messages/message_data_manager.py`
  - `messages/message_reactions.py`
  - `run_headless_service.py`
  - `scheduler/health_sync_jobs.py`
  - `scheduler/health_sync_schedule.py`
  - `scheduler/jobs.py`
  - `scheduler/maintenance.py`
  - `scheduler/manager.py`
  - `scheduler/task_reminders.py`
  - `scheduler/user_timezone.py`
  - `storage/runtime_state_storage.py`
  - `storage/service_flag_storage.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_operations.py`
  - `storage/user_data_presets.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_user_info.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`
  - `storage/user_item_storage.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_effort.py`
  - `tasks/task_link_helpers.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reference.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_reminder_state.py`
  - `tasks/task_schemas.py`
  - `tasks/task_simplify.py`
  - `tasks/task_tag_helpers.py`
  - `tasks/task_validation.py`
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/admin_panel.py`
  - `ui/dialogs/category_management_dialog.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/dialogs/checkin_management_dialog.py`
  - `ui/dialogs/google_health_settings_dialog.py`
  - `ui/dialogs/message_editor_dialog.py`
  - `ui/dialogs/natural_language_settings_dialog.py`
  - `ui/dialogs/process_watcher_dialog.py`
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/dialogs/task_completion_dialog.py`
  - `ui/dialogs/task_crud_dialog.py`
  - `ui/dialogs/task_edit_dialog.py`
  - `ui/dialogs/task_management_dialog.py`
  - `ui/dialogs/user_analytics_dialog.py`
  - `ui/dialogs/user_profile_dialog.py`
  - `ui/period_row_management.py`
  - `ui/widgets/category_selection_widget.py`
  - `ui/widgets/channel_selection_widget.py`
  - `ui/widgets/checkin_settings_widget.py`
  - `ui/widgets/dynamic_list_container.py`
  - `ui/widgets/dynamic_list_field.py`
  - `ui/widgets/natural_language_settings_widget.py`
  - `ui/widgets/period_row_widget.py`
  - `ui/widgets/tag_widget.py`
  - `ui/widgets/task_settings_widget.py`
  - `ui/widgets/user_profile_settings_widget.py`
  - `user/context_manager.py`
  - `user/user_context.py`
  - `user/user_preferences.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.time_utilities
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/chat/response_generator.py, ai/client/cache_manager.py, ai/client/openai_client.py, ai/context/chatbot_context.py, ai/context/history.py, ai/context/phraser.py, ai/fallback/__init__.py, ai/prompts/manager.py, checkins/analysis.py, checkins/checkin_analytics.py, checkins/checkin_data_manager.py, checkins/checkin_dynamic_manager.py, communication/command_handlers/account_handler.py, communication/command_handlers/base_handler.py, communication/command_handlers/checkin_handler.py, communication/command_handlers/handler_registry.py, communication/command_handlers/health_handler.py, communication/command_handlers/interaction_handlers.py, communication/command_handlers/natural_language_handler.py, communication/command_handlers/notebook_handler.py, communication/command_handlers/profile_handler.py, communication/command_handlers/schedule_handler.py, communication/command_handlers/task_handler.py, communication/communication_channels/base/base_channel.py, communication/communication_channels/base/command_registry.py, communication/communication_channels/base/message_formatter.py, communication/communication_channels/base/rich_formatter.py, communication/communication_channels/discord/api_client.py, communication/communication_channels/discord/bot.py, communication/communication_channels/discord/events/connection_health.py, communication/communication_channels/discord/events/interaction_router.py, communication/communication_channels/discord/events/lifecycle.py, communication/communication_channels/discord/events/message_handler.py, communication/communication_channels/discord/events/message_reactions.py, communication/communication_channels/discord/onboarding/account_flow_handler.py, communication/communication_channels/discord/onboarding/welcome_handler.py, communication/communication_channels/discord/ui/checkin_view.py, communication/communication_channels/discord/ui/create_item_ui.py, communication/communication_channels/discord/ui/rich_delivery.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/communication_channels/discord/webhooks/handler.py, communication/communication_channels/discord/webhooks/server.py, communication/communication_channels/discord/webhooks/tunnel.py, communication/communication_channels/email/bot.py, communication/communication_channels/email/inbound_processor.py, communication/communication_channels/email/reply_context.py, communication/communication_channels/sms/server.py, communication/communication_channels/sms/twilio_transport.py, communication/communication_channels/website/inbox.py, communication/communication_channels/whatsapp/bot.py, communication/communication_channels/whatsapp/transport.py, communication/core/channel_monitor.py, communication/core/channel_orchestrator.py, communication/core/factory.py, communication/core/retry_manager.py, communication/core/welcome_manager.py, communication/delivery/message_dispatcher.py, communication/delivery/recipient_resolver.py, communication/message_processing/action_plan_executor.py, communication/message_processing/command_parser.py, communication/message_processing/conversation_flow_manager.py, communication/message_processing/email_reply_routing.py, communication/message_processing/flow_message_dispatcher.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/flows/flow_control_mixin.py, communication/message_processing/flows/flow_state.py, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py, communication/message_processing/interaction_manager.py, communication/message_processing/message_route_classifier.py, communication/message_processing/prefix_command_processor.py, communication/message_processing/response_enhancer.py, communication/message_processing/structured_command_dispatcher.py, communication/message_processing/task_phrase_parser.py, communication/reminders/checkin_prompt_dispatcher.py, communication/reminders/reminder_dispatcher.py, core/admin_account_provisioning.py, core/auto_cleanup.py, core/billing.py, core/billing_notices.py, core/file_auditor.py, core/file_locking.py, core/file_operations.py, core/headless_service.py, core/health_signals.py, core/ids.py, core/natural_language_defaults.py, core/profile_v2_io.py, core/response_tracking.py, core/schedule_document_defaults.py, core/schedule_period_normalize.py, core/schedule_runtime.py, core/schedule_utilities.py, core/service.py, core/service_requests.py, core/service_utilities.py, core/tags.py, core/user_lookup.py, core/user_management.py, core/web_account_service.py, core/web_gateway_runtime.py, core/web_user_settings.py, integrations/google_health/auth.py, integrations/google_health/client.py, integrations/google_health/data_handlers.py, integrations/google_health/notifications.py, integrations/google_health/signal_builder.py, integrations/google_health/sync_manager.py, integrations/google_health/token_crypto.py, integrations/google_health/user_settings.py, logging.handlers, messages/message_analytics.py, messages/message_data_manager.py, messages/message_reactions.py, run_headless_service.py, scheduler/health_sync_jobs.py, scheduler/health_sync_schedule.py, scheduler/jobs.py, scheduler/maintenance.py, scheduler/manager.py, scheduler/task_reminders.py, scheduler/user_timezone.py, storage/runtime_state_storage.py, storage/service_flag_storage.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_operations.py, storage/user_data_presets.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_summaries.py, storage/user_data_user_info.py, storage/user_data_validation.py, storage/user_data_write.py, storage/user_item_storage.py, tasks/task_breakdown.py, tasks/task_data_handlers.py, tasks/task_data_manager.py, tasks/task_effort.py, tasks/task_link_helpers.py, tasks/task_occurrence_skip.py, tasks/task_reference.py, tasks/task_reminder_snooze.py, tasks/task_reminder_state.py, tasks/task_schemas.py, tasks/task_simplify.py, tasks/task_tag_helpers.py, tasks/task_validation.py, ui/dialogs/account_creator_dialog.py, ui/dialogs/admin_panel.py, ui/dialogs/category_management_dialog.py, ui/dialogs/channel_management_dialog.py, ui/dialogs/checkin_management_dialog.py, ui/dialogs/google_health_settings_dialog.py, ui/dialogs/message_editor_dialog.py, ui/dialogs/natural_language_settings_dialog.py, ui/dialogs/process_watcher_dialog.py, ui/dialogs/schedule_editor_dialog.py, ui/dialogs/task_completion_dialog.py, ui/dialogs/task_crud_dialog.py, ui/dialogs/task_edit_dialog.py, ui/dialogs/task_management_dialog.py, ui/dialogs/user_analytics_dialog.py, ui/dialogs/user_profile_dialog.py, ui/period_row_management.py, ui/widgets/category_selection_widget.py, ui/widgets/channel_selection_widget.py, ui/widgets/checkin_settings_widget.py, ui/widgets/dynamic_list_container.py, ui/widgets/dynamic_list_field.py, ui/widgets/natural_language_settings_widget.py, ui/widgets/period_row_widget.py, ui/widgets/tag_widget.py, ui/widgets/task_settings_widget.py, ui/widgets/user_profile_settings_widget.py, user/context_manager.py, user/user_context.py, user/user_preferences.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Logging system configuration and management
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/message_pressure.py`
- **Purpose**: Core system module for message_pressure
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_service (recent_low_energy_cooldown, today_checkin_energy)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.health_signals (get_message_guidance)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_date_only, parse_timestamp_full)` (NEW)
    - `integrations.google_health.personalization_rules (build_scheduled_message_context_prefix)` (NEW)
    - `scheduler.user_timezone (user_local_now_naive)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `datetime`
    - `typing (Any)`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/web_user_settings.py`
  - `tasks/task_focus.py`

**Dependency Changes**:
- Added: checkins.checkin_service, core, core.error_handling, core.health_signals, core.time_utilities, integrations.google_health.personalization_rules, scheduler.user_timezone, tasks.task_data_handlers
- Removed: communication/core/channel_orchestrator.py, communication/reminders/reminder_dispatcher.py, core/web_user_settings.py, tasks/task_focus.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/natural_language_defaults.py`
- **Purpose**: Core system module for natural_language_defaults
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.resource_paths (shipped_resource_path)` (NEW)
    - `storage.user_data_write (update_user_preferences)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass, field)`
    - `datetime`
    - `json`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/natural_language_handler.py`
  - `communication/message_processing/task_phrase_parser.py`
  - `core/web_user_settings.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_service.py`
  - `ui/dialogs/natural_language_settings_dialog.py`
  - `ui/widgets/natural_language_settings_widget.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.resource_paths, storage.user_data_write, tasks.task_time_parsing
- Removed: collections.abc, communication/command_handlers/natural_language_handler.py, communication/message_processing/task_phrase_parser.py, core/web_user_settings.py, tasks/task_occurrence_skip.py, tasks/task_reminder_snooze.py, tasks/task_service.py, ui/dialogs/natural_language_settings_dialog.py, ui/widgets/natural_language_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/network_probe.py`
- **Purpose**: Core system module for network_probe
- **Dependencies**:
  - **Standard Library**:
    - `logging`
    - `socket`
    - `time`
- **Used by**:
  - `communication/core/channel_orchestrator.py`
  - `core/error_handling.py`

**Dependency Changes**:
- Removed: communication/core/channel_orchestrator.py, core/error_handling.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/pagination.py`
- **Purpose**: Core system module for pagination
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Sequence)`
    - `dataclasses (dataclass)`
    - `typing (Generic, TypeVar)`
- **Used by**:
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/task_handler.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: collections.abc, communication/command_handlers/notebook_handler.py, communication/command_handlers/task_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/profile_v2_io.py`
- **Purpose**: Core system module for profile_v2_io
- **Dependencies**:
  - **Local**:
    - `core (schedule_period_normalize)` (NEW)
    - `core.chat_interactions_document (build_chat_interactions_document)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_chat_interactions_v2_document, validate_context_v2_document, validate_preferences_v2_document, validate_schedules_v2_document, validate_tags_v2_document)` (NEW)
    - `core.time_format_constants (TIMESTAMP_FULL)` (NEW)
    - `core.time_utilities (format_timestamp, now_timestamp_full, parse_timestamp)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Literal)`
- **Used by**:
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `core/file_operations.py`
  - `core/response_tracking.py`
  - `core/schedule_document_defaults.py`
  - `core/schedule_runtime.py`
  - `core/tags.py`
  - `core/web_messages.py`
  - `core/web_user_settings.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`
  - `user/user_context.py`

**Dependency Changes**:
- Added: core, core.chat_interactions_document, core.error_handling, core.logger, core.profile_v2_schemas, core.time_format_constants, core.time_utilities, storage.user_data_v2_base
- Removed: ai/context/phraser.py, ai/context/service.py, core/file_operations.py, core/response_tracking.py, core/schedule_document_defaults.py, core/schedule_runtime.py, core/tags.py, core/web_messages.py, core/web_user_settings.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_validation.py, storage/user_data_write.py, user/user_context.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/profile_v2_schemas.py`
- **Purpose**: Core system module for profile_v2_schemas
- **Dependencies**:
  - **Local**:
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.time_utilities (parse_date_only, parse_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION, v2_schema_validation_error)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `importlib`
    - `re`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field, field_validator, model_validator)`
    - `pytz`
- **Used by**:
  - `core/profile_v2_io.py`
  - `storage/user_data_read.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_v2_envelopes.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`

**Dependency Changes**:
- Added: core.error_handling, core.time_utilities, storage.user_data_v2_base
- Removed: core/profile_v2_io.py, storage/user_data_read.py, storage/user_data_registry.py, storage/user_data_v2_envelopes.py, storage/user_data_validation.py, storage/user_data_write.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/resource_paths.py`
- **Purpose**: Core system module for resource_paths
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `pathlib (Path)`
- **Used by**:
  - `ai/prompts/manager.py`
  - `core/config.py`
  - `core/natural_language_defaults.py`
  - `core/tags.py`
  - `core/web_account_service.py`
  - `ui/ui_app_qt.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: ai/prompts/manager.py, core/config.py, core/natural_language_defaults.py, core/tags.py, core/web_account_service.py, ui/ui_app_qt.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/response_tracking.py`
- **Purpose**: Tracks user responses and interactions
- **Dependencies**:
  - **Local**:
    - `ai.context.lifecycle (clear_user_ai_state)` (NEW)
    - `checkins.checkin_data_manager (get_recent_checkins, store_checkin_response)`
    - `core (get_user_data)` (NEW)
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (get_user_file_path, load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (prepare_profile_raw_on_load, wrap_chat_interactions_for_save)` (NEW)
    - `core.time_utilities (now_timestamp_full, timestamp_sort_key_from_dict)` (NEW)
    - `core.user_lifecycle (is_user_deleted, user_lifecycle_lock)` (NEW)
    - `messages.message_data_manager (is_automated_messages_enabled)`
  - **Standard Library**:
    - `__future__ (annotations)`
    - `hashlib`
    - `json`
    - `os`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/context/service.py`
  - `ai/fallback/data_access.py`
  - `communication/communication_channels/website/inbox.py`
  - `core/web_privacy.py`
  - `storage/user_data_summaries.py`
  - `tasks/task_reference.py`

**Dependency Changes**:
- Added: ai.context.lifecycle, core, core.config, core.error_handling, core.file_operations, core.logger, core.profile_v2_io, core.time_utilities, core.user_lifecycle
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/context/service.py, ai/fallback/data_access.py, communication/communication_channels/website/inbox.py, core/web_privacy.py, storage/user_data_summaries.py, tasks/task_reference.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Tracks user responses and interactions
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/schedule_document_defaults.py`
- **Purpose**: Core system module for schedule_document_defaults
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.schedule_period_normalize (create_default_schedule_periods, migrate_legacy_schedules_structure)` (NEW)
    - `storage.user_data_read (get_user_data)`
    - `storage.user_data_registry (_get_user_data__load_schedules, _save_user_data__save_schedules)`
- **Used by**:
  - `core/user_management.py`
  - `storage/user_data_write.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.profile_v2_io, core.schedule_period_normalize
- Removed: core/user_management.py, storage/user_data_write.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/schedule_period_normalize.py`
- **Purpose**: Core system module for schedule_period_normalize
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `core/schedule_document_defaults.py`
  - `core/web_user_settings.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: core/schedule_document_defaults.py, core/web_user_settings.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/schedule_runtime.py`
- **Purpose**: Schedule management and time period handling
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_schedules)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.service_requests (create_reschedule_request)` (NEW)
    - `core.time_utilities (TIME_ONLY_MINUTE, format_timestamp, now_datetime_full, parse_time_only_minute)` (NEW)
    - `user.user_context (UserContext)`
  - **Standard Library**:
    - `calendar`
    - `contextlib`
    - `datetime`
    - `re`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/schedule_handler.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/message_dispatcher.py`
  - `core/web_user_settings.py`
  - `messages/message_service.py`
  - `scheduler/manager.py`
  - `scheduler/task_reminders.py`
  - `ui/dialogs/category_management_dialog.py`
  - `ui/dialogs/checkin_management_dialog.py`
  - `ui/dialogs/message_editor_dialog.py`
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/dialogs/task_management_dialog.py`
  - `ui/period_row_management.py`
  - `ui/widgets/period_row_widget.py`
  - `user/user_preferences.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.profile_v2_io, core.service_requests, core.time_utilities
- Removed: communication/command_handlers/schedule_handler.py, communication/core/channel_orchestrator.py, communication/delivery/message_dispatcher.py, core/web_user_settings.py, messages/message_service.py, scheduler/manager.py, scheduler/task_reminders.py, ui/dialogs/category_management_dialog.py, ui/dialogs/checkin_management_dialog.py, ui/dialogs/message_editor_dialog.py, ui/dialogs/schedule_editor_dialog.py, ui/dialogs/task_management_dialog.py, ui/period_row_management.py, ui/widgets/period_row_widget.py, user/user_preferences.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Schedule management and time period handling
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/schedule_utilities.py`
- **Purpose**: Core system module for schedule_utilities
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_format_constants (DATE_DISPLAY_WEEKDAY)` (NEW)
    - `core.time_utilities (TIME_ONLY_MINUTE, format_timestamp, now_datetime_full, parse_time_only_minute)` (NEW)
  - **Standard Library**:
    - `datetime`
- **Used by**:
  - `ai/context/service.py`
  - `user/user_context.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_format_constants, core.time_utilities
- Removed: ai/context/service.py, user/user_context.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/service.py`
- **Purpose**: Main service orchestration and management
- **Dependencies**:
  - **Local**:
    - `communication.core.channel_orchestrator (CommunicationManager)`
    - `core.auto_cleanup (auto_cleanup_if_needed, cleanup_data_directory, cleanup_tests_data_directory)` (NEW)
    - `core.config` (NEW)
    - `core.error_handling (CommunicationError, ConfigurationError, FileOperationError, SchedulerError, handle_errors)` (NEW)
    - `core.file_auditor (start_auditor, stop_auditor)` (NEW)
    - `core.file_operations (verify_file_access)` (NEW)
    - `core.logger (force_restart_logging, get_component_logger, setup_logging)` (NEW)
    - `core.service_requests` (NEW)
    - `core.service_utilities (get_flags_dir)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_timestamp_full)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `core.web_gateway_runtime (WebGatewayRuntime)` (NEW)
    - `messages.message_data_manager (is_ai_generated_message_category)` (NEW)
    - `scheduler.manager (SchedulerManager, set_scheduler_delivery_factory)`
    - `scheduler.runtime_access (clear_scheduler_manager, get_scheduler_manager, set_scheduler_manager)` (NEW)
    - `storage.user_data_read (get_user_data)`
  - **Standard Library**:
    - `atexit`
    - `logging`
    - `os`
    - `pathlib (Path)`
    - `re`
    - `signal`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `psutil`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.auto_cleanup, core.config, core.error_handling, core.file_auditor, core.file_operations, core.logger, core.service_requests, core.service_utilities, core.time_utilities, core.user_management, core.web_gateway_runtime, messages.message_data_manager, scheduler.runtime_access

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Main service orchestration and management
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/service_requests.py`
- **Purpose**: Main service orchestration and management
- **Dependencies**:
  - **Local**:
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.delivery (ServiceRequestDeliveryPort)` (NEW)
    - `core.error_handling (FileOperationError, ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.service_utilities (get_flags_dir, is_service_running)` (NEW)
    - `core.time_utilities (now_timestamp_filename, now_timestamp_full)` (NEW)
    - `storage.service_flag_storage (read_service_flag_json, write_service_flag_json)`
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `contextlib`
    - `dataclasses (dataclass)`
    - `os`
    - `pathlib (Path)`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `core/schedule_runtime.py`
  - `core/service.py`
  - `core/web_user_settings.py`
  - `ui/dialogs/schedule_editor_dialog.py`

**Dependency Changes**:
- Added: communication.message_processing.conversation_flow_manager, core, core.delivery, core.error_handling, core.logger, core.service_utilities, core.time_utilities
- Removed: collections.abc, core/schedule_runtime.py, core/service.py, core/web_user_settings.py, ui/dialogs/schedule_editor_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/service_utilities.py`
- **Purpose**: Main service orchestration and management
- **Dependencies**:
  - **Local**:
    - `core.config (SCHEDULER_INTERVAL)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `os`
    - `pathlib (Path)`
    - `time`
  - **Third-party**:
    - `psutil`
- **Used by**:
  - `core/headless_service.py`
  - `core/service.py`
  - `core/service_requests.py`
  - `core/web_account_service.py`
  - `core/web_user_settings.py`
  - `ui/dialogs/process_watcher_dialog.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger
- Removed: core/headless_service.py, core/service.py, core/service_requests.py, core/web_account_service.py, core/web_user_settings.py, ui/dialogs/process_watcher_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: Utility functions for service operations
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/sms_enrollment.py`
- **Purpose**: Core system module for sms_enrollment
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `core (config, get_user_data, update_user_account)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
- **Used by**:
  - `communication/communication_channels/sms/twilio_transport.py`
  - `core/web_sms.py`
  - `core/web_user_settings.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/widgets/channel_selection_widget.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, core, core.channel_access, core.error_handling, storage.sms_state
- Removed: communication/communication_channels/sms/twilio_transport.py, core/web_sms.py, core/web_user_settings.py, ui/dialogs/channel_management_dialog.py, ui/widgets/channel_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/tags.py`
- **Purpose**: Core system module for tags
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir, get_user_file_path)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (is_profile_v2_envelope, prepare_profile_raw_on_load, wrap_profile_document_for_save)` (NEW)
    - `core.resource_paths (shipped_resource_path)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `json`
    - `pathlib (Path)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/notebook_handler.py`
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/task_phrase_parser.py`
  - `core/web_notes.py`
  - `core/web_tasks.py`
  - `storage/user_data_registry.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_tag_helpers.py`
  - `ui/widgets/tag_widget.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.profile_v2_io, core.resource_paths, core.time_utilities
- Removed: communication/command_handlers/notebook_handler.py, communication/communication_channels/discord/ui/create_item_ui.py, communication/message_processing/command_parser.py, communication/message_processing/flows/note_flow.py, communication/message_processing/task_phrase_parser.py, core/web_notes.py, core/web_tasks.py, storage/user_data_registry.py, tasks/task_data_manager.py, tasks/task_tag_helpers.py, ui/widgets/tag_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/time_format_constants.py`
- **Purpose**: Core system module for time_format_constants
- **Dependencies**: None (no imports)
- **Used by**:
  - `ai/context/service.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/message_processing/user_suggestions.py`
  - `core/profile_v2_io.py`
  - `core/schedule_utilities.py`
  - `core/time_utilities.py`
  - `integrations/google_health/auth.py`

**Dependency Changes**:
- Removed: ai/context/service.py, communication/command_handlers/notebook_handler.py, communication/message_processing/user_suggestions.py, core/profile_v2_io.py, core/schedule_utilities.py, core/time_utilities.py, integrations/google_health/auth.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/time_utilities.py`
- **Purpose**: Core system module for time_utilities
- **Dependencies**:
  - **Local**:
    - `core.time_format_constants (DATETIME_DISPLAY_FOR_AI, DATE_ONLY, EXTERNAL_TIMESTAMP_VARIANTS, TIMESTAMP_FILENAME, TIMESTAMP_FULL, TIMESTAMP_MINUTE, TIMESTAMP_WITH_MICROSECONDS, TIME_COMPACT_HOUR_MINUTE, TIME_ONLY_MINUTE, TIME_ONLY_SECOND)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable, Iterable)`
    - `datetime (datetime, timezone)`
    - `functools`
    - `logging`
    - `re`
    - `time`
    - `typing (Literal, TypeVar, cast)`
  - **Third-party**:
    - `pytz`
- **Used by**:
  - `ai/context/history.py`
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `checkins/analysis.py`
  - `checkins/checkin_analytics.py`
  - `checkins/checkin_data_manager.py`
  - `checkins/checkin_schemas.py`
  - `checkins/checkin_service.py`
  - `communication/command_handlers/notebook_handler.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/email/reply_context.py`
  - `communication/communication_channels/website/inbox.py`
  - `communication/communication_channels/whatsapp/transport.py`
  - `communication/core/channel_monitor.py`
  - `communication/core/retry_manager.py`
  - `communication/core/welcome_manager.py`
  - `communication/message_processing/flows/checkin_flow.py`
  - `communication/message_processing/flows/flow_command_helpers.py`
  - `communication/message_processing/flows/flow_state.py`
  - `communication/message_processing/flows/note_flow.py`
  - `communication/message_processing/flows/task_flow.py`
  - `communication/message_processing/user_suggestions.py`
  - `core/auto_cleanup.py`
  - `core/billing.py`
  - `core/billing_notices.py`
  - `core/chat_interactions_document.py`
  - `core/error_handling.py`
  - `core/file_operations.py`
  - `core/health_context_builder.py`
  - `core/health_signals.py`
  - `core/logger.py`
  - `core/message_pressure.py`
  - `core/profile_v2_io.py`
  - `core/profile_v2_schemas.py`
  - `core/response_tracking.py`
  - `core/schedule_runtime.py`
  - `core/schedule_utilities.py`
  - `core/service.py`
  - `core/service_requests.py`
  - `core/tags.py`
  - `core/user_management.py`
  - `core/web_account_service.py`
  - `core/web_tasks.py`
  - `core/web_user_settings.py`
  - `integrations/google_health/auth.py`
  - `integrations/google_health/client.py`
  - `integrations/google_health/data_handlers.py`
  - `integrations/google_health/signal_builder.py`
  - `integrations/google_health/sync_manager.py`
  - `messages/message_data_manager.py`
  - `messages/message_schemas.py`
  - `scheduler/health_sync_schedule.py`
  - `scheduler/maintenance.py`
  - `scheduler/manager.py`
  - `scheduler/task_reminders.py`
  - `scheduler/user_timezone.py`
  - `storage/pilot_activity.py`
  - `storage/sms_state.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_registry.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_v2_base.py`
  - `storage/user_data_validation.py`
  - `storage/whatsapp_state.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_focus.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reference.py`
  - `tasks/task_reminder_deferrals.py`
  - `tasks/task_reminder_delivery.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_reminder_state.py`
  - `tasks/task_schemas.py`
  - `tasks/task_service.py`
  - `tasks/task_validation.py`
  - `ui/dialogs/message_editor_dialog.py`
  - `ui/dialogs/process_watcher_dialog.py`
  - `ui/dialogs/user_profile_dialog.py`
  - `ui/generate_ui_files.py`
  - `user/context_manager.py`

**Dependency Changes**:
- Added: core.time_format_constants
- Removed: ai/context/history.py, ai/context/phraser.py, ai/context/service.py, checkins/analysis.py, checkins/checkin_analytics.py, checkins/checkin_data_manager.py, checkins/checkin_schemas.py, checkins/checkin_service.py, collections.abc, communication/command_handlers/notebook_handler.py, communication/command_handlers/task_handler.py, communication/communication_channels/email/reply_context.py, communication/communication_channels/website/inbox.py, communication/communication_channels/whatsapp/transport.py, communication/core/channel_monitor.py, communication/core/retry_manager.py, communication/core/welcome_manager.py, communication/message_processing/flows/checkin_flow.py, communication/message_processing/flows/flow_command_helpers.py, communication/message_processing/flows/flow_state.py, communication/message_processing/flows/note_flow.py, communication/message_processing/flows/task_flow.py, communication/message_processing/user_suggestions.py, core/auto_cleanup.py, core/billing.py, core/billing_notices.py, core/chat_interactions_document.py, core/error_handling.py, core/file_operations.py, core/health_context_builder.py, core/health_signals.py, core/logger.py, core/message_pressure.py, core/profile_v2_io.py, core/profile_v2_schemas.py, core/response_tracking.py, core/schedule_runtime.py, core/schedule_utilities.py, core/service.py, core/service_requests.py, core/tags.py, core/user_management.py, core/web_account_service.py, core/web_tasks.py, core/web_user_settings.py, integrations/google_health/auth.py, integrations/google_health/client.py, integrations/google_health/data_handlers.py, integrations/google_health/signal_builder.py, integrations/google_health/sync_manager.py, messages/message_data_manager.py, messages/message_schemas.py, run_stripe_rehearsal.py, scheduler/health_sync_schedule.py, scheduler/maintenance.py, scheduler/manager.py, scheduler/task_reminders.py, scheduler/user_timezone.py, storage/pilot_activity.py, storage/sms_state.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_registry.py, storage/user_data_summaries.py, storage/user_data_v2_base.py, storage/user_data_validation.py, storage/whatsapp_state.py, tasks/task_breakdown.py, tasks/task_data_handlers.py, tasks/task_data_manager.py, tasks/task_focus.py, tasks/task_occurrence_skip.py, tasks/task_reference.py, tasks/task_reminder_deferrals.py, tasks/task_reminder_delivery.py, tasks/task_reminder_snooze.py, tasks/task_reminder_state.py, tasks/task_schemas.py, tasks/task_service.py, tasks/task_validation.py, ui/dialogs/message_editor_dialog.py, ui/dialogs/process_watcher_dialog.py, ui/dialogs/user_profile_dialog.py, ui/generate_ui_files.py, user/context_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/ui_management.py`
- **Purpose**: UI management and widget utilities
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/period_row_management.py`
  - `ui/widgets/checkin_settings_widget.py`
  - `ui/widgets/task_settings_widget.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: collections.abc, ui/dialogs/schedule_editor_dialog.py, ui/period_row_management.py, ui/widgets/checkin_settings_widget.py, ui/widgets/task_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
**Enhanced Purpose**: UI management and widget utilities
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/user_identity.py`
- **Purpose**: Core system module for user_identity
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/account_handler.py`
  - `communication/command_handlers/interaction_handlers.py`
  - `ui/admin_actions.py`
  - `ui/dialogs/user_analytics_dialog.py`
  - `ui/user_list_provider.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/command_handlers/account_handler.py, communication/command_handlers/interaction_handlers.py, ui/admin_actions.py, ui/dialogs/user_analytics_dialog.py, ui/user_list_provider.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/user_lifecycle.py`
- **Purpose**: Core system module for user_lifecycle
- **Dependencies**:
  - **Local**:
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections (defaultdict)`
    - `threading`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/website/inbox.py`
  - `communication/message_processing/interaction_manager.py`
  - `core/response_tracking.py`
  - `core/user_management.py`
  - `core/web_privacy.py`
  - `storage/user_data_backup.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/communication_channels/website/inbox.py, communication/message_processing/interaction_manager.py, core/response_tracking.py, core/user_management.py, core/web_privacy.py, storage/user_data_backup.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/user_lookup.py`
- **Purpose**: Centralized user data access and management
- **Dependencies**:
  - **Local**:
    - `core.config (BASE_DATA_DIR)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_locking (safe_json_read)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `storage.user_data_read (get_user_data)`
  - **Standard Library**:
    - `pathlib (Path)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_locking, core.logger, core.user_management

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/user_management.py`
- **Purpose**: Centralized user data access and management
- **Dependencies**:
  - **Local**:
    - `core.billing (new_account_billing)` (NEW)
    - `core.config (_normalize_path, core.config)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_document_defaults (ensure_category_has_default_schedule)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `core.user_lifecycle (mark_user_created)` (NEW)
    - `storage.user_data_read (get_user_data)`
    - `storage.user_data_write (save_user_data)`
  - **Standard Library**:
    - `importlib`
    - `os`
    - `pathlib (Path)`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/communication_channels/sms/bot.py`
  - `core/service.py`
  - `core/user_lookup.py`
  - `integrations/google_health/sync_manager.py`
  - `storage/user_data_index.py`
  - `storage/user_data_summaries.py`

**Dependency Changes**:
- Added: core.billing, core.config, core.error_handling, core.logger, core.schedule_document_defaults, core.time_utilities, core.user_lifecycle
- Removed: communication/communication_channels/discord/ui/task_reminder_view.py, communication/communication_channels/sms/bot.py, core/service.py, core/user_lookup.py, integrations/google_health/sync_manager.py, storage/user_data_index.py, storage/user_data_summaries.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_account_service.py`
- **Purpose**: Main service orchestration and management
- **Dependencies**:
  - **Local**:
    - `ai.context.lifecycle (clear_user_ai_state)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `communication.message_processing.flows.flow_constants (FLOW_CHECKIN)` (NEW)
    - `core (config, create_new_user, get_all_user_ids, get_user_data, save_user_data_transaction, update_user_account)` (NEW)
    - `core.billing (StripeAPIError, StripeBillingClient, StripeWebhookError, account_billing_summary, local_status_for_stripe, subscription_price_plan)` (NEW)
    - `core.error_handling (CommunicationError, ConfigurationError, DataError, ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.resource_paths (shipped_website_path)` (NEW)
    - `core.service_utilities (get_flags_dir)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
    - `core.web_assets (register_asset_routes)` (NEW)
    - `core.web_chat (register_chat_routes)` (NEW)
    - `core.web_checkins (register_checkin_routes)` (NEW)
    - `core.web_health (register_health_routes)` (NEW)
    - `core.web_messages (register_message_routes)` (NEW)
    - `core.web_notes (note_view, register_notes_routes)` (NEW)
    - `core.web_privacy (register_privacy_routes)` (NEW)
    - `core.web_settings (register_settings_routes)` (NEW)
    - `core.web_sms (register_sms_routes)` (NEW)
    - `core.web_tasks (register_task_routes, task_view)` (NEW)
    - `core.web_user_settings (SettingsSaveResult, remember_setup_complete, save_settings, settings_options)` (NEW)
    - `core.web_whatsapp (register_whatsapp_routes)` (NEW)
    - `notebook.notebook_data_manager (list_recent)` (NEW)
    - `storage.service_flag_storage (write_service_flag_json)` (NEW)
    - `storage.user_data_backup (delete_user_completely)` (NEW)
    - `storage.user_data_operations (export_user_data)` (NEW)
    - `tasks.task_service (load_active_tasks, load_completed_tasks)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `base64`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass)`
    - `datetime (timedelta)`
    - `email.message (EmailMessage)`
    - `hashlib`
    - `json`
    - `pathlib (Path)`
    - `re`
    - `secrets`
    - `smtplib`
    - `ssl`
    - `time`
    - `urllib.parse (urlencode, urlsplit)`
    - `weakref (WeakValueDictionary)`
    - `zoneinfo (ZoneInfo, ZoneInfoNotFoundError)`
  - **Third-party**:
    - `aiohttp (aiohttp, web)`
- **Used by**:
  - `core/web_gateway_runtime.py`
  - `run_headless_service.py`

**Dependency Changes**:
- Added: ai.context.lifecycle, communication.message_processing.conversation_flow_manager, communication.message_processing.flows.flow_constants, core, core.billing, core.error_handling, core.logger, core.resource_paths, core.service_utilities, core.time_utilities, core.web_assets, core.web_chat, core.web_checkins, core.web_health, core.web_messages, core.web_notes, core.web_privacy, core.web_settings, core.web_sms, core.web_tasks, core.web_user_settings, core.web_whatsapp, notebook.notebook_data_manager, storage.service_flag_storage, storage.user_data_backup, storage.user_data_operations, tasks.task_service
- Removed: collections.abc, core/web_gateway_runtime.py, email.message, run_headless_service.py, run_stripe_rehearsal.py, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_assets.py`
- **Purpose**: Core system module for web_assets
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_chat.py`
- **Purpose**: Core system module for web_chat
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.website.inbox (append_website_chat_exchange, list_home_conversation, list_website_messages)` (NEW)
    - `communication.message_processing.interaction_manager (handle_user_message)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `messages.message_reactions (apply_message_reaction)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: communication.communication_channels.website.inbox, communication.message_processing.interaction_manager, core.error_handling, messages.message_reactions
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_checkins.py`
- **Purpose**: Core system module for web_checkins
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (is_user_checkins_enabled)` (NEW)
    - `checkins.checkin_service (get_checkin_start_status, today_checkin_energy)` (NEW)
    - `communication.message_processing.conversation_flow_manager (conversation_manager)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: checkins.checkin_data_manager, checkins.checkin_service, communication.message_processing.conversation_flow_manager, core.error_handling
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_gateway_runtime.py`
- **Purpose**: Core system module for web_gateway_runtime
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.web_account_service (create_web_app)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `concurrent.futures (Future)`
    - `contextlib (suppress)`
    - `threading (Thread)`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/service.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.web_account_service
- Removed: concurrent.futures, core/service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_health.py`
- **Purpose**: Core system module for web_health
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `integrations.google_health.user_settings (delete_health_integration, enable_health_integration, get_connect_authorization_url, get_connect_readiness, get_health_integration_status, pause_health_integration, run_connect_flow_async, sync_health_integration)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling, integrations.google_health.user_settings
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_messages.py`
- **Purpose**: Core system module for web_messages
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `messages.message_data_manager (add_message, delete_message, edit_message, is_ai_generated_message_category, load_user_messages)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `secrets`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.profile_v2_io, messages.message_data_manager
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_notes.py`
- **Purpose**: Core system module for web_notes
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.tags (get_user_tags, normalize_tags)` (NEW)
    - `notebook (notebook_data_manager)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.tags, notebook
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_privacy.py`
- **Purpose**: Core system module for web_privacy
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.website.inbox (clear_website_chat_turns)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.response_tracking (clear_chat_memory, list_chat_memory, update_chat_memory)` (NEW)
    - `core.user_lifecycle (is_user_deleted, user_lifecycle_lock)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: communication.communication_channels.website.inbox, core.error_handling, core.response_tracking, core.user_lifecycle
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_settings.py`
- **Purpose**: Core system module for web_settings
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_analytics (CheckinAnalytics)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.web_user_settings (build_settings_updates, settings_snapshot)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `json`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: checkins.checkin_analytics, core.error_handling, core.web_user_settings
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_sms.py`
- **Purpose**: Core system module for web_sms
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.sms_enrollment (begin_sms_enrollment, connect_sms, sms_available, sms_user_for_phone)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core, core.channel_access, core.error_handling, core.sms_enrollment, storage.sms_state
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_tasks.py`
- **Purpose**: Core system module for web_tasks
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.tags (get_user_tags, normalize_tag)` (NEW)
    - `core.time_utilities (parse_date_only, parse_time_only_minute)` (NEW)
    - `tasks.task_breakdown (add_task_subtasks, detach_task_step, suggest_breakdown)` (NEW)
    - `tasks.task_data_handlers (add_tags_to_active_tasks, load_active_tasks, load_completed_tasks)` (NEW)
    - `tasks.task_data_manager (get_task_by_id)` (NEW)
    - `tasks.task_effort (estimate_task_efforts)` (NEW)
    - `tasks.task_focus (choose_task_focus_for_user)` (NEW)
    - `tasks.task_occurrence_skip (skip_task_occurrence)` (NEW)
    - `tasks.task_reminder_deferrals (reminder_deferral_count)` (NEW)
    - `tasks.task_reminder_snooze (snooze_task_reminder)` (NEW)
    - `tasks.task_schemas (VALID_PRIORITIES)` (NEW)
    - `tasks.task_service (complete_task, create_task, delete_task, get_tasks_due_soon, list_task_templates, load_active_tasks, load_completed_tasks, restore_task, update_task)` (NEW)
    - `tasks.task_simplify (simplify_task)` (NEW)
    - `tasks.task_tag_helpers (is_valid_normalized_task_tag, sanitize_task_tags)` (NEW)
  - **Standard Library**:
    - `asyncio`
    - `functools (partial)`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.tags, core.time_utilities, tasks.task_breakdown, tasks.task_data_handlers, tasks.task_data_manager, tasks.task_effort, tasks.task_focus, tasks.task_occurrence_skip, tasks.task_reminder_deferrals, tasks.task_reminder_snooze, tasks.task_schemas, tasks.task_service, tasks.task_simplify, tasks.task_tag_helpers
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_user_settings.py`
- **Purpose**: Core system module for web_user_settings
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_dynamic_manager (dynamic_checkin_manager)` (NEW)
    - `checkins.checkin_schemas (DEFAULT_MAX_QUESTIONS, DEFAULT_MIN_QUESTIONS)` (NEW)
    - `core (get_user_data, save_user_data_transaction)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.message_pressure (message_pressure_settings_from_preferences)` (NEW)
    - `core.natural_language_defaults (NaturalLanguageDefaults, natural_language_defaults_to_preferences_dict)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.schedule_period_normalize (category_uses_all_day_window, create_default_schedule_periods)` (NEW)
    - `core.schedule_runtime (clear_schedule_periods_cache)` (NEW)
    - `core.service_requests (create_reschedule_request)` (NEW)
    - `core.service_utilities (is_service_running)` (NEW)
    - `core.sms_enrollment (sms_available, sms_user_for_phone)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `core.whatsapp_enrollment (whatsapp_available, whatsapp_user_for_phone)` (NEW)
    - `messages.message_data_manager (ensure_user_message_files, get_message_categories)` (NEW)
    - `storage.user_data_validation (validate_schedule_periods)` (NEW)
    - `tasks (setup_default_task_tags)` (NEW)
    - `tasks.task_templates (normalize_custom_task_templates)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `copy`
    - `dataclasses (dataclass)`
    - `datetime (date, datetime)`
    - `hashlib`
    - `json`
    - `re`
  - **Third-party**:
    - `pytz`
- **Used by**:
  - `core/web_account_service.py`
  - `core/web_settings.py`

**Dependency Changes**:
- Added: checkins.checkin_dynamic_manager, checkins.checkin_schemas, core, core.channel_access, core.error_handling, core.logger, core.message_pressure, core.natural_language_defaults, core.profile_v2_io, core.schedule_period_normalize, core.schedule_runtime, core.service_requests, core.service_utilities, core.sms_enrollment, core.time_utilities, core.whatsapp_enrollment, messages.message_data_manager, storage.user_data_validation, tasks, tasks.task_templates, tasks.task_time_parsing
- Removed: core/web_account_service.py, core/web_settings.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/web_whatsapp.py`
- **Purpose**: Core system module for web_whatsapp
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.whatsapp_enrollment (begin_whatsapp_enrollment, connect_whatsapp, disconnect_whatsapp, whatsapp_available, whatsapp_user_for_phone)` (NEW)
    - `storage.whatsapp_state (WhatsAppState)` (NEW)
  - **Standard Library**:
    - `asyncio`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**:
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core, core.channel_access, core.error_handling, core.whatsapp_enrollment, storage.whatsapp_state
- Removed: core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `core/whatsapp_enrollment.py`
- **Purpose**: Core system module for whatsapp_enrollment
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `core (config, get_user_data, update_user_account)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `storage.whatsapp_state (WhatsAppState)` (NEW)
- **Used by**:
  - `communication/communication_channels/whatsapp/transport.py`
  - `core/web_user_settings.py`
  - `core/web_whatsapp.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/widgets/channel_selection_widget.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, core, core.channel_access, core.error_handling, storage.whatsapp_state
- Removed: communication/communication_channels/whatsapp/transport.py, core/web_user_settings.py, core/web_whatsapp.py, ui/dialogs/channel_management_dialog.py, ui/widgets/channel_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `integrations/`

#### `integrations/__init__.py`
- **Purpose**: Module for integrations/__init__.py
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/__init__.py`
- **Purpose**: Module for integrations/google_health/__init__.py
- **Dependencies**:
  - **Local**:
    - `integrations.google_health.sync_manager (sync_user_health_data)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: integrations.google_health.sync_manager

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/auth.py`
- **Purpose**: Test-related module
- **Dependencies**:
  - **Local**:
    - `core.config (GOOGLE_HEALTH_CLIENT_ID, GOOGLE_HEALTH_CLIENT_SECRET, GOOGLE_HEALTH_OAUTH_CALLBACK_TIMEOUT_SECONDS, GOOGLE_HEALTH_REDIRECT_URI, GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES, get_google_health_oauth_scopes)` (NEW)
    - `core.error_handling (CommunicationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_format_constants (TIMESTAMP_FULL)` (NEW)
    - `core.time_utilities (format_timestamp, now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
    - `integrations.google_health.client (get_verified_health_user_id)` (NEW)
    - `integrations.google_health.data_handlers (load_auth, save_auth)` (NEW)
    - `integrations.google_health.testing (is_google_health_testing_mode)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `datetime (timedelta)`
    - `http.server (BaseHTTPRequestHandler, HTTPServer)`
    - `json`
    - `threading`
    - `typing (Any)`
    - `urllib.parse`
  - **Third-party**:
    - `requests`
- **Used by**:
  - `integrations/google_health/sync_manager.py`
  - `integrations/google_health/user_settings.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, core.time_format_constants, core.time_utilities, integrations.google_health.client, integrations.google_health.data_handlers, integrations.google_health.testing
- Removed: collections.abc, http.server, integrations/google_health/sync_manager.py, integrations/google_health/user_settings.py, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/client.py`
- **Purpose**: Test-related module
- **Dependencies**:
  - **Local**:
    - `core.config (GOOGLE_HEALTH_API_BASE_URL)` (NEW)
    - `core.error_handling (CommunicationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (format_timestamp, now_datetime_utc, now_timestamp_full)` (NEW)
    - `integrations.google_health.schemas (DailySummaryModel, SleepStagesSummaryModel)` (NEW)
    - `integrations.google_health.testing (is_google_health_testing_mode)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `contextlib (contextmanager, suppress)`
    - `contextvars (ContextVar)`
    - `dataclasses (dataclass)`
    - `datetime (date, datetime, timedelta, timezone)`
    - `re`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `requests`
- **Used by**:
  - `integrations/google_health/auth.py`
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, core.time_utilities, integrations.google_health.schemas, integrations.google_health.testing
- Removed: collections.abc, integrations/google_health/auth.py, integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/data_handlers.py`
- **Purpose**: Module for integrations/google_health/data_handlers.py
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `integrations.google_health.schemas (AUTH_FILENAME, DAILY_SUMMARIES_FILENAME, DailySummariesCollectionModel, GoogleHealthAuthModel, HEALTH_SIGNALS_FILENAME, HealthSignalsCollectionModel, SYNC_STATE_FILENAME, SyncStateModel, empty_auth_document, empty_daily_summaries_document, empty_health_signals_document, empty_sync_state_document)` (NEW)
    - `integrations.google_health.token_crypto (prepare_auth_for_storage, prepare_auth_for_use)` (NEW)
    - `storage.user_id (is_valid_user_id)` (NEW)
    - `storage.user_item_storage (ensure_user_subdir, get_user_subdir_path, load_user_json_file, save_user_json_file)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `shutil`
    - `typing (Any)`
- **Used by**:
  - `core/health_context_builder.py`
  - `core/health_signals.py`
  - `integrations/google_health/auth.py`
  - `integrations/google_health/sync_manager.py`
  - `integrations/google_health/user_settings.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities, integrations.google_health.schemas, integrations.google_health.token_crypto, storage.user_id, storage.user_item_storage
- Removed: core/health_context_builder.py, core/health_signals.py, integrations/google_health/auth.py, integrations/google_health/sync_manager.py, integrations/google_health/user_settings.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/notifications.py`
- **Purpose**: Test-related module
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.website.inbox (deliver_to_website)` (NEW)
    - `communication.core.channel_orchestrator (CommunicationManager)` (NEW)
    - `communication.core.message_send_result (CHANNEL_SEND_UNCONFIRMED)` (NEW)
    - `communication.delivery.recipient_resolver (RecipientResolver)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `integrations.google_health.testing (is_google_health_testing_mode)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
- **Used by**:
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: communication.communication_channels.website.inbox, communication.core.channel_orchestrator, communication.core.message_send_result, communication.delivery.recipient_resolver, core, core.error_handling, core.logger, integrations.google_health.testing
- Removed: integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/personalization_rules.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `core/health_context_builder.py`
  - `core/message_pressure.py`
  - `integrations/google_health/signal_builder.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: core/health_context_builder.py, core/message_pressure.py, integrations/google_health/signal_builder.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/schemas.py`
- **Purpose**: Module for integrations/google_health/schemas.py
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field)`
- **Used by**:
  - `integrations/google_health/client.py`
  - `integrations/google_health/data_handlers.py`
  - `integrations/google_health/signal_builder.py`

**Dependency Changes**:
- Added: core.error_handling, storage.user_data_v2_base
- Removed: integrations/google_health/client.py, integrations/google_health/data_handlers.py, integrations/google_health/signal_builder.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/signal_builder.py`
- **Purpose**: Module for integrations/google_health/signal_builder.py
- **Dependencies**:
  - **Local**:
    - `core.config (GOOGLE_HEALTH_BASELINE_WINDOW_DAYS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full, parse_date_only, parse_timestamp_full)` (NEW)
    - `integrations.google_health.personalization_rules (apply_personalization_rules)` (NEW)
    - `integrations.google_health.schemas (DailySummaryModel, HealthSignalModel, SleepStagesSummaryModel)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (timedelta)`
    - `statistics`
    - `typing (Any)`
- **Used by**:
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, core.time_utilities, integrations.google_health.personalization_rules, integrations.google_health.schemas
- Removed: integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/sync_manager.py`
- **Purpose**: Test-related module
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_account)` (NEW)
    - `core.config (GOOGLE_HEALTH_ENABLED, GOOGLE_HEALTH_SYNC_FAILURE_PAUSE_THRESHOLD, GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS)` (NEW)
    - `core.error_handling (CommunicationError, handle_errors)` (NEW)
    - `core.health_signals (health_personalization_allowed)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_full, parse_timestamp_full)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `integrations.google_health.auth (DEAD_REFRESH_TOKEN_ERROR, ensure_valid_access_token)` (NEW)
    - `integrations.google_health.client (fetch_daily_summaries, is_unauthenticated_health_error, track_request_counts)` (NEW)
    - `integrations.google_health.data_handlers (has_valid_auth, load_daily_summaries, load_health_signals, load_sync_state, save_daily_summaries, save_health_signals, save_sync_state)` (NEW)
    - `integrations.google_health.notifications (maybe_send_reconnect_notice)` (NEW)
    - `integrations.google_health.signal_builder (rebuild_signals_for_summaries)` (NEW)
    - `integrations.google_health.testing (is_google_health_testing_mode)` (NEW)
    - `scheduler.health_sync_schedule (get_due_sync_slot_key)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `argparse`
    - `datetime (timedelta)`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/chatbot.py`
  - `ai/fallback/personalized.py`
  - `integrations/google_health/__init__.py`
  - `integrations/google_health/user_settings.py`
  - `scheduler/health_sync_jobs.py`

**Dependency Changes**:
- Added: core, core.config, core.error_handling, core.health_signals, core.logger, core.time_utilities, core.user_management, integrations.google_health.auth, integrations.google_health.client, integrations.google_health.data_handlers, integrations.google_health.notifications, integrations.google_health.signal_builder, integrations.google_health.testing, scheduler.health_sync_schedule
- Removed: ai/chat/chatbot.py, ai/fallback/personalized.py, integrations/google_health/__init__.py, integrations/google_health/user_settings.py, scheduler/health_sync_jobs.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/testing.py`
- **Purpose**: Test runner for the application
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `os`
- **Used by**:
  - `integrations/google_health/auth.py`
  - `integrations/google_health/client.py`
  - `integrations/google_health/notifications.py`
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: integrations/google_health/auth.py, integrations/google_health/client.py, integrations/google_health/notifications.py, integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/token_crypto.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `os`
    - `typing (Any)`
  - **Third-party**:
    - `cryptography.fernet (Fernet, InvalidToken)`
- **Used by**:
  - `core/config.py`
  - `integrations/google_health/data_handlers.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: core/config.py, cryptography.fernet, integrations/google_health/data_handlers.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `integrations/google_health/user_settings.py`
- **Purpose**: Module for integrations/google_health/user_settings.py
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_account)` (NEW)
    - `core.config (GOOGLE_HEALTH_CLIENT_ID, GOOGLE_HEALTH_CLIENT_SECRET, is_google_health_enabled)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `integrations.google_health.auth (DEAD_REFRESH_TOKEN_ERROR, build_authorization_url, run_oauth_connect_flow)` (NEW)
    - `integrations.google_health.data_handlers (delete_user_health_data, has_valid_auth, load_sync_state)` (NEW)
    - `integrations.google_health.sync_manager (sync_user_health_data)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass)`
    - `threading`
- **Used by**:
  - `communication/command_handlers/health_handler.py`
  - `core/web_health.py`
  - `ui/dialogs/google_health_settings_dialog.py`

**Dependency Changes**:
- Added: core, core.config, core.error_handling, core.logger, integrations.google_health.auth, integrations.google_health.data_handlers, integrations.google_health.sync_manager
- Removed: collections.abc, communication/command_handlers/health_handler.py, core/web_health.py, ui/dialogs/google_health_settings_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `messages/`

#### `messages/__init__.py`
- **Purpose**: Module for messages/__init__.py
- **Dependencies**:
  - **Third-party**:
    - `message_analytics (MessageAnalytics)`
    - `message_data_manager (add_message, archive_old_messages, create_message_file_from_defaults, delete_message, edit_message, ensure_user_message_files, get_message_categories, get_personalized_message_source, get_recent_messages, get_timestamp_for_sorting, is_ai_generated_message_category, is_automated_messages_enabled, is_personalized_message_category_available, load_default_messages, load_user_messages, store_sent_message, update_message)`
    - `message_service (get_predefined_message_preview_text, message_schedule_matches_current_window, message_template_schedule_lists)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `messages/message_analytics.py`
- **Purpose**: Module for messages/message_analytics.py
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `messages.message_data_manager (get_recent_messages)` (NEW)
  - **Standard Library**:
    - `collections (defaultdict)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, messages.message_data_manager

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `messages/message_data_manager.py`
- **Purpose**: Module for messages/message_data_manager.py
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, get_user_id_by_identifier)` (NEW)
    - `core.config (DEFAULT_MESSAGES_DIR_PATH, get_user_data_dir)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.file_operations (determine_file_path, load_json_data, save_json_data, update_json_data)` (NEW)
    - `core.ids (generate_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_utc, now_timestamp_filename, now_timestamp_full, parse_timestamp_full, timestamp_sort_key_from_dict)` (NEW)
    - `messages.message_schemas (MessageTemplateV2Model)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `datetime (datetime, timedelta, timezone)`
    - `importlib`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `typing (Any, cast)`
    - `uuid`
- **Used by**:
  - `ai/chat/profile_message_variety.py`
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `ai/fallback/personalized.py`
  - `communication/communication_channels/website/inbox.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/message_dispatcher.py`
  - `core/auto_cleanup.py`
  - `core/response_tracking.py`
  - `core/service.py`
  - `core/web_messages.py`
  - `core/web_user_settings.py`
  - `messages/message_analytics.py`
  - `messages/message_reactions.py`
  - `messages/message_service.py`
  - `scheduler/manager.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_validation.py`
  - `storage/user_data_write.py`
  - `ui/dialogs/message_editor_dialog.py`
  - `ui/request_actions.py`
  - `ui/widgets/category_selection_widget.py`

**Dependency Changes**:
- Added: core, core.config, core.error_handling, core.file_operations, core.ids, core.logger, core.time_utilities, messages.message_schemas, storage.user_data_v2_base
- Removed: ai/chat/profile_message_variety.py, ai/context/phraser.py, ai/context/service.py, ai/fallback/personalized.py, communication/communication_channels/website/inbox.py, communication/core/channel_orchestrator.py, communication/delivery/message_dispatcher.py, core/auto_cleanup.py, core/response_tracking.py, core/service.py, core/web_messages.py, core/web_user_settings.py, messages/message_analytics.py, messages/message_reactions.py, messages/message_service.py, scheduler/manager.py, storage/user_data_summaries.py, storage/user_data_validation.py, storage/user_data_write.py, ui/dialogs/message_editor_dialog.py, ui/request_actions.py, ui/widgets/category_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `messages/message_reactions.py`
- **Purpose**: Module for messages/message_reactions.py
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `messages.message_data_manager (add_message, edit_message, get_recent_messages, is_ai_generated_message_category, load_user_messages, update_sent_message_metadata)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/events/message_reactions.py`
  - `communication/core/channel_orchestrator.py`
  - `communication/delivery/message_dispatcher.py`
  - `core/web_chat.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, core.config, core.error_handling, core.file_operations, core.logger, messages.message_data_manager
- Removed: communication/communication_channels/discord/events/message_reactions.py, communication/core/channel_orchestrator.py, communication/delivery/message_dispatcher.py, core/web_chat.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `messages/message_schemas.py`
- **Purpose**: Module for messages/message_schemas.py
- **Dependencies**:
  - **Local**:
    - `core.time_utilities (parse_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION, SourceModel, v2_schema_validation_error)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field, field_validator)`
- **Used by**:
  - `messages/message_data_manager.py`
  - `storage/user_data_v2_envelopes.py`

**Dependency Changes**:
- Added: core.time_utilities, storage.user_data_v2_base
- Removed: messages/message_data_manager.py, storage/user_data_v2_envelopes.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `messages/message_service.py`
- **Purpose**: Module for messages/message_service.py
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.schedule_runtime (get_current_day_names, get_current_time_periods_with_validation)` (NEW)
    - `messages.message_data_manager (get_recent_messages, load_user_messages)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `random`
    - `typing (Any)`
- **Used by**:
  - `communication/delivery/message_dispatcher.py`

**Dependency Changes**:
- Added: core.error_handling, core.schedule_runtime, messages.message_data_manager
- Removed: communication/delivery/message_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `root/` - Project root files

#### `run_headless_service.py`
- **Purpose**: Main entry point for the application
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.headless_service (HeadlessServiceManager)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.web_account_service (create_web_app)` (NEW)
  - **Standard Library**:
    - `argparse`
    - `sys`
    - `typing (Any)`
  - **Third-party**:
    - `aiohttp (web)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.headless_service, core.logger, core.web_account_service

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `scheduler/`

#### `scheduler/__init__.py`
- **Purpose**: Module for scheduler/__init__.py
- **Dependencies**:
  - **Local**:
    - `scheduler.manager (SchedulerManager, clear_all_accumulated_jobs_standalone, process_category_schedule, process_user_schedules, run_category_scheduler_standalone, run_full_scheduler_standalone, run_user_scheduler_standalone, schedule_all_task_reminders, set_scheduler_delivery_factory)` (NEW)
    - `scheduler.runtime_access (clear_scheduler_manager, get_scheduler_manager, set_scheduler_manager)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: scheduler.manager, scheduler.runtime_access

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/health_sync_jobs.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (GOOGLE_HEALTH_ENABLED)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `integrations.google_health.sync_manager (sync_users_due_for_schedule)`
  - **Standard Library**:
    - `os`
  - **Third-party**:
    - `schedule`
- **Used by**:
  - `scheduler/jobs.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger
- Removed: scheduler/jobs.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/health_sync_schedule.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (parse_google_health_sync_times)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (parse_time_only_minute)` (NEW)
    - `scheduler.user_timezone (localized_now_for_user)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime`
- **Used by**:
  - `integrations/google_health/sync_manager.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, core.time_utilities, scheduler.user_timezone
- Removed: integrations/google_health/sync_manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/jobs.py`
- **Purpose**: Module for scheduler/jobs.py
- **Dependencies**:
  - **Local**:
    - `core.auto_cleanup (cleanup_data_directory, cleanup_tests_data_directory)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `scheduler.health_sync_jobs (register_health_sync_jobs)` (NEW)
    - `scheduler.task_reminders (recover_deferred_task_reminders)` (NEW)
  - **Third-party**:
    - `schedule`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.auto_cleanup, core.error_handling, core.logger, scheduler.health_sync_jobs, scheduler.task_reminders

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/maintenance.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core (get_all_user_ids)` (NEW)
    - `core.backup_manager (backup_manager)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (cleanup_old_archives, compress_old_logs, get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full, now_timestamp_filename, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `subprocess`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.backup_manager, core.error_handling, core.logger, core.time_utilities

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/manager.py`
- **Purpose**: Module for scheduler/manager.py
- **Dependencies**:
  - **Local**:
    - `core (get_all_user_ids, get_user_data)` (NEW)
    - `core.billing (has_service_access)` (NEW)
    - `core.billing_notices (process_billing_notices)` (NEW)
    - `core.config (BASE_DATA_DIR, get_user_data_dir)` (NEW)
    - `core.delivery (SchedulerDeliveryPort)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, suppress_noisy_logging)` (NEW)
    - `core.schedule_runtime (get_schedule_time_periods)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIMESTAMP_FULL, TIMESTAMP_MINUTE, TIME_ONLY_MINUTE, format_time_compact_hour_minute, format_timestamp, load_and_localize_datetime, now_datetime_full, now_timestamp_minute, parse_time_only_minute)` (NEW)
    - `messages.message_data_manager (get_recent_messages, is_automated_messages_enabled)` (NEW)
    - `scheduler (jobs, maintenance, task_reminders)` (NEW)
    - `scheduler.user_timezone (localized_now_for_user, resolve_user_timezone_str)` (NEW)
    - `tasks (are_tasks_enabled)` (NEW)
    - `user.user_context (UserContext)` (NEW)
  - **Standard Library**:
    - `calendar`
    - `collections.abc (Callable)`
    - `datetime (datetime, timedelta)`
    - `os`
    - `random`
    - `subprocess`
    - `threading`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `pytz`
    - `schedule`
- **Used by**:
  - `core/service.py`
  - `scheduler/__init__.py`

**Dependency Changes**:
- Added: core, core.billing, core.billing_notices, core.config, core.delivery, core.error_handling, core.logger, core.schedule_runtime, core.time_utilities, messages.message_data_manager, scheduler, scheduler.user_timezone, tasks, user.user_context
- Removed: collections.abc, core/service.py, scheduler/__init__.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/runtime_access.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `core/admin_account_provisioning.py`
  - `core/service.py`
  - `scheduler/__init__.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_reminder_state.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: core/admin_account_provisioning.py, core/service.py, scheduler/__init__.py, tasks/task_data_manager.py, tasks/task_reminder_state.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/task_reminders.py`
- **Purpose**: Module for scheduler/task_reminders.py
- **Dependencies**:
  - **Local**:
    - `core (get_all_user_ids, get_user_data)` (NEW)
    - `core.billing (has_service_access)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (get_schedule_time_periods)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIMESTAMP_FULL, TIME_ONLY_MINUTE, TIME_ONLY_SECOND, format_timestamp, load_and_localize_datetime, now_datetime_full, parse_date_only, parse_time_only_minute)` (NEW)
    - `scheduler.user_timezone (localized_now_for_user, resolve_user_timezone_str, user_local_now_naive)` (NEW)
    - `tasks (are_tasks_enabled, get_task_by_id, load_active_tasks, task_reminder_state)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_is_completed, settle_task_reminder)` (NEW)
    - `tasks.task_focus (choose_task_focus_for_user)` (NEW)
    - `tasks.task_reminder_delivery (record_reminder_attempt)` (NEW)
    - `tasks.task_reminder_snooze (parse_task_snooze_until, task_reminder_is_snoozed)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (datetime, timedelta)`
    - `math`
    - `random`
    - `threading`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `pytz`
    - `schedule`
- **Used by**:
  - `scheduler/jobs.py`

**Dependency Changes**:
- Added: core, core.billing, core.error_handling, core.logger, core.schedule_runtime, core.time_utilities, scheduler.user_timezone, tasks, tasks.task_data_handlers, tasks.task_focus, tasks.task_reminder_delivery, tasks.task_reminder_snooze
- Removed: scheduler/jobs.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `scheduler/user_timezone.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_datetime_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime (date, datetime)`
  - **Third-party**:
    - `pytz`
- **Used by**:
  - `ai/context/phraser.py`
  - `ai/context/service.py`
  - `checkins/checkin_service.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/message_pressure.py`
  - `scheduler/health_sync_schedule.py`
  - `scheduler/manager.py`
  - `scheduler/task_reminders.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_reminder_state.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.time_utilities
- Removed: ai/context/phraser.py, ai/context/service.py, checkins/checkin_service.py, communication/reminders/reminder_dispatcher.py, core/message_pressure.py, scheduler/health_sync_schedule.py, scheduler/manager.py, scheduler/task_reminders.py, tasks/task_data_manager.py, tasks/task_reminder_state.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `storage/`

#### `storage/__init__.py`
- **Purpose**: Module for storage/__init__.py
- **Dependencies**: None (no imports)
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/phone_state_lifecycle.py`
- **Purpose**: Module for storage/phone_state_lifecycle.py
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `storage.runtime_state_storage (get_runtime_state_path)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
    - `storage.whatsapp_state (WhatsAppState)` (NEW)
- **Used by**:
  - `core/auto_cleanup.py`
  - `storage/user_data_backup.py`

**Dependency Changes**:
- Added: core.error_handling, storage.runtime_state_storage, storage.sms_state, storage.whatsapp_state
- Removed: core/auto_cleanup.py, storage/user_data_backup.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/pilot_activity.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.error_handling (DataError, FileOperationError, handle_errors)` (NEW)
    - `core.file_operations (load_json_data)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_datetime_full, parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `collections (Counter)`
    - `datetime (timedelta)`
    - `pathlib (Path)`
- **Used by**:
  - `ui/pilot_scorecard.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.file_operations, core.time_utilities
- Removed: ui/pilot_scorecard.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/runtime_state_storage.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `copy (deepcopy)`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `communication/core/welcome_manager.py`
  - `communication/message_processing/flows/flow_state.py`
  - `core/ai_usage_settings.py`
  - `storage/phone_state_lifecycle.py`
  - `storage/sms_state.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger
- Removed: communication/core/welcome_manager.py, communication/message_processing/flows/flow_state.py, core/ai_usage_settings.py, storage/phone_state_lifecycle.py, storage/sms_state.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/service_flag_storage.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_auditor (record_created)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `json`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `core/headless_service.py`
  - `core/service_requests.py`
  - `core/web_account_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.file_auditor, core.logger
- Removed: core/headless_service.py, core/service_requests.py, core/web_account_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/sms_state.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (PHONE_DELIVERY_RETENTION_DAYS)` (NEW)
    - `core.error_handling (DataError, ValidationError, handle_errors)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIMESTAMP_FULL, format_timestamp, now_datetime_full, now_timestamp_full)` (NEW)
    - `storage.runtime_state_storage (get_runtime_state_path)` (NEW)
  - **Standard Library**:
    - `contextlib (closing, contextmanager)`
    - `datetime (timedelta)`
    - `hashlib`
    - `os`
    - `secrets`
    - `sqlite3`
- **Used by**:
  - `communication/communication_channels/sms/twilio_transport.py`
  - `core/sms_enrollment.py`
  - `core/web_sms.py`
  - `storage/phone_state_lifecycle.py`
  - `storage/whatsapp_state.py`
  - `ui/admin_actions.py`
  - `ui/pilot_scorecard.py`
  - `ui/widgets/channel_selection_widget.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.time_utilities, storage.runtime_state_storage
- Removed: communication/communication_channels/sms/twilio_transport.py, core/sms_enrollment.py, core/web_sms.py, storage/phone_state_lifecycle.py, storage/whatsapp_state.py, ui/admin_actions.py, ui/pilot_scorecard.py, ui/widgets/channel_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_backup.py`
- **Purpose**: Module for storage/user_data_backup.py
- **Dependencies**:
  - **Local**:
    - `core.backup_encryption (encrypt_backup_payload, write_encrypted_backup)` (NEW)
    - `core.config (BASE_DATA_DIR, get_backups_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (get_user_data_dir, get_user_file_path, load_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_filename, now_timestamp_full)` (NEW)
    - `core.user_lifecycle (mark_user_deleted, user_lifecycle_lock)` (NEW)
    - `storage.phone_state_lifecycle (existing_phone_states)` (NEW)
    - `storage.user_data_index (remove_from_index)` (NEW)
    - `storage.user_data_read (clear_user_caches)` (NEW)
    - `storage.user_data_user_info (get_user_info_for_data_manager, get_user_message_files)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `io`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `shutil`
    - `typing (Any)`
    - `zipfile`
- **Used by**:
  - `core/web_account_service.py`
  - `storage/user_data_operations.py`
  - `ui/admin_actions.py`

**Dependency Changes**:
- Added: core.backup_encryption, core.config, core.error_handling, core.file_operations, core.logger, core.time_utilities, core.user_lifecycle, storage.phone_state_lifecycle, storage.user_data_index, storage.user_data_read, storage.user_data_user_info
- Removed: core/web_account_service.py, storage/user_data_operations.py, ui/admin_actions.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_index.py`
- **Purpose**: Module for storage/user_data_index.py
- **Dependencies**:
  - **Local**:
    - `core.config (BASE_DATA_DIR)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_locking (safe_json_read, safe_json_write)` (NEW)
    - `core.file_operations (get_user_data_dir)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `storage.user_data_read (get_user_data)` (NEW)
    - `storage.user_data_summaries (get_user_data_summary)` (NEW)
    - `storage.user_data_user_info (_get_user_categories, get_user_info_for_data_manager)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
    - `storage.user_data_v2_envelopes (validate_v2_document)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `storage/user_data_backup.py`
  - `storage/user_data_operations.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_locking, core.file_operations, core.logger, core.time_utilities, core.user_management, storage.user_data_read, storage.user_data_summaries, storage.user_data_user_info, storage.user_data_v2_base, storage.user_data_v2_envelopes
- Removed: storage/user_data_backup.py, storage/user_data_operations.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_operations.py`
- **Purpose**: Module for storage/user_data_operations.py
- **Dependencies**:
  - **Local**:
    - `core.config (BASE_DATA_DIR, get_backups_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `storage.user_data_backup (backup_user_data, delete_user_completely, export_user_data)` (NEW)
    - `storage.user_data_index (build_user_index, rebuild_full_index, rebuild_user_index, remove_from_index, search_users, update_user_index)` (NEW)
    - `storage.user_data_summaries (_get_last_interaction, get_all_user_summaries, get_user_analytics_summary, get_user_data_summary, get_user_summary)` (NEW)
    - `storage.user_data_user_info (_get_user_categories, get_user_info_for_data_manager, get_user_message_files, update_message_references)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `os`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/account_handler.py`
  - `core/admin_account_provisioning.py`
  - `core/web_account_service.py`
  - `storage/user_data_write.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, storage.user_data_backup, storage.user_data_index, storage.user_data_summaries, storage.user_data_user_info
- Removed: communication/command_handlers/account_handler.py, core/admin_account_provisioning.py, core/web_account_service.py, storage/user_data_write.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_presets.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `json`
    - `pathlib (Path)`
  - **Third-party**:
    - `pytz`
- **Used by**:
  - `communication/communication_channels/discord/onboarding/account_flow_handler.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: communication/communication_channels/discord/onboarding/account_flow_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_read.py`
- **Purpose**: Module for storage/user_data_read.py
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir, get_user_file_path)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (determine_file_path, load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (ensure_profile_envelope)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_preferences_v2_document, validate_schedules_v2_document)` (NEW)
    - `storage.user_data_registry (USER_DATA_LOADERS, clear_user_caches, get_available_data_types, register_default_loaders)` (NEW)
    - `storage.user_id (is_valid_user_id)` (NEW)
  - **Standard Library**:
    - `os`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `communication/core/welcome_manager.py`
  - `core/__init__.py`
  - `core/schedule_document_defaults.py`
  - `core/service.py`
  - `core/user_lookup.py`
  - `core/user_management.py`
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_summaries.py`
  - `storage/user_data_user_info.py`
  - `storage/user_data_write.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.profile_v2_io, core.profile_v2_schemas, storage.user_data_registry, storage.user_id
- Removed: communication/core/welcome_manager.py, core/__init__.py, core/schedule_document_defaults.py, core/service.py, core/user_lookup.py, core/user_management.py, storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_summaries.py, storage/user_data_user_info.py, storage/user_data_write.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_registry.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (ensure_user_directory, get_user_file_path)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (ensure_profile_envelope, prepare_profile_raw_on_load, wrap_profile_document_for_save)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_preferences_v2_document, validate_schedules_v2_document)` (NEW)
    - `core.tags (load_user_tags, save_user_tags)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `contextlib`
    - `importlib`
    - `os`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `core/schedule_document_defaults.py`
  - `storage/user_data_read.py`
  - `storage/user_data_write.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.profile_v2_io, core.profile_v2_schemas, core.tags, core.time_utilities
- Removed: collections.abc, core/schedule_document_defaults.py, storage/user_data_read.py, storage/user_data_write.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_summaries.py`
- **Purpose**: Module for storage/user_data_summaries.py
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_data_manager (checkin_runtime_timestamp, get_recent_checkins)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (get_user_data_dir, get_user_file_path, load_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.response_tracking (get_recent_responses)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `core.user_management (get_all_user_ids)` (NEW)
    - `messages.message_data_manager (get_recent_messages)` (NEW)
    - `storage.user_data_read (get_user_data)` (NEW)
    - `storage.user_data_user_info (_get_user_categories, get_user_info_for_data_manager, get_user_message_files)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)` (NEW)
    - `storage.user_data_v2_envelopes (validate_v2_document)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `importlib`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `typing (Any)`
- **Used by**:
  - `storage/user_data_index.py`
  - `storage/user_data_operations.py`

**Dependency Changes**:
- Added: checkins.checkin_data_manager, core.error_handling, core.file_operations, core.logger, core.response_tracking, core.time_utilities, core.user_management, messages.message_data_manager, storage.user_data_read, storage.user_data_user_info, storage.user_data_v2_base, storage.user_data_v2_envelopes
- Removed: collections.abc, storage/user_data_index.py, storage/user_data_operations.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_user_info.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (get_user_data_dir)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `storage.user_data_read (get_user_data)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `importlib`
    - `os`
    - `pathlib (Path)`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `storage/user_data_backup.py`
  - `storage/user_data_index.py`
  - `storage/user_data_operations.py`
  - `storage/user_data_summaries.py`

**Dependency Changes**:
- Added: core.error_handling, core.file_operations, core.logger, storage.user_data_read
- Removed: storage/user_data_backup.py, storage/user_data_index.py, storage/user_data_operations.py, storage/user_data_summaries.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_v2_base.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (parse_timestamp_full)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field, field_validator)`
    - `pydantic_core (PydanticCustomError)`
- **Used by**:
  - `checkins/checkin_data_manager.py`
  - `checkins/checkin_schemas.py`
  - `core/chat_interactions_document.py`
  - `core/file_operations.py`
  - `core/profile_v2_io.py`
  - `core/profile_v2_schemas.py`
  - `integrations/google_health/schemas.py`
  - `messages/message_data_manager.py`
  - `messages/message_schemas.py`
  - `storage/user_data_index.py`
  - `storage/user_data_summaries.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_schemas.py`

**Dependency Changes**:
- Added: core.error_handling, core.time_utilities
- Removed: checkins/checkin_data_manager.py, checkins/checkin_schemas.py, core/chat_interactions_document.py, core/file_operations.py, core/profile_v2_io.py, core/profile_v2_schemas.py, integrations/google_health/schemas.py, messages/message_data_manager.py, messages/message_schemas.py, storage/user_data_index.py, storage/user_data_summaries.py, tasks/task_data_handlers.py, tasks/task_schemas.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_v2_envelopes.py`
- **Purpose**: Module for storage/user_data_v2_envelopes.py
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_schemas (validate_checkins_v2_document)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_chat_interactions_v2_document, validate_context_v2_document, validate_preferences_v2_document, validate_schedules_v2_document, validate_tags_v2_document)` (NEW)
    - `messages.message_schemas (validate_deliveries_v2_document, validate_messages_v2_document)` (NEW)
    - `notebook.notebook_validation (validate_notebook_v2_document)` (NEW)
    - `tasks.task_validation (validate_tasks_v2_document)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any)`
- **Used by**:
  - `storage/user_data_index.py`
  - `storage/user_data_summaries.py`

**Dependency Changes**:
- Added: checkins.checkin_schemas, core.profile_v2_schemas, messages.message_schemas, notebook.notebook_validation, tasks.task_validation
- Removed: storage/user_data_index.py, storage/user_data_summaries.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_validation.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (ensure_profile_envelope, schedule_categories)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_preferences_v2_document, validate_schedules_v2_document)` (NEW)
    - `core.time_utilities (parse_date_only, parse_time_only_minute)` (NEW)
    - `messages.message_data_manager (get_message_categories)` (NEW)
  - **Standard Library**:
    - `os`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `core/web_user_settings.py`
  - `storage/user_data_write.py`
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/channel_management_dialog.py`
  - `ui/dialogs/checkin_management_dialog.py`
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/dialogs/task_management_dialog.py`
  - `ui/dialogs/user_profile_dialog.py`
  - `ui/widgets/category_selection_widget.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.logger, core.profile_v2_io, core.profile_v2_schemas, core.time_utilities, messages.message_data_manager
- Removed: core/web_user_settings.py, storage/user_data_write.py, ui/dialogs/account_creator_dialog.py, ui/dialogs/channel_management_dialog.py, ui/dialogs/checkin_management_dialog.py, ui/dialogs/schedule_editor_dialog.py, ui/dialogs/task_management_dialog.py, ui/dialogs/user_profile_dialog.py, ui/widgets/category_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_data_write.py`
- **Purpose**: Module for storage/user_data_write.py
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir, get_user_file_path)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (ensure_profile_envelope, schedule_categories, wrap_profile_document_for_save)` (NEW)
    - `core.profile_v2_schemas (validate_account_v2_document, validate_preferences_v2_document, validate_schedules_v2_document)` (NEW)
    - `core.schedule_document_defaults (ensure_all_categories_have_schedules, ensure_category_has_default_schedule)` (NEW)
    - `messages.message_data_manager (ensure_user_message_files)` (NEW)
    - `storage.user_data_operations (UserDataManager, update_user_index)` (NEW)
    - `storage.user_data_read (get_user_data)` (NEW)
    - `storage.user_data_registry (clear_user_caches, get_available_data_types)` (NEW)
    - `storage.user_data_validation (validate_new_user_data, validate_user_update)` (NEW)
    - `storage.user_id (is_valid_user_id)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `os`
    - `typing (Any)`
- **Used by**:
  - `core/natural_language_defaults.py`
  - `core/user_management.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger, core.profile_v2_io, core.profile_v2_schemas, core.schedule_document_defaults, messages.message_data_manager, storage.user_data_operations, storage.user_data_read, storage.user_data_registry, storage.user_data_validation, storage.user_id
- Removed: core/natural_language_defaults.py, core/user_management.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_id.py`
- **Purpose**: Module for storage/user_id.py
- **Dependencies**: None (no imports)
- **Used by**:
  - `communication/command_handlers/base_handler.py`
  - `core/config.py`
  - `integrations/google_health/data_handlers.py`
  - `storage/user_data_read.py`
  - `storage/user_data_write.py`
  - `tasks/task_data_handlers.py`

**Dependency Changes**:
- Removed: communication/command_handlers/base_handler.py, core/config.py, integrations/google_health/data_handlers.py, storage/user_data_read.py, storage/user_data_write.py, tasks/task_data_handlers.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/user_item_storage.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (get_user_data_dir)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (load_json_data, save_json_data)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `pathlib (Path)`
- **Used by**:
  - `integrations/google_health/data_handlers.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_reminder_delivery.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.file_operations, core.logger
- Removed: integrations/google_health/data_handlers.py, tasks/task_data_handlers.py, tasks/task_reminder_delivery.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `storage/whatsapp_state.py`
- **Purpose**: Core system module with heavy core dependencies
- **Dependencies**:
  - **Local**:
    - `core.config (WHATSAPP_PENDING_RETENTION_HOURS)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, now_timestamp_full)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
  - **Standard Library**:
    - `datetime (timedelta)`
    - `sqlite3`
- **Used by**:
  - `communication/communication_channels/whatsapp/transport.py`
  - `core/web_whatsapp.py`
  - `core/whatsapp_enrollment.py`
  - `storage/phone_state_lifecycle.py`
  - `ui/widgets/channel_selection_widget.py`

**Dependency Changes**:
- Added: core.config, core.error_handling, core.time_utilities, storage.sms_state
- Removed: communication/communication_channels/whatsapp/transport.py, core/web_whatsapp.py, core/whatsapp_enrollment.py, storage/phone_state_lifecycle.py, ui/widgets/channel_selection_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `tasks/` - Task management

#### `tasks/__init__.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Third-party**:
    - `task_data_handlers (ensure_task_directory, load_active_tasks, load_completed_tasks, save_active_tasks, save_completed_tasks)`
    - `task_data_manager (add_user_task_tag, are_tasks_enabled, cleanup_task_reminders, complete_task, create_task, delete_task, get_task_by_id, get_tasks_due_soon, get_user_task_stats, remove_user_task_tag, restore_task, schedule_task_reminders, setup_default_task_tags, update_task)`
    - `task_schemas (TaskManagementError)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_breakdown.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `ai.client.openai_client (call_openai_api)` (NEW)
    - `ai.usage_policy (AIUsageFeature, AIUsageMode, get_ai_usage_mode, is_ai_usage_allowed)` (NEW)
    - `core.config (AI_COMMAND_PARSING_TIMEOUT)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `tasks.task_data_handlers (load_active_tasks, save_active_tasks)` (NEW)
    - `tasks.task_data_manager (get_task_by_id)` (NEW)
    - `tasks.task_service (create_task, load_active_tasks)` (NEW)
    - `tasks.task_validation (is_valid_task_title)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass, field)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/message_processing/email_reply_routing.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/web_tasks.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, ai.client.openai_client, ai.usage_policy, core.config, core.error_handling, core.logger, core.time_utilities, tasks.task_data_handlers, tasks.task_data_manager, tasks.task_service, tasks.task_validation
- Removed: communication/command_handlers/task_handler.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/message_processing/email_reply_routing.py, communication/reminders/reminder_dispatcher.py, core/web_tasks.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_data_handlers.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (update_json_data)` (NEW)
    - `core.ids (generate_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full, parse_timestamp_full)` (NEW)
    - `storage.user_data_v2_base (SCHEMA_VERSION)`
    - `storage.user_id (is_valid_user_id)` (NEW)
    - `storage.user_item_storage (ensure_user_subdir, get_user_subdir_path, load_user_json_file, save_user_json_file)`
    - `tasks.task_schemas (TASKS_V2_FILENAME, TaskV2Model)`
  - **Standard Library**:
    - `typing (Any, cast)`
- **Used by**:
  - `ai/context/phraser.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/discord/ui/task_list_ui.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/message_processing/flows/task_flow.py`
  - `communication/message_processing/user_suggestions.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/message_pressure.py`
  - `core/web_tasks.py`
  - `scheduler/task_reminders.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_focus.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reference.py`
  - `tasks/task_reminder_deferrals.py`
  - `tasks/task_reminder_delivery.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_service.py`
  - `tasks/task_simplify.py`
  - `ui/dialogs/task_crud_dialog.py`
  - `ui/dialogs/task_edit_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.file_operations, core.ids, core.logger, core.time_utilities, storage.user_id
- Removed: ai/context/phraser.py, communication/command_handlers/task_handler.py, communication/communication_channels/discord/ui/task_list_ui.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/message_processing/flows/task_flow.py, communication/message_processing/user_suggestions.py, communication/reminders/reminder_dispatcher.py, core/message_pressure.py, core/web_tasks.py, scheduler/task_reminders.py, tasks/task_breakdown.py, tasks/task_data_manager.py, tasks/task_focus.py, tasks/task_occurrence_skip.py, tasks/task_reference.py, tasks/task_reminder_deferrals.py, tasks/task_reminder_delivery.py, tasks/task_reminder_snooze.py, tasks/task_service.py, tasks/task_simplify.py, ui/dialogs/task_crud_dialog.py, ui/dialogs/task_edit_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_data_manager.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (generate_short_id)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.tags (add_user_tag, ensure_tags_initialized, get_user_tags, remove_user_tag)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_timestamp_full, parse_date_only, parse_timestamp_full)` (NEW)
    - `scheduler.runtime_access (get_scheduler_manager)` (NEW)
    - `scheduler.user_timezone (user_local_now_naive)` (NEW)
    - `tasks.task_data_handlers (load_active_tasks, load_completed_tasks, save_active_tasks, save_task_lists)`
    - `tasks.task_link_helpers (sanitize_task_links)` (NEW)
    - `tasks.task_tag_helpers (sanitize_task_tags)` (NEW)
    - `tasks.task_validation (is_valid_priority, is_valid_task_title, validate_update_field)`
  - **Standard Library**:
    - `datetime (datetime, timedelta)`
    - `typing (Any)`
    - `uuid`
- **Used by**:
  - `communication/message_processing/phone_reply_routing.py`
  - `core/web_tasks.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_simplify.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.ids, core.logger, core.tags, core.time_utilities, scheduler.runtime_access, scheduler.user_timezone, tasks.task_link_helpers, tasks.task_tag_helpers
- Removed: communication/message_processing/phone_reply_routing.py, core/web_tasks.py, tasks/task_breakdown.py, tasks/task_occurrence_skip.py, tasks/task_reminder_snooze.py, tasks/task_simplify.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_effort.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `ai.chat.chatbot (get_ai_chatbot)` (NEW)
    - `ai.client.openai_client (call_openai_api)` (NEW)
    - `ai.usage_policy (AIUsageFeature)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `core/web_tasks.py`
  - `tasks/task_focus.py`

**Dependency Changes**:
- Added: ai.chat.chatbot, ai.client.openai_client, ai.usage_policy, core.error_handling, core.logger
- Removed: core/web_tasks.py, tasks/task_focus.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_focus.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.message_pressure (energy_is_low, load_message_pressure_settings, resolve_message_pressure)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_date_only)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time, runtime_task_is_completed, runtime_task_recurrence_pattern)` (NEW)
    - `tasks.task_effort (local_task_minutes)` (NEW)
    - `tasks.task_reminder_snooze (parse_task_snooze_until, task_reminder_is_snoozed)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `dataclasses (dataclass, replace)`
    - `datetime`
    - `random`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/user_suggestions.py`
  - `communication/reminders/reminder_dispatcher.py`
  - `core/web_tasks.py`
  - `scheduler/task_reminders.py`

**Dependency Changes**:
- Added: core.error_handling, core.message_pressure, core.time_utilities, tasks.task_data_handlers, tasks.task_effort, tasks.task_reminder_snooze
- Removed: collections.abc, communication/message_processing/user_suggestions.py, communication/reminders/reminder_dispatcher.py, core/web_tasks.py, scheduler/task_reminders.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_link_helpers.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `functools (partial)`
    - `re`
    - `typing (Any)`
    - `urllib.parse (urlparse)`
- **Used by**:
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/task_phrase_parser.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_schemas.py`
  - `tasks/task_service.py`
  - `tasks/task_validation.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: communication/message_processing/command_parser.py, communication/message_processing/task_phrase_parser.py, tasks/task_data_manager.py, tasks/task_schemas.py, tasks/task_service.py, tasks/task_validation.py, urllib.parse

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_occurrence_skip.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (get_natural_language_defaults)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIMESTAMP_FULL, format_timestamp, now_datetime_full, parse_date_only)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time, runtime_task_is_completed, runtime_task_recurrence_interval, runtime_task_recurrence_pattern)` (NEW)
    - `tasks.task_data_manager (_calculate_next_due_date, get_task_by_id, update_task)` (NEW)
    - `tasks.task_reminder_deferrals (append_reminder_deferral)` (NEW)
    - `tasks.task_reminder_snooze (snooze_task_reminder)` (NEW)
    - `tasks.task_reminder_state (reminder_sent_fields, schedule_deferred_task_reminder)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `datetime (datetime, timedelta)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/task_handler.py`
  - `core/web_tasks.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.natural_language_defaults, core.time_utilities, tasks.task_data_handlers, tasks.task_data_manager, tasks.task_reminder_deferrals, tasks.task_reminder_snooze, tasks.task_reminder_state, tasks.task_time_parsing
- Removed: communication/command_handlers/task_handler.py, core/web_tasks.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_reference.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.response_tracking (get_recent_chat_interactions)` (NEW)
    - `core.time_utilities (now_datetime_full, parse_timestamp_full, timestamp_sort_key_from_dict)` (NEW)
    - `tasks.task_data_handlers (load_active_tasks, load_completed_tasks)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `communication/command_handlers/task_handler.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/flow_message_dispatcher.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.response_tracking, core.time_utilities, tasks.task_data_handlers
- Removed: ai/chat/action_planner.py, communication/command_handlers/task_handler.py, communication/message_processing/command_parser.py, communication/message_processing/flow_message_dispatcher.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_reminder_deferrals.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, parse_timestamp_full)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime`
    - `typing (Any, Literal)`
- **Used by**:
  - `communication/reminders/reminder_dispatcher.py`
  - `core/web_tasks.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_validation.py`

**Dependency Changes**:
- Added: core.error_handling, core.time_utilities, tasks.task_data_handlers
- Removed: communication/reminders/reminder_dispatcher.py, core/web_tasks.py, tasks/task_occurrence_skip.py, tasks/task_reminder_snooze.py, tasks/task_validation.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_reminder_delivery.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.file_operations (update_json_data)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, now_timestamp_full)` (NEW)
    - `storage.user_item_storage (get_user_subdir_path)` (NEW)
    - `tasks.task_data_handlers (TASKS_SUBDIR)` (NEW)
  - **Standard Library**:
    - `datetime (datetime, timedelta)`
    - `uuid (uuid4)`
- **Used by**:
  - `scheduler/task_reminders.py`

**Dependency Changes**:
- Added: core.error_handling, core.file_operations, core.time_utilities, storage.user_item_storage, tasks.task_data_handlers
- Removed: scheduler/task_reminders.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_reminder_snooze.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (NaturalLanguageDefaults, get_natural_language_defaults, is_past_time_of_day)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp, now_datetime_full, parse_date_only, parse_timestamp_full)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_is_completed)` (NEW)
    - `tasks.task_data_manager (get_task_by_id, update_task)` (NEW)
    - `tasks.task_reminder_deferrals (append_reminder_deferral)` (NEW)
    - `tasks.task_reminder_state (reminder_sent_fields, schedule_deferred_task_reminder)` (NEW)
    - `tasks.task_service (parse_relative_date)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `datetime (datetime, timedelta)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/task_handler.py`
  - `communication/communication_channels/discord/ui/task_reminder_view.py`
  - `communication/message_processing/command_parser.py`
  - `communication/message_processing/email_reply_routing.py`
  - `core/web_tasks.py`
  - `scheduler/task_reminders.py`
  - `tasks/task_focus.py`
  - `tasks/task_occurrence_skip.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.natural_language_defaults, core.time_utilities, tasks.task_data_handlers, tasks.task_data_manager, tasks.task_reminder_deferrals, tasks.task_reminder_state, tasks.task_service, tasks.task_time_parsing
- Removed: communication/command_handlers/task_handler.py, communication/communication_channels/discord/ui/task_reminder_view.py, communication/message_processing/command_parser.py, communication/message_processing/email_reply_routing.py, core/web_tasks.py, scheduler/task_reminders.py, tasks/task_focus.py, tasks/task_occurrence_skip.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_reminder_state.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (DATE_ONLY, TIME_ONLY_SECOND, format_timestamp)` (NEW)
    - `scheduler.runtime_access (get_scheduler_manager)` (NEW)
    - `scheduler.user_timezone (user_local_now_naive)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `datetime`
    - `typing (Any)`
- **Used by**:
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reminder_snooze.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities, scheduler.runtime_access, scheduler.user_timezone
- Removed: tasks/task_occurrence_skip.py, tasks/task_reminder_snooze.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_schemas.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (parse_date_only, parse_time_only_minute)` (NEW)
    - `storage.user_data_v2_base (BaseItemModel, SCHEMA_VERSION, v2_schema_validation_error, validate_optional_v2_timestamp)`
    - `tasks.task_link_helpers (normalize_task_link_label, normalize_task_url, sanitize_task_links)` (NEW)
    - `tasks.task_tag_helpers (sanitize_task_tags)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `typing (Any, Literal)`
  - **Third-party**:
    - `pydantic (BaseModel, ConfigDict, Field, field_validator, model_validator)`
- **Used by**:
  - `communication/message_processing/flows/task_flow.py`
  - `core/file_operations.py`
  - `core/web_tasks.py`
  - `tasks/task_data_handlers.py`
  - `tasks/task_service.py`
  - `tasks/task_validation.py`

**Dependency Changes**:
- Added: core.logger, core.time_utilities, tasks.task_link_helpers, tasks.task_tag_helpers
- Removed: communication/message_processing/flows/task_flow.py, core/file_operations.py, core/web_tasks.py, tasks/task_data_handlers.py, tasks/task_service.py, tasks/task_validation.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_service.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.ids (display_short_id)` (NEW)
    - `core.natural_language_defaults (NaturalLanguageDefaults, get_natural_language_defaults, is_past_time_of_day)` (NEW)
    - `core.time_utilities (DATE_ONLY, format_timestamp, now_datetime_full, parse_date_only)` (NEW)
    - `tasks` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time, runtime_task_scheduled_reminder_periods)` (NEW)
    - `tasks.task_link_helpers (MAX_TASK_LINKS, build_task_link, find_task_link_index, format_task_links_display, sanitize_task_links)` (NEW)
    - `tasks.task_schemas (VALID_PRIORITIES)` (NEW)
    - `tasks.task_tag_helpers (normalize_task_tag_filter, sanitize_task_tags)` (NEW)
    - `tasks.task_templates (TaskTemplate, custom_template_reference, format_templates_for_help, get_custom_template, get_template, list_builtin_templates, list_custom_templates)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `calendar`
    - `dataclasses (dataclass)`
    - `datetime (datetime, timedelta)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/message_processing/flows/task_flow.py`
  - `core/web_account_service.py`
  - `core/web_tasks.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_reminder_snooze.py`
  - `ui/dialogs/task_edit_dialog.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.ids, core.natural_language_defaults, core.time_utilities, tasks, tasks.task_data_handlers, tasks.task_link_helpers, tasks.task_schemas, tasks.task_tag_helpers, tasks.task_templates, tasks.task_time_parsing
- Removed: communication/message_processing/flows/task_flow.py, core/web_account_service.py, core/web_tasks.py, tasks/task_breakdown.py, tasks/task_reminder_snooze.py, ui/dialogs/task_edit_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_simplify.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_is_completed)` (NEW)
    - `tasks.task_data_manager (get_task_by_id, update_task)` (NEW)
    - `tasks.task_validation (is_valid_task_title)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `typing (Any)`
- **Used by**:
  - `core/web_tasks.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, tasks.task_data_handlers, tasks.task_data_manager, tasks.task_validation
- Removed: core/web_tasks.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_tag_helpers.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.tags (normalize_tag, normalize_tags)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
- **Used by**:
  - `core/web_tasks.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_schemas.py`
  - `tasks/task_service.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.tags
- Removed: core/web_tasks.py, tasks/task_data_manager.py, tasks/task_schemas.py, tasks/task_service.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_templates.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `re`
    - `typing (Any)`
- **Used by**:
  - `communication/communication_channels/discord/ui/create_item_ui.py`
  - `core/web_user_settings.py`
  - `tasks/task_service.py`
  - `ui/dialogs/task_edit_dialog.py`
  - `ui/widgets/task_template_editor.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/communication_channels/discord/ui/create_item_ui.py, core/web_user_settings.py, tasks/task_service.py, ui/dialogs/task_edit_dialog.py, ui/widgets/task_template_editor.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_time_parsing.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `re`
- **Used by**:
  - `communication/message_processing/flows/task_flow.py`
  - `core/natural_language_defaults.py`
  - `core/web_user_settings.py`
  - `tasks/task_occurrence_skip.py`
  - `tasks/task_reminder_snooze.py`
  - `tasks/task_service.py`
  - `ui/widgets/natural_language_settings_widget.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: communication/message_processing/flows/task_flow.py, core/natural_language_defaults.py, core/web_user_settings.py, tasks/task_occurrence_skip.py, tasks/task_reminder_snooze.py, tasks/task_service.py, ui/widgets/natural_language_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `tasks/task_validation.py`
- **Purpose**: Task management and scheduling
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (parse_date_only)` (NEW)
    - `tasks.task_link_helpers (sanitize_task_links)` (NEW)
    - `tasks.task_reminder_deferrals (MAX_REMINDER_DEFERRALS, normalize_reminder_deferrals)` (NEW)
    - `tasks.task_schemas (ALLOWED_UPDATE_FIELDS, TaskCollectionV2Model, VALID_PRIORITIES)`
  - **Standard Library**:
    - `typing (Any)`
- **Used by**:
  - `storage/user_data_v2_envelopes.py`
  - `tasks/task_breakdown.py`
  - `tasks/task_data_manager.py`
  - `tasks/task_simplify.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.time_utilities, tasks.task_link_helpers, tasks.task_reminder_deferrals
- Removed: storage/user_data_v2_envelopes.py, tasks/task_breakdown.py, tasks/task_data_manager.py, tasks/task_simplify.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `ui/` - User interface components

#### `ui/__init__.py`
- **Purpose**: User interface component for __init__
- **Dependencies**:
  - **Third-party**:
    - `dialogs.account_creator_dialog (AccountCreatorDialog, create_account_dialog)`
    - `dialogs.admin_panel (AdminPanelDialog)`
    - `dialogs.category_management_dialog (CategoryManagementDialog)`
    - `dialogs.channel_management_dialog (ChannelManagementDialog)`
    - `dialogs.checkin_management_dialog (CheckinManagementDialog)`
    - `dialogs.message_editor_dialog (MessageEditDialog, MessageEditorDialog, open_message_editor_dialog)`
    - `dialogs.process_watcher_dialog (ProcessWatcherDialog)`
    - `dialogs.schedule_editor_dialog (ScheduleEditorDialog, open_schedule_editor)`
    - `dialogs.task_completion_dialog (TaskCompletionDialog)`
    - `dialogs.task_crud_dialog (TaskCrudDialog)`
    - `dialogs.task_edit_dialog (TaskEditDialog)`
    - `dialogs.task_management_dialog (TaskManagementDialog)`
    - `dialogs.user_analytics_dialog (UserAnalyticsDialog, open_user_analytics_dialog)`
    - `dialogs.user_profile_dialog (UserProfileDialog, open_personalization_dialog)`
    - `generate_ui_files (generate_all_ui_files, generate_ui_file)`
    - `service_manager (ServiceManager)`
    - `ui_app_qt (MHMManagerUI, main)`
    - `widgets.category_selection_widget (CategorySelectionWidget)`
    - `widgets.channel_selection_widget (ChannelSelectionWidget)`
    - `widgets.checkin_settings_widget (CheckinSettingsWidget)`
    - `widgets.dynamic_list_container (DynamicListContainer)`
    - `widgets.dynamic_list_field (DynamicListField)`
    - `widgets.period_row_widget (PeriodRowWidget)`
    - `widgets.tag_widget (TagWidget)`
    - `widgets.task_settings_widget (TaskSettingsWidget)`
    - `widgets.task_template_editor (TaskTemplateEditDialog, TaskTemplateManagerWidget)`
    - `widgets.user_profile_settings_widget (UserProfileSettingsWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: dialogs.account_creator_dialog, dialogs.admin_panel, dialogs.category_management_dialog, dialogs.channel_management_dialog, dialogs.checkin_management_dialog, dialogs.message_editor_dialog, dialogs.process_watcher_dialog, dialogs.schedule_editor_dialog, dialogs.task_completion_dialog, dialogs.task_crud_dialog, dialogs.task_edit_dialog, dialogs.task_management_dialog, dialogs.user_analytics_dialog, dialogs.user_profile_dialog, widgets.category_selection_widget, widgets.channel_selection_widget, widgets.checkin_settings_widget, widgets.dynamic_list_container, widgets.dynamic_list_field, widgets.period_row_widget, widgets.tag_widget, widgets.task_settings_widget, widgets.task_template_editor, widgets.user_profile_settings_widget

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/admin_actions.py`
- **Purpose**: User interface component for admin_actions
- **Dependencies**:
  - **Local**:
    - `core (config)` (NEW)
    - `core.user_identity (user_display_label)` (NEW)
    - `storage.sms_state (change_sms_pause, sms_operator_snapshot)` (NEW)
    - `storage.user_data_backup (backup_inventory)` (NEW)
    - `ui.pilot_scorecard (PilotScorecard, activity_report, sms_activity_view)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `collections.abc (Callable)`
    - `importlib (import_module)`
    - `os`
    - `typing (Any)`
    - `webbrowser`
  - **Third-party**:
    - `PySide6.QtGui (QFont)`
    - `PySide6.QtWidgets (QDialog, QHBoxLayout, QLabel, QMessageBox, QPushButton, QTabWidget, QTextEdit, QVBoxLayout, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.user_identity, storage.sms_state, storage.user_data_backup, ui.pilot_scorecard
- Removed: PySide6.QtGui, PySide6.QtWidgets, collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialog_actions.py`
- **Purpose**: User interface component for dialog_actions
- **Dependencies**:
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `importlib (import_module)`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtWidgets (QMessageBox, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: PySide6.QtWidgets, collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/__init__.py`
- **Purpose**: Dialog component for   init  
- **Dependencies**:
  - **Third-party**:
    - `account_creator_dialog (AccountCreatorDialog)`
    - `checkin_management_dialog (CheckinManagementDialog)`
    - `message_editor_dialog (MessageEditDialog, MessageEditorDialog)`
    - `schedule_editor_dialog (ScheduleEditorDialog)`
    - `task_management_dialog (TaskManagementDialog)`
    - `user_analytics_dialog (UserAnalyticsDialog)`
    - `user_profile_dialog (UserProfileDialog)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/account_creator_dialog.py`
- **Purpose**: Dialog component for account creator dialog
- **Dependencies**:
  - **Local**:
    - `core.admin_account_provisioning (provision_admin_account)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `storage.user_data_validation (is_valid_discord_id, is_valid_email, is_valid_phone, validate_schedule_periods)`
    - `ui.dialogs.dialog_helpers (handle_dialog_escape_enter_keys)`
    - `ui.dialogs.user_profile_dialog (open_personalization_dialog)`
    - `ui.generated.account_creator_dialog_pyqt (Ui_Dialog_create_account)`
    - `ui.widgets.category_selection_widget (CategorySelectionWidget)`
    - `ui.widgets.channel_selection_widget (ChannelSelectionWidget)`
    - `ui.widgets.checkin_settings_widget (CheckinSettingsWidget)`
    - `ui.widgets.task_settings_widget (TaskSettingsWidget)`
  - **Standard Library**:
    - `contextlib`
    - `uuid`
    - `warnings`
  - **Third-party**:
    - `PySide6.QtCore (Qt, Signal)`
    - `PySide6.QtWidgets (QDialog, QDialogButtonBox, QMessageBox, QSizePolicy)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.admin_account_provisioning, core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/admin_panel.py`
- **Purpose**: Dialog component for admin panel
- **Dependencies**:
  - **Local**:
    - `core.error_handling (DataError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
  - **Third-party**:
    - `PySide6.QtCore (Qt)`
    - `PySide6.QtWidgets (QDialog, QLabel, QVBoxLayout, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/ai_controls_dialog.py`
- **Purpose**: Dialog component for ai controls dialog
- **Dependencies**:
  - **Local**:
    - `core.ai_usage_settings (environment_ai_usage_settings, read_ai_usage_settings, save_ai_usage_settings)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `ui.generated.ai_controls_dialog_pyqt (Ui_AIControlsDialog)` (NEW)
  - **Third-party**:
    - `PySide6.QtWidgets (QDialog, QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.ai_usage_settings, core.error_handling, ui.generated.ai_controls_dialog_pyqt
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/category_management_dialog.py`
- **Purpose**: Dialog component for category management dialog
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_account, update_user_preferences)` (NEW)
    - `core.error_handling (FileOperationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (clear_schedule_periods_cache)` (NEW)
    - `ui.generated.category_management_dialog_pyqt (Ui_Dialog_category_management)`
    - `ui.widgets.category_selection_widget (CategorySelectionWidget)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QDialog, QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.schedule_runtime
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/channel_management_dialog.py`
- **Purpose**: Dialog component for channel management dialog
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `core (get_user_data, update_channel_preferences, update_user_account)` (NEW)
    - `core.channel_access (channel_allowed)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.sms_enrollment (connect_sms, sms_user_for_phone)` (NEW)
    - `core.whatsapp_enrollment (connect_whatsapp, whatsapp_user_for_phone)` (NEW)
    - `storage.user_data_validation (is_valid_email)`
    - `ui.generated.channel_management_dialog_pyqt (Ui_Dialog)`
    - `ui.widgets.channel_selection_widget (ChannelSelectionWidget)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QDialog, QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, core, core.channel_access, core.error_handling, core.logger, core.sms_enrollment, core.whatsapp_enrollment
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/checkin_management_dialog.py`
- **Purpose**: Dialog component for checkin management dialog
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_schemas (DEFAULT_MAX_QUESTIONS, DEFAULT_MIN_QUESTIONS)` (NEW)
    - `core (get_user_data, update_user_account, update_user_preferences)` (NEW)
    - `core.error_handling (FileOperationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.schedule_runtime (clear_schedule_periods_cache, set_schedule_periods)` (NEW)
    - `storage.user_data_validation (validate_schedule_periods)`
    - `ui.generated.checkin_management_dialog_pyqt (Ui_Dialog_checkin_management)`
    - `ui.widgets.checkin_settings_widget (CheckinSettingsWidget, compute_question_count_bounds)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QDialog, QMessageBox, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: checkins.checkin_schemas, core, core.error_handling, core.logger, core.schedule_runtime
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/dialog_helpers.py`
- **Purpose**: Dialog component for dialog helpers
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtCore (Qt)`
    - `PySide6.QtGui (QKeyEvent)`
    - `PySide6.QtWidgets (QMessageBox)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/user_profile_dialog.py`

**Dependency Changes**:
- Added: core.error_handling
- Removed: PySide6.QtCore, PySide6.QtGui, PySide6.QtWidgets, collections.abc, ui/dialogs/account_creator_dialog.py, ui/dialogs/user_profile_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/google_health_settings_dialog.py`
- **Purpose**: Dialog component for google health settings dialog
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_preferences)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `integrations.google_health.user_settings (delete_health_integration, enable_health_integration, format_status_text, get_connect_authorization_url, get_connect_readiness, get_health_integration_status, pause_health_integration, run_connect_flow, sync_health_integration)`
  - **Standard Library**:
    - `__future__ (annotations)`
    - `webbrowser`
  - **Third-party**:
    - `PySide6.QtCore (QObject, QThread, Signal, Slot)`
    - `PySide6.QtWidgets (QCheckBox, QDialog, QHBoxLayout, QLabel, QMessageBox, QPushButton, QTextEdit, QVBoxLayout)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/message_editor_dialog.py`
- **Purpose**: Dialog component for message editor dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.schedule_runtime (get_schedule_time_periods)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `messages.message_data_manager (add_message, delete_message, edit_message, load_user_messages)`
    - `ui.generated.message_editor_dialog_pyqt (Ui_Dialog_message_editor)`
  - **Standard Library**:
    - `uuid`
  - **Third-party**:
    - `PySide6.QtWidgets (QCheckBox, QDialog, QDialogButtonBox, QFormLayout, QGroupBox, QHBoxLayout, QLabel, QMessageBox, QPushButton, QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.schedule_runtime, core.time_utilities
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/natural_language_settings_dialog.py`
- **Purpose**: Dialog component for natural language settings dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (get_natural_language_defaults, save_natural_language_defaults_preferences)` (NEW)
    - `ui.widgets.natural_language_settings_widget (NaturalLanguageSettingsWidget)` (NEW)
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QDialog, QDialogButtonBox, QMessageBox, QVBoxLayout)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.natural_language_defaults, ui.widgets.natural_language_settings_widget
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/process_watcher_dialog.py`
- **Purpose**: Dialog component for process watcher dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.service_utilities (get_service_processes)` (NEW)
    - `core.time_utilities (TIMESTAMP_FULL, format_timestamp)` (NEW)
  - **Standard Library**:
    - `datetime`
  - **Third-party**:
    - `PySide6.QtCore (QTimer, Qt)`
    - `PySide6.QtGui (QFont)`
    - `PySide6.QtWidgets (QDialog, QHBoxLayout, QHeaderView, QLabel, QPushButton, QTabWidget, QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget)`
    - `psutil`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.service_utilities, core.time_utilities
- Removed: PySide6.QtCore, PySide6.QtGui, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/schedule_editor_dialog.py`
- **Purpose**: Dialog component for schedule editor dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (FileOperationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.schedule_runtime (clear_schedule_periods_cache, set_schedule_periods)` (NEW)
    - `core.service_requests (create_reschedule_request)` (NEW)
    - `core.ui_management (_number_from_regex, find_lowest_available_period_number)` (NEW)
    - `storage.user_data_validation (_shared__title_case, validate_schedule_periods)`
    - `ui.generated.schedule_editor_dialog_pyqt (Ui_Dialog_edit_schedule)`
    - `ui.period_row_management (DEFAULT_PERIOD_DATA, add_period_row_to_layout, collect_period_data_from_widgets, load_period_widgets_for_category, remove_period_row_from_layout)` (NEW)
    - `ui.widgets.period_row_widget (PeriodRowWidget)`
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtWidgets (QDialog, QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.schedule_runtime, core.service_requests, core.ui_management, ui.period_row_management
- Removed: PySide6.QtWidgets, collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/task_completion_dialog.py`
- **Purpose**: Dialog component for task completion dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `ui.generated.task_completion_dialog_pyqt (Ui_Dialog_task_completion)`
  - **Third-party**:
    - `PySide6.QtCore (QDate, QTime)`
    - `PySide6.QtWidgets (QButtonGroup, QDialog)`
- **Used by**:
  - `ui/dialogs/task_crud_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/task_crud_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/task_crud_dialog.py`
- **Purpose**: Dialog component for task crud dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `tasks (complete_task, delete_task, get_task_by_id, get_tasks_due_soon, get_user_task_stats, load_active_tasks, load_completed_tasks, restore_task, update_task)` (NEW)
    - `tasks.task_data_handlers (load_completed_tasks, runtime_task_completed_at, runtime_task_due_date, runtime_task_due_time)` (NEW)
    - `ui.dialogs.task_completion_dialog (TaskCompletionDialog)`
    - `ui.dialogs.task_edit_dialog (TaskEditDialog)`
    - `ui.generated.task_crud_dialog_pyqt (Ui_Dialog_task_crud)`
  - **Third-party**:
    - `PySide6.QtCore (Qt)`
    - `PySide6.QtWidgets (QAbstractItemView, QComboBox, QDialog, QHeaderView, QLabel, QMessageBox, QPushButton, QTableWidgetItem)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.logger, tasks, tasks.task_data_handlers
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/task_edit_dialog.py`
- **Purpose**: Dialog component for task edit dialog
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `tasks (create_task, update_task)` (NEW)
    - `tasks.task_data_handlers (runtime_task_due_date, runtime_task_due_time)` (NEW)
    - `tasks.task_service (build_task_data_from_template, list_task_templates)` (NEW)
    - `tasks.task_templates (TaskTemplate)` (NEW)
    - `ui.generated.task_edit_dialog_pyqt (Ui_Dialog_task_edit)`
    - `ui.widgets.tag_widget (TagWidget)`
  - **Third-party**:
    - `PySide6.QtCore (QDate, QTime)`
    - `PySide6.QtWidgets (QButtonGroup, QComboBox, QDateEdit, QDialog, QHBoxLayout, QLabel, QMessageBox, QPushButton, QWidget)`
- **Used by**:
  - `ui/dialogs/task_crud_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, tasks, tasks.task_data_handlers, tasks.task_service, tasks.task_templates
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/task_crud_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/task_management_dialog.py`
- **Purpose**: Dialog component for task management dialog
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_account)` (NEW)
    - `core.error_handling (FileOperationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.schedule_runtime (clear_schedule_periods_cache, set_schedule_periods)` (NEW)
    - `storage.user_data_validation (validate_schedule_periods)`
    - `tasks (setup_default_task_tags)` (NEW)
    - `ui.generated.task_management_dialog_pyqt (Ui_Dialog_task_management)`
    - `ui.widgets.task_settings_widget (TaskSettingsWidget)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QDialog, QMessageBox, QWidget)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.schedule_runtime, tasks
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/user_analytics_dialog.py`
- **Purpose**: Dialog component for user analytics dialog
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_analytics (CheckinAnalytics)`
    - `checkins.checkin_data_manager (get_checkins_by_days)`
    - `core (get_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.user_identity (user_display_label)` (NEW)
    - `ui.generated.user_analytics_dialog_pyqt (Ui_Dialog_user_analytics)`
  - **Standard Library**:
    - `os`
  - **Third-party**:
    - `PySide6.QtWidgets (QDialog)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.user_identity
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/dialogs/user_profile_dialog.py`
- **Purpose**: Dialog component for user profile dialog
- **Dependencies**:
  - **Local**:
    - `core (get_predefined_options, update_user_context)` (NEW)
    - `core.error_handling (FileOperationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
    - `storage.user_data_validation (validate_personalization_data)`
    - `ui.dialogs.dialog_helpers (handle_dialog_escape_enter_keys)`
    - `ui.generated.user_profile_management_dialog_pyqt (Ui_Dialog_user_profile)`
    - `ui.widgets.dynamic_list_container (DynamicListContainer)`
    - `ui.widgets.user_profile_settings_widget (UserProfileSettingsWidget)`
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `re`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtCore (Qt, Signal)`
    - `PySide6.QtWidgets (QCheckBox, QComboBox, QDialog, QFrame, QGridLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QTextEdit, QVBoxLayout)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.time_utilities
- Removed: PySide6.QtCore, PySide6.QtWidgets, collections.abc, ui/dialogs/account_creator_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/generate_ui_files.py`
- **Purpose**: User interface component for generate_ui_files
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `os`
    - `pathlib (Path)`
    - `subprocess`
    - `sys`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.error_handling, core.time_utilities

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/lazy_dependencies.py`
- **Purpose**: User interface component for lazy_dependencies
- **Dependencies**:
  - **Standard Library**:
    - `importlib (import_module)`
- **Used by**:
  - `ui/pilot_scorecard.py`

**Dependency Changes**:
- Removed: ui/pilot_scorecard.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/period_row_management.py`
- **Purpose**: User interface component for period_row_management
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (get_schedule_time_periods)` (NEW)
    - `core.ui_management (period_name_for_display, period_name_for_storage)` (NEW)
    - `ui.widgets.period_row_widget (PeriodRowWidget)` (NEW)
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `typing (Any)`
- **Used by**:
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/widgets/checkin_settings_widget.py`
  - `ui/widgets/task_settings_widget.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.schedule_runtime, core.ui_management, ui.widgets.period_row_widget
- Removed: collections.abc, ui/dialogs/schedule_editor_dialog.py, ui/widgets/checkin_settings_widget.py, ui/widgets/task_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/pilot_scorecard.py`
- **Purpose**: User interface component for pilot_scorecard
- **Dependencies**:
  - **Local**:
    - `storage.pilot_activity (pilot_activity)` (NEW)
    - `storage.sms_state (sms_daily_activity)` (NEW)
    - `ui.lazy_dependencies (get_all_user_ids, handle_errors)` (NEW)
  - **Third-party**:
    - `PySide6.QtWidgets (QAbstractItemView, QGridLayout, QLabel, QSpinBox, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/admin_actions.py`

**Dependency Changes**:
- Added: storage.pilot_activity, storage.sms_state, ui.lazy_dependencies
- Removed: PySide6.QtWidgets, ui/admin_actions.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/request_actions.py`
- **Purpose**: User interface component for request_actions
- **Dependencies**:
  - **Local**:
    - `core.config (AI_PERSONALIZED_MESSAGE_TIMEOUT)` (NEW)
    - `messages.message_data_manager (is_ai_generated_message_category)` (NEW)
  - **Standard Library**:
    - `contextlib`
    - `dataclasses (dataclass, field)`
    - `importlib (import_module)`
    - `json`
    - `os`
    - `pathlib (Path)`
    - `sys`
    - `threading`
    - `time`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtWidgets (QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.config, messages.message_data_manager
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/scheduler_actions.py`
- **Purpose**: User interface component for scheduler_actions
- **Dependencies**:
  - **Standard Library**:
    - `collections.abc (Callable)`
    - `importlib (import_module)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: collections.abc

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/service_manager.py`
- **Purpose**: User interface component for service_manager
- **Dependencies**:
  - **Standard Library**:
    - `importlib (import_module)`
    - `os`
    - `pathlib (Path)`
    - `subprocess`
    - `time`
  - **Third-party**:
    - `PySide6.QtWidgets (QMessageBox)`
    - `psutil`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/status_provider.py`
- **Purpose**: User interface component for status_provider
- **Dependencies**:
  - **Standard Library**:
    - `importlib (import_module)`
    - `pathlib (Path)`
    - `re`
  - **Third-party**:
    - `psutil`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/status_view_updater.py`
- **Purpose**: User interface component for status_view_updater
- **Dependencies**:
  - **Standard Library**:
    - `importlib (import_module)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/ui_app_qt.py`
- **Purpose**: Main UI application (PyQt6)
- **Dependencies**:
  - **Local**:
    - `core.resource_paths (shipped_style_path)` (NEW)
  - **Standard Library**:
    - `functools (partial)`
    - `importlib (import_module)`
    - `os`
    - `pathlib (Path, pathlib)`
    - `sys`
  - **Third-party**:
    - `PySide6.QtCore (QObject, QThread, QTimer, Signal)`
    - `PySide6.QtWidgets (QApplication, QMainWindow, QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.resource_paths
- Removed: PySide6.QtCore, PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/user_list_provider.py`
- **Purpose**: User interface component for user_list_provider
- **Dependencies**:
  - **Local**:
    - `core.user_identity (account_contact_label, user_display_label)` (NEW)
  - **Standard Library**:
    - `importlib (import_module)`
    - `typing (Any)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core.user_identity

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/user_selection_controller.py`
- **Purpose**: User interface component for user_selection_controller
- **Dependencies**:
  - **Standard Library**:
    - `importlib (import_module)`
  - **Third-party**:
    - `PySide6.QtWidgets (QMessageBox)`
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Removed: PySide6.QtWidgets

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/__init__.py`
- **Purpose**: UI widget component for   init  
- **Dependencies**:
  - **Third-party**:
    - `category_selection_widget (CategorySelectionWidget)`
    - `channel_selection_widget (ChannelSelectionWidget)`
    - `checkin_settings_widget (CheckinSettingsWidget)`
    - `period_row_widget (PeriodRowWidget)`
    - `tag_widget (TagWidget)`
    - `task_settings_widget (TaskSettingsWidget)`
    - `task_template_editor (TaskTemplateEditDialog, TaskTemplateManagerWidget)`
    - `user_profile_settings_widget (UserProfileSettingsWidget)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/category_selection_widget.py`
- **Purpose**: UI widget component for category selection widget
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `messages.message_data_manager (get_message_categories, is_ai_generated_message_category)` (NEW)
    - `storage.user_data_validation (_shared__title_case)`
    - `ui.generated.category_selection_widget_pyqt (Ui_Form_category_selection_widget)`
  - **Third-party**:
    - `PySide6.QtWidgets (QCheckBox, QWidget)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/category_management_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, messages.message_data_manager
- Removed: PySide6.QtWidgets, ui/dialogs/account_creator_dialog.py, ui/dialogs/category_management_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/channel_selection_widget.py`
- **Purpose**: UI widget component for channel selection widget
- **Dependencies**:
  - **Local**:
    - `communication.communication_channels.sms.phone (normalize_phone)` (NEW)
    - `core (config, get_timezone_options, get_user_data)` (NEW)
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.sms_enrollment (begin_sms_enrollment, sms_available, sms_user_for_phone)` (NEW)
    - `core.whatsapp_enrollment (begin_whatsapp_enrollment, disconnect_whatsapp, whatsapp_available, whatsapp_user_for_phone)` (NEW)
    - `storage.sms_state (SmsState)` (NEW)
    - `storage.whatsapp_state (WhatsAppState)` (NEW)
    - `ui.generated.channel_selection_widget_pyqt (Ui_Form_channel_selection)`
  - **Third-party**:
    - `PySide6.QtWidgets (QWidget)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/channel_management_dialog.py`

**Dependency Changes**:
- Added: communication.communication_channels.sms.phone, core, core.error_handling, core.logger, core.sms_enrollment, core.whatsapp_enrollment, storage.sms_state, storage.whatsapp_state
- Removed: PySide6.QtWidgets, ui/dialogs/account_creator_dialog.py, ui/dialogs/channel_management_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/checkin_settings_widget.py`
- **Purpose**: UI widget component for checkin settings widget
- **Dependencies**:
  - **Local**:
    - `checkins.checkin_dynamic_manager (dynamic_checkin_manager)`
    - `checkins.checkin_schemas (DEFAULT_MAX_QUESTIONS, DEFAULT_MIN_QUESTIONS)` (NEW)
    - `core (get_user_data)` (NEW)
    - `core.error_handling (UserInterfaceError, handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.ui_management (_number_after_prefix, find_lowest_available_period_number)` (NEW)
    - `ui.generated.checkin_settings_widget_pyqt (Ui_Form_checkin_settings)`
    - `ui.period_row_management (DEFAULT_PERIOD_DATA, add_period_row_to_layout, collect_period_data_from_widgets, load_period_widgets_for_category, remove_period_row_from_layout)` (NEW)
  - **Standard Library**:
    - `re`
    - `typing (NamedTuple)`
  - **Third-party**:
    - `PySide6.QtCore (Qt)`
    - `PySide6.QtWidgets (QApplication, QCheckBox, QComboBox, QDialog, QDialogButtonBox, QFormLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QSpinBox, QTextEdit, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/checkin_management_dialog.py`

**Dependency Changes**:
- Added: checkins.checkin_schemas, core, core.error_handling, core.logger, core.ui_management, ui.period_row_management
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/account_creator_dialog.py, ui/dialogs/checkin_management_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/dynamic_list_container.py`
- **Purpose**: UI widget component for dynamic list container
- **Dependencies**:
  - **Local**:
    - `core (get_predefined_options)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `ui.widgets.dynamic_list_field (DynamicListField)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QGridLayout, QMessageBox, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/dialogs/user_profile_dialog.py`
  - `ui/widgets/user_profile_settings_widget.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/user_profile_dialog.py, ui/widgets/user_profile_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/dynamic_list_field.py`
- **Purpose**: UI widget component for dynamic list field
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `ui.generated.dynamic_list_field_template_pyqt (Ui_Form_dynamic_list_field_template)`
  - **Standard Library**:
    - `importlib`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QSizePolicy, QWidget)`
- **Used by**:
  - `ui/widgets/dynamic_list_container.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/widgets/dynamic_list_container.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/natural_language_settings_widget.py`
- **Purpose**: UI widget component for natural language settings widget
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.natural_language_defaults (NaturalLanguageDefaults, merge_natural_language_preferences, natural_language_defaults_to_preferences_dict)` (NEW)
    - `tasks.task_time_parsing (parse_time_string)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
  - **Third-party**:
    - `PySide6.QtWidgets (QCheckBox, QFormLayout, QGroupBox, QLabel, QLineEdit, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/dialogs/natural_language_settings_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.natural_language_defaults, tasks.task_time_parsing
- Removed: PySide6.QtWidgets, ui/dialogs/natural_language_settings_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/period_row_widget.py`
- **Purpose**: UI widget component for period row widget
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.schedule_runtime (get_period_data__time_12h_display_to_24h, get_period_data__time_24h_to_12h_display)` (NEW)
    - `ui.generated.period_row_template_pyqt (Ui_Form_period_row_template)`
  - **Standard Library**:
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtCore (Signal)`
    - `PySide6.QtWidgets (QButtonGroup, QWidget)`
- **Used by**:
  - `ui/dialogs/schedule_editor_dialog.py`
  - `ui/period_row_management.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.schedule_runtime
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/schedule_editor_dialog.py, ui/period_row_management.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/tag_widget.py`
- **Purpose**: UI widget component for tag widget
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.tags (get_default_tags, get_user_tags)` (NEW)
    - `tasks (add_user_task_tag, remove_user_task_tag)` (NEW)
    - `ui.generated.tag_widget_pyqt (Ui_Widget_tag)`
  - **Third-party**:
    - `PySide6.QtCore (Qt, Signal)`
    - `PySide6.QtWidgets (QInputDialog, QListWidgetItem, QMessageBox, QWidget)`
- **Used by**:
  - `ui/dialogs/task_edit_dialog.py`
  - `ui/widgets/task_settings_widget.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger, core.tags, tasks
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/task_edit_dialog.py, ui/widgets/task_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/task_settings_widget.py`
- **Purpose**: UI widget component for task settings widget
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_preferences)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `core.ui_management (_number_after_prefix, find_lowest_available_period_number)` (NEW)
    - `tasks (get_user_task_stats)` (NEW)
    - `ui.generated.task_settings_widget_pyqt (Ui_Form_task_settings)`
    - `ui.period_row_management (DEFAULT_PERIOD_DATA, add_period_row_to_layout, collect_period_data_from_widgets, load_period_widgets_for_category, remove_period_row_from_layout)` (NEW)
    - `ui.widgets.tag_widget (TagWidget)`
    - `ui.widgets.task_template_editor (TaskTemplateManagerWidget)` (NEW)
  - **Third-party**:
    - `PySide6.QtWidgets (QMessageBox, QWidget)`
- **Used by**:
  - `ui/dialogs/account_creator_dialog.py`
  - `ui/dialogs/task_management_dialog.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.ui_management, tasks, ui.period_row_management, ui.widgets.task_template_editor
- Removed: PySide6.QtWidgets, ui/dialogs/account_creator_dialog.py, ui/dialogs/task_management_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/task_template_editor.py`
- **Purpose**: UI widget component for task template editor
- **Dependencies**:
  - **Local**:
    - `core.error_handling (ValidationError, handle_errors)` (NEW)
    - `tasks.task_templates (MAX_CUSTOM_TASK_TEMPLATES, normalize_custom_task_templates)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `copy (deepcopy)`
    - `uuid (uuid4)`
  - **Third-party**:
    - `PySide6.QtCore (QTime, Qt)`
    - `PySide6.QtWidgets (QAbstractItemView, QCheckBox, QComboBox, QDialog, QDialogButtonBox, QFormLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton, QSpinBox, QTableWidget, QTableWidgetItem, QTextEdit, QTimeEdit, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/widgets/task_settings_widget.py`

**Dependency Changes**:
- Added: core.error_handling, tasks.task_templates
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/widgets/task_settings_widget.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `ui/widgets/user_profile_settings_widget.py`
- **Purpose**: UI widget component for user profile settings widget
- **Dependencies**:
  - **Local**:
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger, setup_logging)` (NEW)
    - `ui.generated.user_profile_settings_widget_pyqt (Ui_Form_user_profile_settings)`
    - `ui.widgets.dynamic_list_container (DynamicListContainer)`
  - **Standard Library**:
    - `copy (deepcopy)`
    - `typing (Any)`
  - **Third-party**:
    - `PySide6.QtCore (QDate, Qt)`
    - `PySide6.QtWidgets (QLabel, QLineEdit, QVBoxLayout, QWidget)`
- **Used by**:
  - `ui/dialogs/user_profile_dialog.py`

**Dependency Changes**:
- Added: core.error_handling, core.logger
- Removed: PySide6.QtCore, PySide6.QtWidgets, ui/dialogs/user_profile_dialog.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

### `user/` - User data and context

#### `user/__init__.py`
- **Purpose**: User data module for __init__
- **Dependencies**:
  - **Third-party**:
    - `context_manager (UserContextManager, user_context_manager)`
    - `user_context (UserContext)`
    - `user_preferences (UserPreferences)`
- **Used by**: None (not imported by other modules)

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `user/context_manager.py`
- **Purpose**: User data module for context_manager
- **Dependencies**:
  - **Local**:
    - `ai.context.chatbot_context (build_chatbot_context_dict)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.time_utilities (now_timestamp_full)` (NEW)
  - **Standard Library**:
    - `copy (deepcopy)`
    - `threading`
    - `time`
    - `typing (Any)`
- **Used by**:
  - `ai/chat/action_planner.py`
  - `ai/chat/chatbot.py`
  - `ai/context/assembly.py`
  - `ai/context/lifecycle.py`

**Dependency Changes**:
- Added: ai.context.chatbot_context, core.error_handling, core.logger, core.time_utilities
- Removed: ai/chat/action_planner.py, ai/chat/chatbot.py, ai/context/assembly.py, ai/context/lifecycle.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `user/profile_service.py`
- **Purpose**: User data module for profile_service
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, get_user_id_by_identifier, update_user_account, update_user_context)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
  - **Standard Library**:
    - `__future__ (annotations)`
    - `dataclasses (dataclass)`
    - `typing (Any)`
- **Used by**:
  - `communication/command_handlers/profile_handler.py`

**Dependency Changes**:
- Added: core, core.error_handling
- Removed: communication/command_handlers/profile_handler.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `user/user_context.py`
- **Purpose**: User context management
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, save_user_data)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.profile_v2_io (schedule_categories)` (NEW)
    - `core.schedule_utilities (get_active_schedules)` (NEW)
  - **Standard Library**:
    - `threading`
- **Used by**:
  - `core/schedule_runtime.py`
  - `scheduler/manager.py`

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.profile_v2_io, core.schedule_utilities
- Removed: core/schedule_runtime.py, scheduler/manager.py

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->

#### `user/user_preferences.py`
- **Purpose**: User preferences management
- **Dependencies**:
  - **Local**:
    - `core (get_user_data, update_user_preferences)` (NEW)
    - `core.error_handling (handle_errors)` (NEW)
    - `core.logger (get_component_logger)` (NEW)
    - `core.schedule_runtime (is_schedule_period_active, set_schedule_period_active)` (NEW)
- **Used by**: None (not imported by other modules)

**Dependency Changes**:
- Added: core, core.error_handling, core.logger, core.schedule_runtime

<!-- MANUAL_ENHANCEMENT_START -->
<!-- Add any additional context, key functions, or special considerations here -->
<!-- MANUAL_ENHANCEMENT_END -->
