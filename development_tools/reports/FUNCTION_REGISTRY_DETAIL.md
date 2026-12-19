# Function Registry - MHM Project

> **File**: `development_tools/reports/FUNCTION_REGISTRY_DETAIL.md`
> **Generated**: This file is auto-generated. Do not edit manually.
> **Last Generated**: 2026-12-19 12:53:49
> **Source**: `python development_tools/generate_function_registry.py` - Function Registry Generator
> **Audience**: Human developer and AI collaborators  
> **Purpose**: Complete registry of all functions and classes in the MHM codebase  
> **Status**: **ACTIVE** - Auto-generated from codebase analysis with template enhancement

> **See [README.md](../README.md) for complete navigation and project overview**
> **See [ARCHITECTURE.md](../ARCHITECTURE.md) for system architecture and design**
> **See [TODO.md](../TODO.md) for current documentation priorities**

## Overview

### **Function Documentation Coverage: 89.1% [WARNING] NEEDS ATTENTION**
- **Files Scanned**: 339
- **Functions Found**: 3438
- **Methods Found**: 1768
- **Classes Found**: 306
- **Total Items**: 5206
- **Functions Documented**: 3066
- **Methods Documented**: 1574
- **Classes Documented**: 233
- **Total Documented**: 4640
- **Template-Generated**: 88
- **Last Updated**: 2026-12-19

**Status**: [WARNING] **GOOD** - Most functions documented, some gaps remain

**Template Enhancement**: This registry now includes automatic template generation for:
- **Auto-generated Qt functions** (qtTrId, setupUi, retranslateUi)
- **Test functions** (with scenario-based descriptions)
- **Special Python methods** (__init__, __new__, __post_init__, etc.)
- **Constructor methods** and **main functions**

**Note**: This registry is automatically generated from the actual codebase. Functions without docstrings are marked as needing documentation. Template-generated documentation is applied to improve coverage.

## Function Categories

### **Core System Functions** (739)
Core system utilities, configuration, error handling, and data management functions.

### **Communication Functions** (960)
Bot implementations, channel management, and communication utilities.

### **User Interface Functions** (579)
UI dialogs, widgets, and user interaction functions.

### **User Management Functions** (30)
User context, preferences, and data management functions.

### **Task Management Functions** (204)
Task management and scheduling functions.

### **Test Functions** (0)
Test functions and testing utilities.

## Module Organization

### `ai/` - Unknown Directory

#### `ai/__init__.py`

#### `ai/chat/__init__.py`

#### `ai/chat/action_boundaries.py`
**Functions:**
- [OK] `find_false_crud_claims(text)` - Return human-readable labels for false completed-action claims in *text*.
- [OK] `is_uninterpretable_user_prompt(text)` - True when the message has no letters and is not a usable command or question.
- [OK] `response_has_false_crud_claim(text)` - True when *text* appears to claim a CRUD action completed without evidence.

#### `ai/chat/action_planner.py`
**Functions:**
- [OK] `_build_action_request_from_fields(fields)` - Validate one action block and return a request or downgrade plan.
- [OK] `_build_execute_plan(planner_output)` - Build an execute_action plan or downgrade to clarify/answer_only.
- [OK] `_clip_planner_turn(text)` - Return a short user-turn snippet for compact planning prompts.
- [OK] `_entity_value_grounded_in_message(value, source_message)` - Return True when a free-text entity value is supported by the user message.
- [OK] `_extract_entities_from_fields(fields)` - Map planner entity keys to handler entity names.
- [OK] `_format_planning_user_content(user_message, recent_turns)` - Build the compact user-role payload for the action planner.
- [OK] `_missing_field_question(field_name)` - Return a calm clarification question for a missing planner field.
- [OK] `_needs_assistant_reference(message)` - Do not send a previous assistant reply for self-contained requests.
- [OK] `_normalize_action_name(raw_action, known_intents)` - Normalize ACTION lines to live parser intent names.
- [OK] `_normalize_intent(raw_intent)` - Normalize planner intent labels.
- [OK] `_parse_confidence(raw_confidence)` - Parse a confidence score from planner output.
- [OK] `_parse_key_value_fields(text)` - Parse INTENT/ACTION/entity key-value lines from planner output.
- [OK] `_parse_plan_structure(text)` - Parse shared planner fields and ordered per-action blocks.
- [OK] `_planner_grounding_text(source_message, recent_turns)` - Combine the current message with recent user turns for entity grounding.
- [OK] `_recent_assistant_turns_for_planning(user_id)` - Load only the latest assistant reply for explicitly selected follow-ups.
- [OK] `_recent_user_turns_for_planning(user_id, current_message)` - Return the last few distinct user turns, excluding the current message.
- [OK] `_selected_assistant_grounding(source, assistant_turns)` - Ground entities only in a suggestion the user explicitly selects.
- [OK] `_trim_planner_output(planner_output)` - Drop common local-model trailing junk after the first plan block.
- [OK] `answer_only_plan(source_message)` - Return a safe answer-only plan.
- [OK] `build_planning_messages(self, user_id, user_message)` - Build compact OpenAI messages for action planning.

Full context envelopes are omitted to keep planning focused.
At most two recent user turns are included so follow-ups
like "add that as a task" can reuse a title the user already stated.
- [OK] `clarify_plan(source_message, question)` - Return a clarification plan with one user-facing question.
- [OK] `get_action_planner()` - Return the shared action planner.
- [OK] `parse_action_plan_from_text(planner_output)` - Parse model planner output into a validated AIActionPlan.
- [OK] `plan_from_message(self, user_message)` - Call the model (when available) and parse an action plan.
- [OK] `plan_from_text(self, planner_output)` - Parse planner output text into an action plan (test and replay helper).
**Classes:**
- [OK] `ActionPlanner` - Plan product-AI responses and optional app actions from user messages.
  - [OK] `ActionPlanner.build_planning_messages(self, user_id, user_message)` - Build compact OpenAI messages for action planning.

Full context envelopes are omitted to keep planning focused.
At most two recent user turns are included so follow-ups
like "add that as a task" can reuse a title the user already stated.
  - [OK] `ActionPlanner.plan_from_message(self, user_message)` - Call the model (when available) and parse an action plan.
  - [OK] `ActionPlanner.plan_from_text(self, planner_output)` - Parse planner output text into an action plan (test and replay helper).

#### `ai/chat/chatbot.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the object.
- [OK] `__new__(cls)` - Create a new instance.
- [OK] `_build_contextual_summary(self, context)` - Build a concise context summary used for logging and fallback personalization.
- [OK] `_build_response_generation_request(self, mode, user_prompt, user_id)` - Build messages and generation parameters based on response mode.
- [OK] `_cache_response_if_needed(self, mode, prompt_for_key, uid_for_key, ptype, response)` - Cache successful non-chat responses.
- [OK] `_call_openai_api(self, messages, max_tokens, temperature, timeout)` - Make an API call to OpenAI and keep that call's failure reason.
- [OK] `_clean_system_prompt_leaks(self, response)` - Remove leaked system prompt metadata (delegates to ai.chat.response_postprocess).
- [OK] `_detect_resource_constraints(self)` - Detect if system is resource-constrained.
- [OK] `_ensure_openai_available(self)` - Ensure OpenAI availability by retrying connection if needed.
- [OK] `_fallback_response_for_unavailable_lm(self, user_prompt, user_id, mode)` - Return contextual fallback when OpenAI is unavailable.
- [OK] `_finalize_contextual_response(self, user_prompt, response, context, profile)` - Apply chat post-processing plus Phase 6 coherence and wellness honesty.
- [OK] `_get_adaptive_timeout(self, base_timeout)` - Get adaptive timeout based on system resources.
- [OK] `_get_cached_non_chat_response(self, mode, prompt_for_key, uid_for_key, ptype, user_prompt, user_id)` - Return cached response for non-chat modes when eligible.
- [OK] `_interaction_type_for_mode(self, mode)` - Map response mode to interaction type for structured logging.
- [OK] `_is_data_analysis_question(self, user_prompt)` - Detect prompts that should bypass contextual cache for fresh data.
- [OK] `_is_valid_timeout(self, timeout)` - Validate timeout input type for response generation.
- [OK] `_make_cache_key_inputs(self, mode, user_prompt, user_id)` - Create consistent cache key inputs with validation.

Returns:
    tuple: (user_prompt, user_id, mode)
- [OK] `_normalize_response_mode(self, mode, user_prompt)` - Normalize generation mode to supported values.
- [OK] `_optimize_prompt(self, user_prompt, context)` - Create optimized messages array for OpenAI API.
- [OK] `_post_process_generated_response(self, mode, result, user_prompt)` - Post-process model output into final user-visible response.
- [OK] `_record_contextual_interaction(self, user_id, user_prompt, response)` - Persist contextual response and conversation history.
- [OK] `_refresh_openai_availability(self)` - Update openai_available from a live connection test.
- [OK] `_smart_truncate_response(self, text, max_chars, max_words)` - Smartly truncate response (delegates to ai.chat.response_postprocess).
- [OK] `_store_chat_mode_interaction(self, mode, user_id, user_prompt, response)` - Persist chat interactions for conversation context.
- [OK] `_test_openai_connection(self)` - Test connection to OpenAI (delegates to ai.client.openai_client).
- [OK] `_text_from_lm_call(result)` - Return response text, and the failure reason when there is no text.
- [OK] `_text_when_model_is_unavailable(mode, user_prompt, user_id)` - Return parser-safe text for command modes, and a conversational fallback otherwise.
- [OK] `async_generate_response(self, user_prompt, user_id)` - Async variant if you need to integrate with an async context.
- [OK] `generate_contextual_response(self, user_id, user_prompt, timeout)` - Generate a context-aware response using comprehensive user data.
Integrates with existing UserContext and UserPreferences systems.
- [OK] `generate_greeting_reply(self, user_prompt, user_id)` - Answer a hello without check-in statistics or a full context prompt.

The local model is loaded with a small context window. A greeting does not
need that packet, and a failed call used to fall through to a habit statistic.
- [OK] `generate_personalized_message(self, user_id, timeout)` - Generate a personalized message from the selected data source.
Profile messages use recent deliveries to avoid repetition and request
fresh generation. Uses longer timeout since this is not real-time.

When skip_cache is True (admin test sends), bypass the response cache and
ask the model for fresh wording so back-to-back tests are not identical.
- [OK] `generate_quick_response(self, user_prompt, user_id)` - Generate a quick response for real-time chat (Discord, etc.).
Uses shorter timeout optimized for responsiveness.
- [OK] `generate_response(self, user_prompt, timeout, user_id, mode)` - Generate a basic AI response from user_prompt, using OpenAI API.
Uses adaptive timeout to prevent blocking for too long with improved performance optimizations.
- [OK] `get_ai_chatbot()` - Return the shared AIChatBot instance.
- [OK] `get_ai_status(self)` - Get detailed status information about the AI system.
- [OK] `is_ai_available(self)` - Check if the AI model is available and functional.
- [OK] `reload_system_prompt(self)` - Reload the system prompt from file (useful for development and testing).
- [OK] `test_system_prompt_integration(self)` - Test the system prompt integration and return status information.
**Classes:**
- [OK] `AIChatBotSingleton` - A Singleton container for OpenAI API client.
  - [OK] `AIChatBotSingleton.__init__(self)` - Initialize the object.
  - [OK] `AIChatBotSingleton.__new__(cls)` - Create a new instance.
  - [OK] `AIChatBotSingleton._build_contextual_summary(self, context)` - Build a concise context summary used for logging and fallback personalization.
  - [OK] `AIChatBotSingleton._build_response_generation_request(self, mode, user_prompt, user_id)` - Build messages and generation parameters based on response mode.
  - [OK] `AIChatBotSingleton._cache_response_if_needed(self, mode, prompt_for_key, uid_for_key, ptype, response)` - Cache successful non-chat responses.
  - [OK] `AIChatBotSingleton._call_openai_api(self, messages, max_tokens, temperature, timeout)` - Make an API call to OpenAI and keep that call's failure reason.
  - [OK] `AIChatBotSingleton._clean_system_prompt_leaks(self, response)` - Remove leaked system prompt metadata (delegates to ai.chat.response_postprocess).
  - [OK] `AIChatBotSingleton._detect_resource_constraints(self)` - Detect if system is resource-constrained.
  - [OK] `AIChatBotSingleton._ensure_openai_available(self)` - Ensure OpenAI availability by retrying connection if needed.
  - [OK] `AIChatBotSingleton._fallback_response_for_unavailable_lm(self, user_prompt, user_id, mode)` - Return contextual fallback when OpenAI is unavailable.
  - [OK] `AIChatBotSingleton._finalize_contextual_response(self, user_prompt, response, context, profile)` - Apply chat post-processing plus Phase 6 coherence and wellness honesty.
  - [OK] `AIChatBotSingleton._get_adaptive_timeout(self, base_timeout)` - Get adaptive timeout based on system resources.
  - [OK] `AIChatBotSingleton._get_cached_non_chat_response(self, mode, prompt_for_key, uid_for_key, ptype, user_prompt, user_id)` - Return cached response for non-chat modes when eligible.
  - [OK] `AIChatBotSingleton._interaction_type_for_mode(self, mode)` - Map response mode to interaction type for structured logging.
  - [OK] `AIChatBotSingleton._is_data_analysis_question(self, user_prompt)` - Detect prompts that should bypass contextual cache for fresh data.
  - [OK] `AIChatBotSingleton._is_valid_timeout(self, timeout)` - Validate timeout input type for response generation.
  - [OK] `AIChatBotSingleton._make_cache_key_inputs(self, mode, user_prompt, user_id)` - Create consistent cache key inputs with validation.

Returns:
    tuple: (user_prompt, user_id, mode)
  - [OK] `AIChatBotSingleton._normalize_response_mode(self, mode, user_prompt)` - Normalize generation mode to supported values.
  - [OK] `AIChatBotSingleton._optimize_prompt(self, user_prompt, context)` - Create optimized messages array for OpenAI API.
  - [OK] `AIChatBotSingleton._post_process_generated_response(self, mode, result, user_prompt)` - Post-process model output into final user-visible response.
  - [OK] `AIChatBotSingleton._record_contextual_interaction(self, user_id, user_prompt, response)` - Persist contextual response and conversation history.
  - [OK] `AIChatBotSingleton._refresh_openai_availability(self)` - Update openai_available from a live connection test.
  - [OK] `AIChatBotSingleton._smart_truncate_response(self, text, max_chars, max_words)` - Smartly truncate response (delegates to ai.chat.response_postprocess).
  - [OK] `AIChatBotSingleton._store_chat_mode_interaction(self, mode, user_id, user_prompt, response)` - Persist chat interactions for conversation context.
  - [OK] `AIChatBotSingleton._test_openai_connection(self)` - Test connection to OpenAI (delegates to ai.client.openai_client).
  - [OK] `AIChatBotSingleton.async_generate_response(self, user_prompt, user_id)` - Async variant if you need to integrate with an async context.
  - [OK] `AIChatBotSingleton.generate_contextual_response(self, user_id, user_prompt, timeout)` - Generate a context-aware response using comprehensive user data.
Integrates with existing UserContext and UserPreferences systems.
  - [OK] `AIChatBotSingleton.generate_greeting_reply(self, user_prompt, user_id)` - Answer a hello without check-in statistics or a full context prompt.

The local model is loaded with a small context window. A greeting does not
need that packet, and a failed call used to fall through to a habit statistic.
  - [OK] `AIChatBotSingleton.generate_personalized_message(self, user_id, timeout)` - Generate a personalized message from the selected data source.
Profile messages use recent deliveries to avoid repetition and request
fresh generation. Uses longer timeout since this is not real-time.

When skip_cache is True (admin test sends), bypass the response cache and
ask the model for fresh wording so back-to-back tests are not identical.
  - [OK] `AIChatBotSingleton.generate_quick_response(self, user_prompt, user_id)` - Generate a quick response for real-time chat (Discord, etc.).
Uses shorter timeout optimized for responsiveness.
  - [OK] `AIChatBotSingleton.generate_response(self, user_prompt, timeout, user_id, mode)` - Generate a basic AI response from user_prompt, using OpenAI API.
Uses adaptive timeout to prevent blocking for too long with improved performance optimizations.
  - [OK] `AIChatBotSingleton.get_ai_status(self)` - Get detailed status information about the AI system.
  - [OK] `AIChatBotSingleton.is_ai_available(self)` - Check if the AI model is available and functional.
  - [OK] `AIChatBotSingleton.reload_system_prompt(self)` - Reload the system prompt from file (useful for development and testing).
  - [OK] `AIChatBotSingleton.test_system_prompt_integration(self)` - Test the system prompt integration and return status information.

#### `ai/chat/conversation_coherence.py`
**Functions:**
- [OK] `_needs_conversation_repair(response)` - Recognize explicit nonanswers; topic words alone never justify a rewrite.
- [OK] `align_response_to_conversation_topic(user_prompt, response, conversation_history)` - Tie follow-up answers back to a topic or fact the user raised recently.
- [OK] `detect_fact_follow_up_keys(user_prompt)` - Return fact keys the current user prompt is asking about.
- [OK] `extract_recent_user_topics(conversation_history)` - Infer coarse topics from recent user messages.
- [OK] `extract_stated_conversation_facts(conversation_history)` - Extract explicit personal facts the user stated in recent turns.
- [OK] `reinforce_stated_facts_if_needed(user_prompt, response, conversation_history)` - If the user asks about a fact they already stated and the reply omits it,
answer with the stated fact instead of a vague or forgetful reply.

#### `ai/chat/interaction_types.py`
**Functions:**
- [OK] `interaction_type_for_mode(mode)` - Map generate_response mode strings to interaction types.
**Classes:**
- [OK] `AIInteractionType` - Why the system is calling AI and what shape of output is expected.

#### `ai/chat/profile_message_variety.py`
**Functions:**
- [OK] `build_profile_variety_prompt(user_id)` - Supply bounded repetition examples, without treating them as profile facts.

#### `ai/chat/response_generator.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `create_comprehensive_context_prompt(self, user_id, user_prompt, envelope)` - Create a comprehensive context prompt with all user data for OpenAI.
- [OK] `get_response_generator()` - Return the shared response generator.
**Classes:**
- [OK] `ResponseGenerator` - Build conversational prompts for OpenAI chat calls.
  - [OK] `ResponseGenerator.__init__(self)` - Special Python method
  - [OK] `ResponseGenerator.create_comprehensive_context_prompt(self, user_id, user_prompt, envelope)` - Create a comprehensive context prompt with all user data for OpenAI.

#### `ai/chat/response_postprocess.py`
**Functions:**
- [OK] `_first_nonempty_line_looks_like_user_prose(text)` - Return whether the first meaningful response line looks like natural prose.
- [OK] `_line_is_letter_signoff(line)` - True when a line is a letter closing, signature, soft closer, or meta note.
- [OK] `_needs_content_repair(response)` - Recognize empty deflections; never replace an answer just for its topic.
- [OK] `_response_is_mostly_instruction_leak(text)` - True when the remaining text looks like leaked prompt instructions, not chat.
- [OK] `_response_starts_with_code_artifact(text)` - Return whether the response begins with a leaked code artifact.
- [OK] `_truncate_at_first_leak(text, patterns)` - Return text truncated before the earliest leak pattern match.
- [OK] `clean_system_prompt_leaks(response)` - Remove leaked system prompt metadata from AI responses.
Prevents meta-text like "User Context:" from appearing in user-facing output.
- [OK] `collapse_persona_definition_echo(user_prompt, response)` - Replace verbatim persona-instruction dumps with a short user-facing intro.
- [OK] `collapse_salutation_newlines(text)` - Put the message body on the same line as Hi/Hey Name.
- [OK] `find_response_leak_markers(text)` - Return leak marker substrings still present in user-visible text.
- [OK] `keep_first_personalized_block(text)` - When the model returns multiple draft messages, keep only the first greeting block.
- [OK] `normalize_personalized_greeting(text)` - Rewrite Dear Name to Hi Name, and normalize greeting punctuation to a period.
- [OK] `polish_greeting_response(response, user_prompt)` - Drop immediate help offers when the reply already answers a greeting/feeling question.
- [OK] `repair_action_status_reply(user_prompt, response)` - Keep chat answers about prior task creation explicit and non-speculative.
- [OK] `repair_command_clarification_reply(user_prompt, response)` - Replace unsafe UI guesses with a direct clarification question.
- [OK] `repair_direct_fact_reply(user_prompt, response)` - Ensure a direct fact request receives an actual, concise fact.
- [OK] `repair_direct_helpful_reply(user_prompt, response)` - Return a concrete tip when a direct helpful request produced unusable text.
- [OK] `repair_emotional_support_reply(user_prompt, response)` - Provide a grounded, relevant reply to direct stress or emotional disclosures.
- [OK] `repair_focus_reply(user_prompt, response)` - Replace unusable focus advice with one concrete prioritization step.
- [OK] `repair_short_story_mismatch(user_prompt, response)` - Return a brief story when a direct story request gets an obvious chat redirect.
- [OK] `repair_simple_arithmetic_reply(user_prompt, response)` - Answer a direct integer-addition question without model drift or refusal.
- [OK] `repair_symbol_only_topic_reply(user_prompt, response)` - Repair ungrounded reassurance about symbols; preserve natural clarification.
- [OK] `repair_truncated_response_tail(response)` - Remove fake multi-turn continuations and dangling markdown tails.
- [OK] `repair_unexecuted_chat_create_reply(user_prompt, response)` - Correct false success or a nonanswer without guessing account capabilities.
- [OK] `repair_vague_capabilities_reply(user_prompt, response)` - Answer capability questions with a concise list of supported features.
- [OK] `sanitize_false_crud_claims(response)` - Drop lines/sentences that falsely claim completed actions without evidence.
- [OK] `smart_truncate_response(text, max_chars, max_words)` - Prefer the last complete sentence that fits both limits.
- [OK] `strip_instruction_tuning_markers(text)` - Remove fine-tuning delimiter leaks (e.g. '## INPUT ##OUTPUT') from model output.
- [OK] `strip_letter_signoffs(text)` - Remove email-style closings, soft day-wishes, dash signatures, and meta notes.
- [OK] `strip_markup_and_tutorial_leaks(response)` - Remove HTML, comments, context_override blocks, and tutorial/code continuations.
- [OK] `strip_product_ai_category_leaks(response)` - Remove leaked product-AI category tags and prompt-section bodies from replies.
- [OK] `strip_ungrounded_checkin_claims(text)` - Drop sentences that cite check-ins when the prompt had no Recent check-ins data.
- [OK] `trim_verbose_reply_for_simple_prompt(user_prompt, response)` - Keep capability/identity answers concise when the user asked a short question.

#### `ai/chat/wellness_status.py`
**Functions:**
- [OK] `_preferred_name_prefix(context)` - Return a preferred-name salutation prefix when profile data includes one.
- [OK] `_reply_from_health_only(prefix, health_text)` - Build a wellness reply grounded in health data when check-ins are weak or absent.
- [OK] `build_honest_wellness_status_reply(context)` - Return a supportive reply that does not invent wellness metrics.
- [OK] `context_has_wellness_data(context)` - True when context includes check-in, mood trend, or recent health guidance.
- [OK] `is_wellness_status_question(prompt)` - True when the user asks for a personal wellness or progress read.
- [OK] `reinforce_wellness_honesty_if_needed(user_prompt, response, context)` - Repair missing-data claims, nonanswers, and explicit aggregate mismatches.

#### `ai/client/__init__.py`

#### `ai/client/cache_manager.py`
**Functions:**
- [OK] `__init__(self, max_size, ttl)` - Initialize the response cache
- [OK] `__init__(self, ttl, max_size)` - Initialize the context cache
- [OK] `_cleanup_lru(self)` - Remove least recently used items
- [OK] `_expired_keys_from_items(items, ttl, timestamp_getter)` - Return cache keys whose stored timestamp is outside the configured TTL.
- [OK] `_generate_key(self, prompt, user_id, prompt_type)` - Generate cache key from prompt, user context, and prompt type
- [OK] `_matching_entry_keys(self, predicate)` - Collect response-cache keys matching a CacheEntry predicate.
- [OK] `_remove_entry(self, key)` - Remove an entry from the cache
- [OK] `clear(self)` - Clear all cached responses
- [OK] `clear(self)` - Clear all cached contexts
- [OK] `clear_expired(self)` - Remove all expired entries from the cache
- [OK] `clear_expired(self)` - Remove all expired contexts
- [OK] `get(self, prompt, user_id, prompt_type)` - Get cached response if available and not expired
- [OK] `get(self, user_id)` - Get cached context for a user
- [OK] `get_context_cache()` - Get the global context cache instance
- [OK] `get_entries_by_type(self, prompt_type)` - Get all cache entries for a specific prompt type
- [OK] `get_response_cache()` - Get the global response cache instance
- [OK] `get_stats(self)` - Get cache statistics
- [OK] `remove_entries_by_type(self, prompt_type)` - Remove all cache entries for a specific prompt type
- [OK] `remove_user_entries(self, user_id)` - Remove all cache entries for a specific user
- [OK] `remove_user_entries(self, user_id)` - Forget only the selected user's cached context.
- [OK] `set(self, prompt, response, user_id, prompt_type, metadata)` - Cache a response
- [OK] `set(self, user_id, context)` - Cache context for a user
**Classes:**
- [OK] `CacheEntry` - Entry in the response cache
- [OK] `ContextCache` - Cache for user context information
  - [OK] `ContextCache.__init__(self, ttl, max_size)` - Initialize the context cache
  - [OK] `ContextCache.clear(self)` - Clear all cached contexts
  - [OK] `ContextCache.clear_expired(self)` - Remove all expired contexts
  - [OK] `ContextCache.get(self, user_id)` - Get cached context for a user
  - [OK] `ContextCache.remove_user_entries(self, user_id)` - Forget only the selected user's cached context.
  - [OK] `ContextCache.set(self, user_id, context)` - Cache context for a user
- [OK] `ResponseCache` - Simple in-memory cache for AI responses to avoid repeated calculations
  - [OK] `ResponseCache.__init__(self, max_size, ttl)` - Initialize the response cache
  - [OK] `ResponseCache._cleanup_lru(self)` - Remove least recently used items
  - [OK] `ResponseCache._generate_key(self, prompt, user_id, prompt_type)` - Generate cache key from prompt, user context, and prompt type
  - [OK] `ResponseCache._matching_entry_keys(self, predicate)` - Collect response-cache keys matching a CacheEntry predicate.
  - [OK] `ResponseCache._remove_entry(self, key)` - Remove an entry from the cache
  - [OK] `ResponseCache.clear(self)` - Clear all cached responses
  - [OK] `ResponseCache.clear_expired(self)` - Remove all expired entries from the cache
  - [OK] `ResponseCache.get(self, prompt, user_id, prompt_type)` - Get cached response if available and not expired
  - [OK] `ResponseCache.get_entries_by_type(self, prompt_type)` - Get all cache entries for a specific prompt type
  - [OK] `ResponseCache.get_stats(self)` - Get cache statistics
  - [OK] `ResponseCache.remove_entries_by_type(self, prompt_type)` - Remove all cache entries for a specific prompt type
  - [OK] `ResponseCache.remove_user_entries(self, user_id)` - Remove all cache entries for a specific user
  - [OK] `ResponseCache.set(self, prompt, response, user_id, prompt_type, metadata)` - Cache a response

#### `ai/client/openai_client.py`
**Functions:**
- [OK] `_apply_text_budget(messages, indexes, budget)` - Write each selected message so their combined text stays within budget.
- [OK] `_context_char_budget(completion_tokens)` - Return how many prompt characters fit beside the reserved completion.
- [OK] `_keep_text_tail(content, budget)` - Keep the end of text, starting on the next line when a cut lands mid-line.
- [OK] `_shrink_system_prompt(content, budget)` - Keep the start of the instructions and the start of the user context.
- [OK] `call_openai_api(messages, max_tokens, temperature, timeout)` - Return text from one policy-controlled Responses request.
- [OK] `complete_openai_chat(messages, max_tokens, temperature, timeout)` - Request bounded text; keep errors on this call and never log credentials.

Temperature is retained in the application interface, but omitted from the
wire request so sampling uses the model defaults. Stop sequences are applied locally.
- [OK] `fit_messages_to_context(messages, completion_tokens)` - Shrink system and user text so the request stays inside the configured app input budget.

The start of the instructions is kept. The end of the user message is kept.
The combined text never exceeds the character budget.
- [OK] `test_openai_connection()` - Check model access without generating or paying for a test completion.
**Classes:**
- [OK] `OpenAICompletion` - Text from one Responses API call, and why the text is missing.

#### `ai/context/__init__.py`

#### `ai/context/analytics.py`

#### `ai/context/assembly.py`
**Functions:**
- [OK] `_append_activity_and_mood_trends_from_envelope(parts, structured)` - Append activity counts and mood trend summaries from envelope data.
- [OK] `_append_checkin_summary_from_envelope(parts, structured)` - Append check-in summary text from envelope check-in data.
- [OK] `_append_conversation_history_from_envelope(parts, structured)` - Append recent conversation history, including in-memory session turns.
- [OK] `_append_feature_enablement_from_envelope(parts, structured)` - Append feature availability lines from envelope sections.
- [OK] `_append_health_guidance_from_envelope(parts, structured)` - Append recent wellness patterns then tone guidance from envelope health data.
- [OK] `_append_recent_sent_messages_from_envelope(parts, structured)` - Append recent automated message context from envelope message data.
- [OK] `_append_schedule_details_from_envelope(parts, structured)` - Append active schedule details from envelope schedule data.
- [OK] `_append_task_data_from_envelope(parts, structured)` - Append task summary context from envelope task data.
- [OK] `_append_task_reminder_from_messages(parts, recent_sent_all)` - Append task-reminder context from recent sent messages.
- [OK] `_append_today_checkin_status_from_envelope(parts, structured, user_id)` - Append today's check-in completion status from envelope data.
- [OK] `_assemble_product_flow_messages(flow_name, user_id, user_prompt)` - Shared builder for product-AI flow message arrays.
- [OK] `_merge_conversation_history_for_prompt(structured, user_id)` - Merge disk-backed envelope history with in-memory session exchanges.
- [OK] `_profile_context_from_envelope(envelope)` - Build the profile/context dict expected by existing phrasing helpers.
- [OK] `_session_conversation_history(user_id)` - Load in-memory session exchanges for prompt merging.
- [OK] `assemble_action_result_messages(user_id, user_prompt, result_metadata)` - Build system + user messages for result-aware response generation.
- [OK] `assemble_comprehensive_messages(user_id, user_prompt)` - Build system + user messages for comprehensive conversational generation.
- [OK] `build_context_parts(user_id, envelope)` - Assemble natural-language context lines for the system prompt.

#### `ai/context/chatbot_context.py`
**Functions:**
- [OK] `_conversation_insights_from_chats(recent_chats)` - Derive lightweight topic tags from recent chat interaction rows.
- [OK] `build_chatbot_context_dict(user_id)` - Build the chatbot summary dict used by ``generate_contextual_response``.

New product-AI code should use ``AIContextEnvelope`` directly.

#### `ai/context/history.py`
**Functions:**
- [OK] `__init__(self, max_sessions_per_user, max_messages_per_session)` - Initialize the conversation history manager
- [OK] `__post_init__(self)` - Post-initialization setup
- [OK] `__post_init__(self)` - Post-initialization setup
- [OK] `_cleanup_old_sessions(self, user_id)` - Clean up old sessions for a user
- [OK] `add_message(self, user_id, role, content, metadata)` - Add a message to the active conversation session

Args:
    user_id: User ID
    role: Message role ("user" or "assistant")
    content: Message content
    metadata: Optional message metadata

Returns:
    True if message was added successfully
- [OK] `clear_history(self, user_id)` - Clear all conversation history for a user

Args:
    user_id: User ID

Returns:
    True if history was cleared successfully
- [OK] `delete_session(self, user_id, session_id)` - Delete a specific conversation session

Args:
    user_id: User ID
    session_id: Session ID to delete

Returns:
    True if session was deleted successfully
- [OK] `end_session(self, user_id)` - End the active conversation session for a user

Args:
    user_id: User ID

Returns:
    True if session was ended successfully
- [OK] `get_active_session(self, user_id)` - Get the active conversation session for a user

Args:
    user_id: User ID

Returns:
    Active conversation session or None
- [OK] `get_conversation_history()` - Get the global conversation history instance
- [OK] `get_conversation_summary(self, user_id, session_id)` - Get a summary of conversation history

Args:
    user_id: User ID
    session_id: Optional specific session ID

Returns:
    Conversation summary string
- [OK] `get_history(self, user_id, limit, include_metadata)` - Get conversation history for a user

Args:
    user_id: User ID
    limit: Maximum number of messages to return
    include_metadata: Whether to include message metadata

Returns:
    List of conversation messages
- [OK] `get_recent_messages(self, user_id, count)` - Get recent conversation messages for a user

Args:
    user_id: User ID
    count: Number of recent messages to return

Returns:
    List of recent conversation messages
- [OK] `get_session_messages(self, user_id, session_id)` - Get all messages from a specific session

Args:
    user_id: User ID
    session_id: Session ID

Returns:
    List of messages in the session
- [OK] `get_statistics(self, user_id)` - Get conversation statistics for a user

Args:
    user_id: User ID

Returns:
    Dictionary with conversation statistics
- [OK] `start_session(self, user_id, session_id)` - Start a new conversation session

Args:
    user_id: User ID
    session_id: Optional custom session ID

Returns:
    Session ID
**Classes:**
- [OK] `ConversationHistory` - Manages conversation history for AI interactions
  - [OK] `ConversationHistory.__init__(self, max_sessions_per_user, max_messages_per_session)` - Initialize the conversation history manager
  - [OK] `ConversationHistory._cleanup_old_sessions(self, user_id)` - Clean up old sessions for a user
  - [OK] `ConversationHistory.add_message(self, user_id, role, content, metadata)` - Add a message to the active conversation session

Args:
    user_id: User ID
    role: Message role ("user" or "assistant")
    content: Message content
    metadata: Optional message metadata

Returns:
    True if message was added successfully
  - [OK] `ConversationHistory.clear_history(self, user_id)` - Clear all conversation history for a user

Args:
    user_id: User ID

Returns:
    True if history was cleared successfully
  - [OK] `ConversationHistory.delete_session(self, user_id, session_id)` - Delete a specific conversation session

Args:
    user_id: User ID
    session_id: Session ID to delete

Returns:
    True if session was deleted successfully
  - [OK] `ConversationHistory.end_session(self, user_id)` - End the active conversation session for a user

Args:
    user_id: User ID

Returns:
    True if session was ended successfully
  - [OK] `ConversationHistory.get_active_session(self, user_id)` - Get the active conversation session for a user

Args:
    user_id: User ID

Returns:
    Active conversation session or None
  - [OK] `ConversationHistory.get_conversation_summary(self, user_id, session_id)` - Get a summary of conversation history

Args:
    user_id: User ID
    session_id: Optional specific session ID

Returns:
    Conversation summary string
  - [OK] `ConversationHistory.get_history(self, user_id, limit, include_metadata)` - Get conversation history for a user

Args:
    user_id: User ID
    limit: Maximum number of messages to return
    include_metadata: Whether to include message metadata

Returns:
    List of conversation messages
  - [OK] `ConversationHistory.get_recent_messages(self, user_id, count)` - Get recent conversation messages for a user

Args:
    user_id: User ID
    count: Number of recent messages to return

Returns:
    List of recent conversation messages
  - [OK] `ConversationHistory.get_session_messages(self, user_id, session_id)` - Get all messages from a specific session

Args:
    user_id: User ID
    session_id: Session ID

Returns:
    List of messages in the session
  - [OK] `ConversationHistory.get_statistics(self, user_id)` - Get conversation statistics for a user

Args:
    user_id: User ID

Returns:
    Dictionary with conversation statistics
  - [OK] `ConversationHistory.start_session(self, user_id, session_id)` - Start a new conversation session

Args:
    user_id: User ID
    session_id: Optional custom session ID

Returns:
    Session ID
- [OK] `ConversationMessage` - A single message in a conversation
  - [OK] `ConversationMessage.__post_init__(self)` - Post-initialization setup
- [OK] `ConversationSession` - A conversation session with multiple messages
  - [OK] `ConversationSession.__post_init__(self)` - Post-initialization setup

#### `ai/context/lifecycle.py`
**Functions:**
- [OK] `clear_user_ai_state(user_id)` - Forget runtime AI data without creating unused cache/history instances.

#### `ai/context/phraser.py`
**Functions:**
- [OK] `_append_feature_availability_line(parts, feature_status)` - Append the IMPORTANT feature-availability line, or the unknown fallback.
- [MISSING] `_checkin_completed_today(ts, user_id)` - No description
- [MISSING] `_feature_status_lines(user_id)` - No description
- [OK] `_habit_rate_line(verb, yes_count, answered, rate, total_entries)` - Phrase one habit as yeses out of answers. Omit it when it was never asked.

``answered`` of -1 means an older analysis object that only stored a rate
against every check-in. Those lines keep using the check-in count.
- [OK] `_phrase_feature_status_lines()` - Return the shared feature-availability phrases.
- [OK] `_phrase_mood_trend(parts, avg_mood, trend)` - Append the shared mood-average prompt line.
- [OK] `_phrase_recent_checkin_count(parts, count)` - Append the shared recent check-in count line.
- [OK] `_phrase_recent_sent_messages(parts, recent_sent_all)` - Append recent automated-message lines; return full list for follow-up helpers.
- [OK] `_phrase_schedule_details(parts)` - Append the shared active-schedule prompt lines.
- [OK] `_phrase_task_data(parts)` - Append the shared task-information prompt lines.
- [OK] `_phrase_task_reminder(parts, recent_sent_all)` - Append the shared latest-task-reminder prompt line.
- [OK] `_phrase_today_checkin_status(parts)` - Append the shared today-check-in prompt line.
- [OK] `append_activity_and_mood_trends(parts, user_id, context)` - Recent activity counts and mood trend summary from chatbot context dict.
- [OK] `append_checkin_summary(parts, user_id)` - Recent check-in analytics phrased from ``analyze_checkin_entries``.
- [MISSING] `append_conversation_history(parts, context)` - No description
- [OK] `append_current_datetime_context(parts, user_id)` - Prepend current date/time awareness for the user's account timezone.
- [OK] `append_feature_enablement(parts, user_id)` - Tell the model which product features are enabled for this user.
- [OK] `append_health_guidance(parts, user_id)` - Append recent wellness patterns then tone guidance for chat prompts.
- [OK] `append_profile_sections(parts, context)` - Profile, neurodivergent context, and goals from chatbot context dict.
- [OK] `append_recent_sent_messages(parts, user_id)` - Return full recent_sent list for task-reminder follow-up.
- [MISSING] `append_schedule_details(parts, user_id, context)` - No description
- [MISSING] `append_task_data(parts, user_id)` - No description
- [MISSING] `append_task_reminder(parts, recent_sent_all)` - No description
- [MISSING] `append_today_checkin_status(parts, user_id)` - No description
- [OK] `phrase_checkin_summary(analysis, recent_checkins)` - Turn ``ContextAnalysis`` check-in metrics into natural-language summary text.
- [OK] `phrase_current_datetime_context(user_id)` - Return an authoritative 'now' line for product-AI prompts.

#### `ai/context/service.py`
**Functions:**
- [OK] `_build_action_catalog_context()` - Build action catalog context for prompt/action planning.
- [OK] `_build_analytics_context(sections)` - Build compact analytics summaries from already-loaded context sections.
- [OK] `_build_checkin_context(user_id)` - Build structured check-in context through check-in service APIs.
- [OK] `_build_conversation_context(user_id, include_conversation_history)` - Build recent conversation context when enabled.
- [OK] `_build_health_context(user_id)` - Build safe AI-facing health guidance context.
- [OK] `_build_message_context(user_id, preferences)` - Build structured message context through message data APIs.
- [OK] `_build_notebook_context(user_id)` - Build a small notebook slice for the model context window.
- [OK] `_build_schedule_context(schedules)` - Build structured schedule context and active schedule summary.
- [OK] `_build_task_context(user_id)` - Build structured task context through task service APIs.
- [OK] `_build_temporal_context(user_id)` - Build structured current date/time context for the user's timezone.
- [OK] `_default_prompt_text(name, data)` - Build compact prompt text for a context section.
- [OK] `_format_account(account)` - Format account fields into compact prompt text.
- [OK] `_format_personal_context(personal_context)` - Format personal context fields into compact prompt text.
- [OK] `_format_preferences(preferences)` - Format preference fields into compact prompt text.
- [OK] `_notebook_context_item(entry)` - Keep a title or short summary, and leave the full entry text out.
- [OK] `_notebook_summary(entry)` - Return a short label for an entry that has no title.
- [OK] `_replace_included(section, included)` - Return a copy of a context section with a new inclusion flag.
- [OK] `_section(name, data, prompt_text)` - Create a normalized context section with optional prompt text.
- [OK] `_select_prompt_sections(prompt_request, sections)` - Select prompt sections relevant to the current user request.
- [OK] `_unwrap_section(user_data, section_name)` - Return a normalized section payload from get_user_data output.
- [OK] `build_ai_context_envelope(user_id)` - Build the canonical structured context envelope for product AI.
- [OK] `included_sections(self)` - Return included section names in insertion order.
- [OK] `prompt_sections(self)` - Return compact prompt text for included sections.
- [OK] `require_user(self, user_id)` - Reject context reuse across users, including unattributed envelopes.
- [OK] `structured(self)` - Return structured data keyed by section name.
- [OK] `to_prompt_text(self)` - Join included prompt sections into a compact context block.
**Classes:**
- [OK] `AIContextEnvelope` - Structured product-AI context for a single user request.
  - [OK] `AIContextEnvelope.included_sections(self)` - Return included section names in insertion order.
  - [OK] `AIContextEnvelope.prompt_sections(self)` - Return compact prompt text for included sections.
  - [OK] `AIContextEnvelope.require_user(self, user_id)` - Reject context reuse across users, including unattributed envelopes.
  - [OK] `AIContextEnvelope.structured(self)` - Return structured data keyed by section name.
  - [OK] `AIContextEnvelope.to_prompt_text(self)` - Join included prompt sections into a compact context block.
- [OK] `AIContextSection` - One normalized context section and its AI-facing prompt text.

#### `ai/fallback/__init__.py`
**Functions:**
- [MISSING] `contextual(self, user_prompt, user_id)` - No description
- [OK] `get_fallback_responses()` - Return the shared fallback responses helper.
- [MISSING] `personalize_with_profile_name(self, fallback_response, context_summary, profile)` - No description
- [MISSING] `personalized(self, user_id)` - No description
**Classes:**
- [OK] `FallbackResponses` - Template and data-aware fallback text; does not call OpenAI.
  - [MISSING] `FallbackResponses.contextual(self, user_prompt, user_id)` - No description
  - [MISSING] `FallbackResponses.personalize_with_profile_name(self, fallback_response, context_summary, profile)` - No description
  - [MISSING] `FallbackResponses.personalized(self, user_id)` - No description

#### `ai/fallback/action_hints.py`
**Functions:**
- [MISSING] `_feature_disabled(feature, context)` - No description
- [MISSING] `_match_catalog_action(prompt_lower, actions)` - No description
- [OK] `try_action_unavailable_response(prompt_lower, context)` - Suggest command-style retries without claiming an action succeeded.

#### `ai/fallback/categories.py`
**Classes:**
- [OK] `FallbackCategory` - Explicit fallback kinds; avoids one undifferentiated keyword cascade.

#### `ai/fallback/checkin_summary.py`
**Functions:**
- [OK] `_health_guidance_fallback(name_prefix, health_guidance_summary)` - Return a wellness fallback from Google Health guidance text when available.
- [OK] `_partial_checkin_wellness_reply(name_prefix, analysis)` - Cite available check-in metrics when they are below strong-insight thresholds.
- [OK] `_prompt_mentions_breakfast(prompt_lower)` - Return True when the prompt asks about breakfast/eating, not substring noise.
- [OK] `try_checkin_summary_response(prompt_lower, analysis, name_prefix)` - Return a check-in summary fallback when prompt and data align.

``analysis`` must come from ``analyze_checkin_entries`` so metrics match conversational context.

Long prompts are context dumps, not the user's question. They must not pick
a check-in statistic just because the dump mentions breakfast or mood.
- [OK] `try_health_guidance_wellness_response(prompt_lower, name_prefix, health_guidance_summary)` - Return a wellness reply from recent Google Health guidance when check-ins are absent.

#### `ai/fallback/context.py`
**Functions:**
- [OK] `analyze_fallback_checkins(context)` - Return check-in analytics from envelope rows when available.
- [OK] `build_fallback_context(user_id, user_prompt)` - Build compact fallback context from the canonical AI context envelope.
- [OK] `recent_checkin_rows(self)` - Return recent check-in rows in the shape used by check-in analytics.
**Classes:**
- [OK] `FallbackContext` - Envelope-backed context for deterministic fallback routing.
  - [OK] `FallbackContext.recent_checkin_rows(self)` - Return recent check-in rows in the shape used by check-in analytics.

#### `ai/fallback/conversational.py`
**Functions:**
- [OK] `default_contextual_response(name_prefix, is_new_user)` - Last-resort supportive fallback when no keyword or check-in path matched.
- [OK] `is_simple_greeting(message)` - Return True when the whole message is only a hello, with no other request.
- [OK] `reply_cites_checkin_statistics(text)` - Return True when a reply quotes a habit rate or a check-in count.
- [OK] `simple_greeting_text(user_name)` - Return a greeting that does not bring up check-ins or habit statistics.
- [OK] `try_conversational_support(prompt_lower, name_prefix, user_name)` - Keyword-based general support (no check-in calculations).
- [MISSING] `try_new_user_no_context(prompt_lower, name_prefix, is_new_user)` - No description
- [MISSING] `try_technical_unavailable(prompt_lower, name_prefix)` - No description

#### `ai/fallback/coordinator.py`
**Functions:**
- [OK] `build_contextual_fallback(user_prompt, user_id)` - Provide contextually aware fallback responses based on envelope data and prompt analysis.
Check-in analytics and envelope summaries are handled before generic keyword support.

#### `ai/fallback/data_access.py`

#### `ai/fallback/envelope_summaries.py`
**Functions:**
- [MISSING] `_try_capability_summary(prompt_lower, context)` - No description
- [MISSING] `_try_messages_summary(prompt_lower, context)` - No description
- [MISSING] `_try_profile_summary(prompt_lower, context)` - No description
- [MISSING] `_try_schedule_summary(prompt_lower, context)` - No description
- [MISSING] `_try_task_summary(prompt_lower, context)` - No description
- [OK] `try_envelope_summary_response(prompt_lower, context)` - Return a data-backed fallback when envelope sections answer the prompt.

#### `ai/fallback/personalized.py`
**Functions:**
- [OK] `_profile_fallback(user_id, context, name_prefix)` - Choose across profile details and avoid recently delivered fallback wording.
- [OK] `build_personalized_message(user_id)` - Provide fallback personalized messages when AI model is not available.

#### `ai/fallback/profile_helpers.py`
**Functions:**
- [OK] `load_user_context(user_id)` - Return the user's context dict, or empty dict when unavailable.
- [OK] `name_prefix_from_context(user_context)` - Return a greeting prefix like ``'Alex, '`` when a preferred name exists.
- [OK] `personalize_with_profile_name(fallback_response, context_summary, profile)` - Inject preferred name into greeting-based fallback responses when available.
- [OK] `preferred_name_from_context(user_context)` - Return trimmed preferred name from a user context dict, or empty string.

#### `ai/prompts/__init__.py`

#### `ai/prompts/action_catalog.py`
**Functions:**
- [OK] `_feature_requirements_for_intent(intent, domain)` - Return feature gates for an action intent.
- [OK] `_fields_for_intent(intent)` - Return declared entity fields for an action intent.
- [OK] `_get_live_intents()` - Return initialized parser intent names through the AI command registry.
- [OK] `_handler_name_for_domain(domain)` - Return the default communication handler class name for a domain.
- [OK] `_handler_name_for_intent(intent, domain)` - Return the communication handler class name for an action intent.
- [OK] `_infer_domain(intent)` - Infer product domain from canonical parser intent name.
- [OK] `build_action_catalog()` - Build action metadata from live parser intents without importing handlers.
- [OK] `get(self, action_name)` - Return a catalog action by canonical action name.
- [OK] `get_action_catalog()` - Return a freshly built action catalog from live command infrastructure.
- [OK] `required_fields(self)` - Return entity field names required before this action can execute.
- [OK] `to_chat_prompt_summary(self, disabled_features)` - Return action names for chat, skipping features that are turned off.

Names only. Required fields stay on the planning path.
- [OK] `to_dict(self)` - Return a JSON-serializable representation for context envelopes.
- [OK] `to_dict(self)` - Return a JSON-serializable catalog representation.
- [OK] `to_planning_field_contract(self)` - Describe supported entities from the canonical catalog.
- [OK] `to_planning_prompt_summary(self)` - Return a short action-name list for local-model planning prompts.

Names only (comma-separated). Common task/check-in/profile actions are
listed first so small models are less biased by alphabetical order.
Required-field checks happen in the planner parser.
- [OK] `to_prompt_summary(self)` - Return compact action metadata for model prompts.
**Classes:**
- [OK] `AIActionCatalog` - Collection of product-AI actions indexed by canonical action name.
  - [OK] `AIActionCatalog.get(self, action_name)` - Return a catalog action by canonical action name.
  - [OK] `AIActionCatalog.to_chat_prompt_summary(self, disabled_features)` - Return action names for chat, skipping features that are turned off.

Names only. Required fields stay on the planning path.
  - [OK] `AIActionCatalog.to_dict(self)` - Return a JSON-serializable catalog representation.
  - [OK] `AIActionCatalog.to_planning_field_contract(self)` - Describe supported entities from the canonical catalog.
  - [OK] `AIActionCatalog.to_planning_prompt_summary(self)` - Return a short action-name list for local-model planning prompts.

Names only (comma-separated). Common task/check-in/profile actions are
listed first so small models are less biased by alphabetical order.
Required-field checks happen in the planner parser.
  - [OK] `AIActionCatalog.to_prompt_summary(self)` - Return compact action metadata for model prompts.
- [OK] `AIActionDefinition` - Catalog entry for one product action routed through existing command handlers.
  - [OK] `AIActionDefinition.required_fields(self)` - Return entity field names required before this action can execute.
  - [OK] `AIActionDefinition.to_dict(self)` - Return a JSON-serializable representation for context envelopes.
- [OK] `AIActionField` - One action entity field expected by an existing handler.
- [OK] `AIActionPlan` - Product-AI planning output before execution or conversational reply.
- [OK] `AIActionRequest` - Model-planned action request before communication-layer dispatch.

#### `ai/prompts/command_interpreter.py`
**Functions:**
- [OK] `_is_code_or_fence_line(line_stripped)` - True for import/def/class/comment/fence lines that should not become commands.
- [OK] `_is_nlp_boilerplate_line(line_stripped)` - True for interpreter-style boilerplate leftover in natural-language responses.
- [OK] `create_command_parsing_prompt(self, user_prompt)` - Create a prompt instructing the model to return structured command output.
- [OK] `detect_mode(self, user_prompt)` - Detect whether the prompt is a command or a chat query.
- [OK] `ensure_structured_command_response(self, response, user_prompt)` - Keep command-mode output machine-readable when the model answers in prose.
- [OK] `extract_command_from_response(self, response)` - Extract command structure from command mode responses.
Handles JSON, key-value pairs (ACTION: ...), or natural language.
- [OK] `get_command_interpreter()` - Return the shared command interpreter.
- [OK] `has_command_keyword(self, prompt_lower)` - Return True when prompt appears command-oriented.
- [OK] `is_natural_language_task_request(self, prompt_lower)` - Detect natural-language task intents that likely need clarification.
- [OK] `needs_command_clarification(self, prompt_lower, words, stripped_prompt)` - Determine whether a command-like prompt is too ambiguous.
**Classes:**
- [OK] `CommandInterpreter` - Detect command-oriented prompts and extract structured command candidates.
  - [OK] `CommandInterpreter.create_command_parsing_prompt(self, user_prompt)` - Create a prompt instructing the model to return structured command output.
  - [OK] `CommandInterpreter.detect_mode(self, user_prompt)` - Detect whether the prompt is a command or a chat query.
  - [OK] `CommandInterpreter.ensure_structured_command_response(self, response, user_prompt)` - Keep command-mode output machine-readable when the model answers in prose.
  - [OK] `CommandInterpreter.extract_command_from_response(self, response)` - Extract command structure from command mode responses.
Handles JSON, key-value pairs (ACTION: ...), or natural language.
  - [OK] `CommandInterpreter.has_command_keyword(self, prompt_lower)` - Return True when prompt appears command-oriented.
  - [OK] `CommandInterpreter.is_natural_language_task_request(self, prompt_lower)` - Detect natural-language task intents that likely need clarification.
  - [OK] `CommandInterpreter.needs_command_clarification(self, prompt_lower, words, stripped_prompt)` - Determine whether a command-like prompt is too ambiguous.

#### `ai/prompts/command_registry.py`
**Functions:**
- [OK] `canonicalize_intent_name(raw, known_intents)` - Normalize spaced or hyphenated ACTION names to live parser intent names.

AI modules must call this registry helper instead of importing
``communication.message_processing.intent_validation`` directly.
- [OK] `format_command_actions_for_prompt()` - Format intent names for inclusion in the command system prompt.
- [OK] `get_command_intent_names()` - Return sorted intent names from the rule-based command parser patterns.
- [OK] `get_initialized_command_intent_names()` - Return live parser intent names, initializing the parser registry if needed.
- [OK] `inject_command_actions_into_prompt(prompt_content)` - Replace the 'Available actions:' line with the live registry.

#### `ai/prompts/flows.py`
**Functions:**
- [OK] `get_product_ai_prompt_flow(name)` - Return the prompt-flow contract for a named product-AI flow.
**Classes:**
- [OK] `ProductAIPromptFlow` - Declarative prompt-flow contract for product AI.

#### `ai/prompts/manager.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the prompt manager
- [OK] `_action_summary_from_dict(catalog)` - Return compact action capability text from serialized catalog data.
- [OK] `_disabled_features_from_context(context_view)` - Return feature names the user context marks as off.
- [OK] `_extract_action_summary(context_view, action_catalog)` - Return generated action capability text from a catalog or context view.
- [OK] `_extract_context_prompt_text(context_view)` - Return prompt text from an AIContextEnvelope-like object or plain dict.
- [OK] `_load_assistant_system_prompt_text()` - Load optional custom override prompt or defer to product_ai/persona.txt.
- [OK] `_load_custom_prompt(self)` - Load the custom system prompt from file when AI_USE_CUSTOM_PROMPT is enabled.
- [OK] `_load_product_ai_category_text(category)` - Load one product-AI prompt category file.
- [OK] `_max_tokens_for_product_flow(flow_name)` - Return default max-token budget for a product-AI prompt flow.
- [OK] `_read_prompt_file(path)` - Read UTF-8 prompt text from a file path.
- [OK] `_temperature_for_product_flow(flow_name)` - Return default generation temperature for a product-AI prompt flow.
- [OK] `add_prompt_template(self, template)` - Add a custom prompt template

Args:
    template: PromptTemplate to add
- [OK] `compose_product_prompt(self, flow_name)` - Compose a product-AI prompt from flow categories and supplied data.
- [OK] `create_contextual_prompt(self, base_prompt, context, user_input)` - Create a contextual prompt by combining base prompt, context, and user input

Args:
    base_prompt: Base system prompt
    context: Contextual information
    user_input: User's input

Returns:
    Combined contextual prompt
- [OK] `custom_prompt_length(self)` - Get the length of the custom prompt.
- [OK] `fallback_prompt_keys(self)` - Get the keys of available fallback prompts.
- [OK] `get_available_prompts(self)` - Get all available prompt types and their descriptions

Returns:
    Dictionary mapping prompt types to descriptions
- [OK] `get_persona_prompt_text()` - Return canonical persona category text for simple (non-composed) prompts.
- [OK] `get_prompt(self, prompt_type)` - Return the command-parser prompt. Persona/chat prompts use other APIs.
- [OK] `get_prompt_manager()` - Get the global prompt manager instance
- [OK] `get_prompt_template(self, prompt_type)` - Get the full prompt template for the given type

Args:
    prompt_type: Type of prompt

Returns:
    PromptTemplate object or None if not found
- [OK] `has_custom_prompt(self)` - Check if a custom prompt is loaded.
- [OK] `reload_custom_prompt(self)` - Reload the custom prompt from file (useful for development)
- [OK] `remove_prompt_template(self, prompt_type)` - Remove a custom prompt template

Args:
    prompt_type: Name of the template to remove

Returns:
    True if template was removed, False if not found
**Classes:**
- [OK] `PromptManager` - Manages AI prompts and templates
  - [OK] `PromptManager.__init__(self)` - Initialize the prompt manager
  - [OK] `PromptManager._load_custom_prompt(self)` - Load the custom system prompt from file when AI_USE_CUSTOM_PROMPT is enabled.
  - [OK] `PromptManager.add_prompt_template(self, template)` - Add a custom prompt template

Args:
    template: PromptTemplate to add
  - [OK] `PromptManager.compose_product_prompt(self, flow_name)` - Compose a product-AI prompt from flow categories and supplied data.
  - [OK] `PromptManager.create_contextual_prompt(self, base_prompt, context, user_input)` - Create a contextual prompt by combining base prompt, context, and user input

Args:
    base_prompt: Base system prompt
    context: Contextual information
    user_input: User's input

Returns:
    Combined contextual prompt
  - [OK] `PromptManager.custom_prompt_length(self)` - Get the length of the custom prompt.
  - [OK] `PromptManager.fallback_prompt_keys(self)` - Get the keys of available fallback prompts.
  - [OK] `PromptManager.get_available_prompts(self)` - Get all available prompt types and their descriptions

Returns:
    Dictionary mapping prompt types to descriptions
  - [OK] `PromptManager.get_prompt(self, prompt_type)` - Return the command-parser prompt. Persona/chat prompts use other APIs.
  - [OK] `PromptManager.get_prompt_template(self, prompt_type)` - Get the full prompt template for the given type

Args:
    prompt_type: Type of prompt

Returns:
    PromptTemplate object or None if not found
  - [OK] `PromptManager.has_custom_prompt(self)` - Check if a custom prompt is loaded.
  - [OK] `PromptManager.reload_custom_prompt(self)` - Reload the custom prompt from file (useful for development)
  - [OK] `PromptManager.remove_prompt_template(self, prompt_type)` - Remove a custom prompt template

Args:
    prompt_type: Name of the template to remove

Returns:
    True if template was removed, False if not found
- [OK] `PromptTemplate` - Template for AI prompts

#### `ai/prompts/planning.py`
**Functions:**
- [OK] `build_planning_system_prompt()` - Build action instructions from the canonical catalog and caller contract.

#### `ai/usage_policy.py`
**Functions:**
- [OK] `_normalized_token(value)` - Return a configuration token in its canonical comparison form.
- [OK] `get_ai_usage_mode()` - Read the current shared mode; invalid or unreadable policy returns OFF.
- [OK] `get_ai_usage_policy_status()` - Return non-secret policy state for status and diagnostics.
- [OK] `get_disabled_ai_features()` - Read disabled feature names without mutating saved settings.

Errors return an empty set for diagnostics. This helper is not an execution
authorization check; callers must use is_ai_usage_allowed, which fails closed.
- [OK] `is_ai_usage_allowed(feature)` - Allow manual task breakdown only when its caller marks an explicit request.

Authorization belongs to this invocation, never to conversation text or saved
state. Global off and feature disables also apply to explicit requests.
- [OK] `usage_feature_for_response_mode(mode)` - Map chatbot response modes to cost-control feature names.
**Classes:**
- [OK] `AIUsageFeature` - Product features that may make a model request.
- [OK] `AIUsageMode` - Supported global AI execution modes.

### `checkins/` - Unknown Directory

#### `checkins/__init__.py`

#### `checkins/analysis.py`
**Functions:**
- [OK] `__post_init__(self)` - Special Python method
- [OK] `analysis_from_structured(structured)` - Return envelope analytics when present, otherwise analyze recent check-in rows.
- [OK] `analyze_checkin_entries(recent_checkins)` - Compute check-in metrics from raw recent-response rows.
- [OK] `calculate_habit_score(checkins)` - Return 0-100 habit completion among asked wellness habits, or None if none asked.
- [OK] `calculate_sleep_duration(sleep_time, wake_time)` - Calculate sleep duration in hours from HH:MM sleep and wake times.
- [OK] `calculate_sleep_score(checkins)` - Return 0-100 sleep score from hours plus quality, or None if incomplete.
- [OK] `calculate_wellness_score(mood_score, energy_score, habit_score, sleep_score)` - Weighted wellness score; missing components are omitted and weights renormalized.
- [OK] `coerce_numeric(value)` - Convert numeric-like values to float, skipping invalid or skipped entries.
- [OK] `coerce_sleep_hours(value)` - Convert sleep schedule values into hours.
- [OK] `coerce_yes_no(value)` - Convert yes/no-like values to bool.
- [OK] `collect_numeric_values(checkins, key)` - Collect asked-and-answered numeric values for one check-in field.
- [OK] `convert_score_100_to_5(score_100)` - Convert a score from 0-100 scale to 1-5 scale.
- [OK] `convert_score_5_to_100(score_5)` - Convert a score from 1-5 scale to 0-100 scale.
- [OK] `count_yes_answers(entries, question_key)` - Return (yes count, answered count) for a yes/no question that was asked.

Check-ins that never asked the question, or skipped it, are left out of both
numbers. A rate then means "of the times they answered", not "of every check-in".
- [OK] `determine_numeric_trend(values, recent_count)` - Return improving, declining, or stable from a numeric series.
- [OK] `format_wellness_score_report(analysis)` - Shape CheckinAnalysis into the UI/command wellness-score payload.
- [OK] `generate_insights(breakfast_rate, avg_mood, avg_energy, teeth_brushing_rate, mood_trend, energy_trend)` - Phrase compact check-in insights for prompts and fallback copy.
- [OK] `get_questions_asked(checkin)` - Return the list of questions asked for a check-in.
- [OK] `is_answered_value(value)` - Return True if the value counts as answered.
- [OK] `is_question_asked(checkin, question_key)` - Return True when a question was asked or is present on the row.
- [OK] `response_value(checkin, key)` - Read a check-in answer from nested responses or a flattened top-level key.
- [OK] `wellness_recommendations(mood_score, energy_score, habit_score, sleep_score)` - Generate wellness recommendations from present component scores.
- [OK] `wellness_score_level(score)` - Get wellness score level description.
**Classes:**
- [OK] `CheckinAnalysis` - Canonical check-in metrics from recent response rows.
  - [OK] `CheckinAnalysis.__post_init__(self)` - Special Python method

#### `checkins/checkin_analytics.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the CheckinAnalytics instance.

This class provides analytics and insights from check-in data.
- [OK] `_bucket_scale_value(value)` - Bucket a numeric value to the nearest 1-5 integer (half-up).
- [OK] `_calculate_overall_completion(self, habit_stats)` - Calculate overall habit completion rate
- [OK] `_calculate_sleep_consistency(self, hours)` - Calculate sleep consistency (lower variance = more consistent)
- [OK] `_calculate_sleep_duration(self, sleep_time, wake_time)` - Calculate sleep duration in hours from sleep_time and wake_time (HH:MM format).
- [OK] `_calculate_streak(self, checkins, habit_key)` - Calculate current and best streaks for a habit
- [OK] `_coerce_numeric(value)` - Convert numeric-like values to float, skipping invalid or skipped entries.
- [OK] `_coerce_sleep_hours(self, value)` - Convert sleep schedule values into hours.
- [OK] `_coerce_yes_no(self, value)` - Convert yes/no-like values to bool.
- [OK] `_get_energy_distribution(self, energies)` - Calculate distribution of energy scores (bucketed to 1-5).
- [OK] `_get_habit_status(self, completion_rate)` - Get status description for habit completion rate
- [OK] `_get_mood_distribution(self, moods)` - Calculate distribution of mood scores (bucketed to 1-5).
- [OK] `_get_questions_asked(self, checkin)` - Return the list of questions asked for a check-in.
- [OK] `_get_score_level(self, score)` - Get wellness score level description
- [OK] `_get_sleep_recommendations(self, avg_hours, avg_quality, poor_days)` - Generate sleep recommendations
- [OK] `_get_wellness_recommendations(self, mood_score, energy_score, habit_score, sleep_score)` - Generate wellness recommendations based on component scores
- [OK] `_is_answered_value(self, value)` - Return True if the value counts as answered.
- [OK] `_is_question_asked(self, checkin, question_key)` - Check if a question was asked for a check-in.
- [MISSING] `_response_value(self, checkin, key)` - No description
- [OK] `convert_score_100_to_5(score_100)` - Convert a score from 0-100 scale to 1-5 scale for display.
- [OK] `convert_score_5_to_100(score_5)` - Convert a score from 1-5 scale to 0-100 scale for calculations.
- [OK] `get_available_data_types(self, user_id, days)` - Detect what types of data are available for analytics
- [OK] `get_basic_analytics(self, user_id, days)` - Return basic per-question stats grouped by category.
- [OK] `get_checkin_history(self, user_id, days)` - Get check-in history with proper date formatting
- [OK] `get_completion_rate(self, user_id, days)` - Calculate overall completion rate for check-ins
- [OK] `get_energy_trends(self, user_id, days)` - Analyze energy trends over the specified period
- [OK] `get_habit_analysis(self, user_id, days)` - Analyze habit patterns from check-in data
- [OK] `get_mood_trends(self, user_id, days)` - Analyze mood trends over the specified period
- [OK] `get_quantitative_summaries(self, user_id, days, enabled_fields)` - Compute per-field averages and ranges for opted-in quantitative fields.

Parameters:
    user_id: target user
    days: number of recent check-ins to analyze
    enabled_fields: list of fields to include (e.g., ['mood','energy','stress','sleep_quality','anxiety'])

Returns mapping: { field: { 'average': float, 'min': float, 'max': float, 'count': int } }
Only includes fields that appear in the data and are in enabled_fields if provided.
- [OK] `get_sleep_analysis(self, user_id, days)` - Analyze sleep patterns from check-in data
- [OK] `get_task_weekly_stats(self, user_id, days)` - Calculate weekly statistics for tasks
- [OK] `get_wellness_score(self, user_id, days)` - Calculate overall wellness score from check-in data
**Classes:**
- [MISSING] `CheckinAnalytics` - No description
  - [OK] `CheckinAnalytics.__init__(self)` - Initialize the CheckinAnalytics instance.

This class provides analytics and insights from check-in data.
  - [OK] `CheckinAnalytics._bucket_scale_value(value)` - Bucket a numeric value to the nearest 1-5 integer (half-up).
  - [OK] `CheckinAnalytics._calculate_overall_completion(self, habit_stats)` - Calculate overall habit completion rate
  - [OK] `CheckinAnalytics._calculate_sleep_consistency(self, hours)` - Calculate sleep consistency (lower variance = more consistent)
  - [OK] `CheckinAnalytics._calculate_sleep_duration(self, sleep_time, wake_time)` - Calculate sleep duration in hours from sleep_time and wake_time (HH:MM format).
  - [OK] `CheckinAnalytics._calculate_streak(self, checkins, habit_key)` - Calculate current and best streaks for a habit
  - [OK] `CheckinAnalytics._coerce_numeric(value)` - Convert numeric-like values to float, skipping invalid or skipped entries.
  - [OK] `CheckinAnalytics._coerce_sleep_hours(self, value)` - Convert sleep schedule values into hours.
  - [OK] `CheckinAnalytics._coerce_yes_no(self, value)` - Convert yes/no-like values to bool.
  - [OK] `CheckinAnalytics._get_energy_distribution(self, energies)` - Calculate distribution of energy scores (bucketed to 1-5).
  - [OK] `CheckinAnalytics._get_habit_status(self, completion_rate)` - Get status description for habit completion rate
  - [OK] `CheckinAnalytics._get_mood_distribution(self, moods)` - Calculate distribution of mood scores (bucketed to 1-5).
  - [OK] `CheckinAnalytics._get_questions_asked(self, checkin)` - Return the list of questions asked for a check-in.
  - [OK] `CheckinAnalytics._get_score_level(self, score)` - Get wellness score level description
  - [OK] `CheckinAnalytics._get_sleep_recommendations(self, avg_hours, avg_quality, poor_days)` - Generate sleep recommendations
  - [OK] `CheckinAnalytics._get_wellness_recommendations(self, mood_score, energy_score, habit_score, sleep_score)` - Generate wellness recommendations based on component scores
  - [OK] `CheckinAnalytics._is_answered_value(self, value)` - Return True if the value counts as answered.
  - [OK] `CheckinAnalytics._is_question_asked(self, checkin, question_key)` - Check if a question was asked for a check-in.
  - [MISSING] `CheckinAnalytics._response_value(self, checkin, key)` - No description
  - [OK] `CheckinAnalytics.convert_score_100_to_5(score_100)` - Convert a score from 0-100 scale to 1-5 scale for display.
  - [OK] `CheckinAnalytics.convert_score_5_to_100(score_5)` - Convert a score from 1-5 scale to 0-100 scale for calculations.
  - [OK] `CheckinAnalytics.get_available_data_types(self, user_id, days)` - Detect what types of data are available for analytics
  - [OK] `CheckinAnalytics.get_basic_analytics(self, user_id, days)` - Return basic per-question stats grouped by category.
  - [OK] `CheckinAnalytics.get_checkin_history(self, user_id, days)` - Get check-in history with proper date formatting
  - [OK] `CheckinAnalytics.get_completion_rate(self, user_id, days)` - Calculate overall completion rate for check-ins
  - [OK] `CheckinAnalytics.get_energy_trends(self, user_id, days)` - Analyze energy trends over the specified period
  - [OK] `CheckinAnalytics.get_habit_analysis(self, user_id, days)` - Analyze habit patterns from check-in data
  - [OK] `CheckinAnalytics.get_mood_trends(self, user_id, days)` - Analyze mood trends over the specified period
  - [OK] `CheckinAnalytics.get_quantitative_summaries(self, user_id, days, enabled_fields)` - Compute per-field averages and ranges for opted-in quantitative fields.

Parameters:
    user_id: target user
    days: number of recent check-ins to analyze
    enabled_fields: list of fields to include (e.g., ['mood','energy','stress','sleep_quality','anxiety'])

Returns mapping: { field: { 'average': float, 'min': float, 'max': float, 'count': int } }
Only includes fields that appear in the data and are in enabled_fields if provided.
  - [OK] `CheckinAnalytics.get_sleep_analysis(self, user_id, days)` - Analyze sleep patterns from check-in data
  - [OK] `CheckinAnalytics.get_task_weekly_stats(self, user_id, days)` - Calculate weekly statistics for tasks
  - [OK] `CheckinAnalytics.get_wellness_score(self, user_id, days)` - Calculate overall wellness score from check-in data

#### `checkins/checkin_data_manager.py`
**Functions:**
- [OK] `_build_v2_checkin_from_response_payload(response_data)` - Build a canonical v2 check-in dict from a runtime payload.
- [OK] `_checkin_to_runtime_response(checkin)` - Return the flat response shape expected by existing analytics callers.
- [OK] `_coerce_v2_checkins_envelope_for_store(existing_data)` - Return a mutable v2 envelope for appending a new check-in.
- [MISSING] `_get_checkin_timestamp_for_sorting(item)` - No description
- [OK] `_save_text_answers_as_journal(user_id, response_data)` - Save text check-in answers as journal entries marked as check-in notes.
- [OK] `checkin_runtime_timestamp(checkin)` - Wall-clock timestamp string for a check-in row.
- [OK] `get_checkins_by_days(user_id, days)` - Get check-ins from the last N calendar days.
- [OK] `get_recent_checkins(user_id, limit)` - Get recent check-in responses for a user.
- [OK] `is_user_checkins_enabled(user_id)` - Check if check-ins are enabled for a user.
- [OK] `store_checkin_response(user_id, response_data)` - Return whether the primary check-in was saved; repeated explicit IDs are idempotent.

#### `checkins/checkin_dynamic_manager.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the dynamic check-in manager.
- [OK] `_calculate_sleep_chunk_hours(self, sleep_time, wake_time)` - Calculate duration for one sleep chunk in hours.
- [OK] `_clean_time_token(self, time_str)` - Remove connector words/punctuation around a time token.
- [OK] `_extract_time_tokens(self, text)` - Extract schedule-style time tokens from free text.
- [OK] `_get_numeric_response_fallback(self, question_responses, answer_value)` - Return response list for nearest integer key when float answers are provided.
- [OK] `_load_data(self)` - Load questions and responses data from JSON files.
- [OK] `_normalize_time(self, time_str)` - Normalize time string to HH:MM format (24-hour).

Supports formats like:
- "11:30 PM" -> "23:30"
- "7:00 AM" -> "07:00"
- "23:30" -> "23:30"
- "7:00" -> "07:00" (assumes 24-hour value)
- "9pm" -> "21:00"
- "930pm" -> "21:30"
- "9" -> "09:00"
- "noon" -> "12:00"
- "midnight" -> "00:00"
- [OK] `_parse_half_suffix(answer)` - Parse 'N and a half' / 'N and half' into N + 0.5.
- [OK] `_parse_numerical_response(self, answer)` - Parse numerical responses including written numbers, decimals, and mixed formats.
- [OK] `_parse_time_pair_response(self, answer)` - Parse sleep data from user response.

Supports either:
- Single window: "11:30 PM and 7:00 AM"
- Interrupted chunks (up to 3):
  "11:00 PM-1:00 AM, 2:00 AM-6:30 AM"
- [OK] `build_next_question_with_response(self, question_key, previous_question_key, previous_answer, user_id)` - Build the next question text with a response statement from the previous answer.
- [OK] `delete_custom_question(self, user_id, question_key)` - Delete a custom question from user preferences.
- [OK] `get_all_questions(self, user_id)` - Get all question definitions, merging predefined and custom questions.

Custom questions take precedence over predefined questions with the same key.
- [OK] `get_categories(self)` - Get all question categories.
- [OK] `get_custom_questions(self, user_id)` - Get custom questions for a specific user from preferences.
- [OK] `get_enabled_questions_for_ui(self, user_id)` - Get questions formatted for UI display with enabled_by_default status.

Includes both predefined and custom questions if user_id is provided.
- [OK] `get_question_definition(self, question_key, user_id)` - Get the definition for a specific question.

Checks custom questions first (if user_id provided), then predefined questions.
- [OK] `get_question_templates(self)` - Get available question templates for creating custom questions.
- [OK] `get_question_text(self, question_key, user_id)` - Get the question text for a specific question.
- [OK] `get_question_type(self, question_key)` - Get the type of a specific question.
- [OK] `get_question_validation(self, question_key)` - Get validation rules for a specific question.
- [OK] `get_response_statement(self, question_key, answer_value)` - Get a random response statement for a question answer.
- [OK] `get_transition_phrase(self)` - Get a random transition phrase.
- [OK] `save_custom_question(self, user_id, question_key, question_def)` - Save a custom question to user preferences.
- [OK] `validate_answer(self, question_key, answer, user_id)` - Validate an answer for a specific question.
**Classes:**
- [OK] `DynamicCheckinManager` - Manages dynamic check-in questions and responses loaded from JSON files.
  - [OK] `DynamicCheckinManager.__init__(self)` - Initialize the dynamic check-in manager.
  - [OK] `DynamicCheckinManager._calculate_sleep_chunk_hours(self, sleep_time, wake_time)` - Calculate duration for one sleep chunk in hours.
  - [OK] `DynamicCheckinManager._clean_time_token(self, time_str)` - Remove connector words/punctuation around a time token.
  - [OK] `DynamicCheckinManager._extract_time_tokens(self, text)` - Extract schedule-style time tokens from free text.
  - [OK] `DynamicCheckinManager._get_numeric_response_fallback(self, question_responses, answer_value)` - Return response list for nearest integer key when float answers are provided.
  - [OK] `DynamicCheckinManager._load_data(self)` - Load questions and responses data from JSON files.
  - [OK] `DynamicCheckinManager._normalize_time(self, time_str)` - Normalize time string to HH:MM format (24-hour).

Supports formats like:
- "11:30 PM" -> "23:30"
- "7:00 AM" -> "07:00"
- "23:30" -> "23:30"
- "7:00" -> "07:00" (assumes 24-hour value)
- "9pm" -> "21:00"
- "930pm" -> "21:30"
- "9" -> "09:00"
- "noon" -> "12:00"
- "midnight" -> "00:00"
  - [OK] `DynamicCheckinManager._parse_numerical_response(self, answer)` - Parse numerical responses including written numbers, decimals, and mixed formats.
  - [OK] `DynamicCheckinManager._parse_time_pair_response(self, answer)` - Parse sleep data from user response.

Supports either:
- Single window: "11:30 PM and 7:00 AM"
- Interrupted chunks (up to 3):
  "11:00 PM-1:00 AM, 2:00 AM-6:30 AM"
  - [OK] `DynamicCheckinManager.build_next_question_with_response(self, question_key, previous_question_key, previous_answer, user_id)` - Build the next question text with a response statement from the previous answer.
  - [OK] `DynamicCheckinManager.delete_custom_question(self, user_id, question_key)` - Delete a custom question from user preferences.
  - [OK] `DynamicCheckinManager.get_all_questions(self, user_id)` - Get all question definitions, merging predefined and custom questions.

Custom questions take precedence over predefined questions with the same key.
  - [OK] `DynamicCheckinManager.get_categories(self)` - Get all question categories.
  - [OK] `DynamicCheckinManager.get_custom_questions(self, user_id)` - Get custom questions for a specific user from preferences.
  - [OK] `DynamicCheckinManager.get_enabled_questions_for_ui(self, user_id)` - Get questions formatted for UI display with enabled_by_default status.

Includes both predefined and custom questions if user_id is provided.
  - [OK] `DynamicCheckinManager.get_question_definition(self, question_key, user_id)` - Get the definition for a specific question.

Checks custom questions first (if user_id provided), then predefined questions.
  - [OK] `DynamicCheckinManager.get_question_templates(self)` - Get available question templates for creating custom questions.
  - [OK] `DynamicCheckinManager.get_question_text(self, question_key, user_id)` - Get the question text for a specific question.
  - [OK] `DynamicCheckinManager.get_question_type(self, question_key)` - Get the type of a specific question.
  - [OK] `DynamicCheckinManager.get_question_validation(self, question_key)` - Get validation rules for a specific question.
  - [OK] `DynamicCheckinManager.get_response_statement(self, question_key, answer_value)` - Get a random response statement for a question answer.
  - [OK] `DynamicCheckinManager.get_transition_phrase(self)` - Get a random transition phrase.
  - [OK] `DynamicCheckinManager.save_custom_question(self, user_id, question_key, question_def)` - Save a custom question to user preferences.
  - [OK] `DynamicCheckinManager.validate_answer(self, question_key, answer, user_id)` - Validate an answer for a specific question.

#### `checkins/checkin_schemas.py`
**Functions:**
- [OK] `validate_checkins_v2_document(data)` - Validate a v2 check-in envelope.
- [MISSING] `validate_timestamp(cls, value)` - No description
**Classes:**
- [MISSING] `CheckinCollectionV2Model` - No description
- [MISSING] `CheckinV2Model` - No description
  - [MISSING] `CheckinV2Model.validate_timestamp(cls, value)` - No description

#### `checkins/checkin_service.py`
**Functions:**
- [OK] `checkin_display_date(checkin)` - Return a stable display date for a check-in.
- [OK] `get_checkin_start_status(user_id)` - Return whether a user can start a new check-in right now.
- [OK] `get_recent_checkin_summary(user_id)` - Return recent check-ins if check-ins are enabled for the user.
- [OK] `recent_low_energy_cooldown(user_id, threshold)` - Hold gentler support for 30 minutes after a low energy answer today.

Derive this from saved answers so restarts and separate consumers agree.
Future answers, previous days, and unanswered energy questions do not count.
- [OK] `today_checkin_energy(user_id)` - Return today's 1-5 energy score, or None when today has no energy answer.
**Classes:**
- [OK] `CheckinStartStatus` - Preflight status for starting a check-in.
- [OK] `RecentCheckinSummary` - Recent check-in data normalized for command display.

### `communication/` - Communication Channel Implementations

#### `communication/__init__.py`
**Functions:**
- [OK] `__getattr__(name)` - Lazy import handler for items with circular dependencies.

Note: This function intentionally does not use @handle_errors decorator
to avoid circular dependencies with error handling infrastructure.

#### `communication/command_handlers/__init__.py`

#### `communication/command_handlers/account_handler.py`
**Functions:**
- [OK] `_generate_confirmation_code()` - Generate a 6-digit confirmation code
- [OK] `_handle_check_account_status(self, user_id)` - Check if user has an account linked
- [OK] `_handle_create_account(self, user_id, entities)` - Handle account creation request.

Args:
    user_id: The user's internal ID (if they already have one) or channel identifier
    entities: Command entities containing a preferred name and account data

Returns:
    InteractionResponse with account creation result
- [OK] `_handle_link_account(self, user_id, entities)` - Handle account linking request.

Args:
    user_id: The channel identifier (Discord ID, email, etc.)
    entities: Command entities containing an account identifier and confirmation code

Returns:
    InteractionResponse with account linking result
- [OK] `_send_confirmation_code(user_id, confirmation_code, channel_type, channel_identifier)` - Send confirmation code via email (for account linking security).

When linking a Discord account to an existing MHM account, the confirmation code
is sent to the email address associated with the MHM account for security verification.

Args:
    user_id: Internal user ID of the existing MHM account
    confirmation_code: The 6-digit confirmation code
    channel_type: The channel being linked ('discord', 'email', etc.) - used for message context
    channel_identifier: Channel-specific identifier (Discord user ID, etc.) - used for message context only
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent
- [OK] `get_examples(self)` - Get example commands for account management.
- [OK] `get_help(self)` - Get help text for account management commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle account management interactions
**Classes:**
- [OK] `AccountManagementHandler` - Handler for account management interactions
  - [OK] `AccountManagementHandler._handle_check_account_status(self, user_id)` - Check if user has an account linked
  - [OK] `AccountManagementHandler._handle_create_account(self, user_id, entities)` - Handle account creation request.

Args:
    user_id: The user's internal ID (if they already have one) or channel identifier
    entities: Command entities containing a preferred name and account data

Returns:
    InteractionResponse with account creation result
  - [OK] `AccountManagementHandler._handle_link_account(self, user_id, entities)` - Handle account linking request.

Args:
    user_id: The channel identifier (Discord ID, email, etc.)
    entities: Command entities containing an account identifier and confirmation code

Returns:
    InteractionResponse with account linking result
  - [OK] `AccountManagementHandler.can_handle(self, intent)` - Check if this handler can handle the given intent
  - [OK] `AccountManagementHandler.get_examples(self)` - Get example commands for account management.
  - [OK] `AccountManagementHandler.get_help(self)` - Get help text for account management commands.
  - [OK] `AccountManagementHandler.handle(self, user_id, parsed_command)` - Handle account management interactions

#### `communication/command_handlers/analytics_formatting.py`
**Functions:**
- [OK] `_build_trend_graph(self, recent_data, value_key, label, max_points)` - Build a simple ASCII trend graph for recent check-in values.
- [OK] `_clean_checkin_label(self, label)` - Remove redundant suffixes from check-in labels.
- [OK] `_extract_checkin_responses(self, checkin, question_keys)` - Extract responses from current check-in records.
- [OK] `_format_basic_analytics_line(self, question)` - Format a single basic analytics line.
- [OK] `_format_checkin_response_value(self, key, value, question_defs)` - Format a check-in response value for display.
- [OK] `_format_numeric_value(self, value)` - Format numeric values with minimal trailing decimals.
- [OK] `_get_checkin_label(self, key, question_defs)` - Get a readable label for a check-in response key.
- [OK] `_get_field_scale(self, field)` - Determine the scale for a field.
- [OK] `_get_ordered_checkin_keys(self, checkin, responses)` - Preserve original check-in order when available.
- [OK] `_get_question_scale(self, key, question_defs)` - Return scale max for a question when available.
- [OK] `_truncate_response(self, response, max_length)` - Truncate response to fit Discord message limits.
**Classes:**
- [OK] `AnalyticsFormattingMixin` - Formatting helpers shared by analytics command handlers.
  - [OK] `AnalyticsFormattingMixin._build_trend_graph(self, recent_data, value_key, label, max_points)` - Build a simple ASCII trend graph for recent check-in values.
  - [OK] `AnalyticsFormattingMixin._clean_checkin_label(self, label)` - Remove redundant suffixes from check-in labels.
  - [OK] `AnalyticsFormattingMixin._extract_checkin_responses(self, checkin, question_keys)` - Extract responses from current check-in records.
  - [OK] `AnalyticsFormattingMixin._format_basic_analytics_line(self, question)` - Format a single basic analytics line.
  - [OK] `AnalyticsFormattingMixin._format_checkin_response_value(self, key, value, question_defs)` - Format a check-in response value for display.
  - [OK] `AnalyticsFormattingMixin._format_numeric_value(self, value)` - Format numeric values with minimal trailing decimals.
  - [OK] `AnalyticsFormattingMixin._get_checkin_label(self, key, question_defs)` - Get a readable label for a check-in response key.
  - [OK] `AnalyticsFormattingMixin._get_field_scale(self, field)` - Determine the scale for a field.
  - [OK] `AnalyticsFormattingMixin._get_ordered_checkin_keys(self, checkin, responses)` - Preserve original check-in order when available.
  - [OK] `AnalyticsFormattingMixin._get_question_scale(self, key, question_defs)` - Return scale max for a question when available.
  - [OK] `AnalyticsFormattingMixin._truncate_response(self, response, max_length)` - Truncate response to fit Discord message limits.

#### `communication/command_handlers/analytics_handler.py`
**Functions:**
- [OK] `__init__(self)` - Initialize domain-specific analytics sub-handlers.
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for analytics.
- [OK] `get_help(self)` - Get help text for analytics commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle analytics and insights interactions.
- [OK] `handle_show_analytics(self, user_id, entities)` - Public entry point for /analytics and similar.
- [OK] `handle_show_status(self, user_id, entities)` - Public entry point for /status.
**Classes:**
- [OK] `AnalyticsHandler` - Route analytics intents to smaller domain-specific handlers.
  - [OK] `AnalyticsHandler.__init__(self)` - Initialize domain-specific analytics sub-handlers.
  - [OK] `AnalyticsHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `AnalyticsHandler.get_examples(self)` - Get example commands for analytics.
  - [OK] `AnalyticsHandler.get_help(self)` - Get help text for analytics commands.
  - [OK] `AnalyticsHandler.handle(self, user_id, parsed_command)` - Handle analytics and insights interactions.
  - [OK] `AnalyticsHandler.handle_show_analytics(self, user_id, entities)` - Public entry point for /analytics and similar.
  - [OK] `AnalyticsHandler.handle_show_status(self, user_id, entities)` - Public entry point for /status.

#### `communication/command_handlers/base_handler.py`
**Functions:**
- [OK] `_create_error_response(self, error_message, user_id)` - Create a standardized error response with validation.

Args:
    error_message: The error message to include
    user_id: Optional user ID for logging

Returns:
    InteractionResponse: Error response, or None if inputs are invalid
- [OK] `_validate_parsed_command(self, parsed_command)` - Validate that parsed command is properly formatted with enhanced validation.

Returns:
    bool: True if valid, False otherwise
- [OK] `_validate_user_id(self, user_id)` - Validate user ID using the same rules as core data paths (`is_valid_user_id`).
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.

Args:
    intent: The intent string to check (e.g., 'create_task', 'show_profile')

Returns:
    bool: True if can handle, False otherwise
- [OK] `get_examples(self)` - Get example commands for this handler with validation.

Returns:
    List[str]: Example commands, empty list if failed
- [OK] `get_help(self)` - Get help text for this handler with validation.

Returns:
    str: Help text, default if failed
- [OK] `handle(self, user_id, parsed_command)` - Handle the interaction and return a response with validation.

Returns:
    InteractionResponse: Response to the interaction
**Classes:**
- [OK] `InteractionHandler` - Abstract base class for interaction handlers
  - [OK] `InteractionHandler._create_error_response(self, error_message, user_id)` - Create a standardized error response with validation.

Args:
    error_message: The error message to include
    user_id: Optional user ID for logging

Returns:
    InteractionResponse: Error response, or None if inputs are invalid
  - [OK] `InteractionHandler._validate_parsed_command(self, parsed_command)` - Validate that parsed command is properly formatted with enhanced validation.

Returns:
    bool: True if valid, False otherwise
  - [OK] `InteractionHandler._validate_user_id(self, user_id)` - Validate user ID using the same rules as core data paths (`is_valid_user_id`).
  - [OK] `InteractionHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.

Args:
    intent: The intent string to check (e.g., 'create_task', 'show_profile')

Returns:
    bool: True if can handle, False otherwise
  - [OK] `InteractionHandler.get_examples(self)` - Get example commands for this handler with validation.

Returns:
    List[str]: Example commands, empty list if failed
  - [OK] `InteractionHandler.get_help(self)` - Get help text for this handler with validation.

Returns:
    str: Help text, default if failed
  - [OK] `InteractionHandler.handle(self, user_id, parsed_command)` - Handle the interaction and return a response with validation.

Returns:
    InteractionResponse: Response to the interaction

#### `communication/command_handlers/checkin_analytics_handler.py`
**Functions:**
- [OK] `_get_enabled_quantitative_fields(self, user_id)` - Return enabled quantitative check-in fields for a user.
- [OK] `handle_checkin_analysis(self, user_id, entities)` - Show comprehensive check-in response analysis.
- [OK] `handle_checkin_history(self, user_id, entities)` - Show check-in history.
- [OK] `handle_completion_rate(self, user_id, entities)` - Show completion rate.
- [OK] `handle_habit_analysis(self, user_id, entities)` - Show habit analysis.
- [OK] `handle_quant_summary(self, user_id, entities)` - Show per-field quantitative summaries for opted-in fields.
- [OK] `handle_show_analytics(self, user_id, entities)` - Show comprehensive analytics overview.
- [OK] `handle_sleep_analysis(self, user_id, entities)` - Show sleep analysis.
- [OK] `handle_wellness_score(self, user_id, entities)` - Show wellness score replacement text plus analytics overview.
**Classes:**
- [OK] `CheckinAnalyticsHandler` - Handle check-in analytics, history, summaries, and completion rates.
  - [OK] `CheckinAnalyticsHandler._get_enabled_quantitative_fields(self, user_id)` - Return enabled quantitative check-in fields for a user.
  - [OK] `CheckinAnalyticsHandler.handle_checkin_analysis(self, user_id, entities)` - Show comprehensive check-in response analysis.
  - [OK] `CheckinAnalyticsHandler.handle_checkin_history(self, user_id, entities)` - Show check-in history.
  - [OK] `CheckinAnalyticsHandler.handle_completion_rate(self, user_id, entities)` - Show completion rate.
  - [OK] `CheckinAnalyticsHandler.handle_habit_analysis(self, user_id, entities)` - Show habit analysis.
  - [OK] `CheckinAnalyticsHandler.handle_quant_summary(self, user_id, entities)` - Show per-field quantitative summaries for opted-in fields.
  - [OK] `CheckinAnalyticsHandler.handle_show_analytics(self, user_id, entities)` - Show comprehensive analytics overview.
  - [OK] `CheckinAnalyticsHandler.handle_sleep_analysis(self, user_id, entities)` - Show sleep analysis.
  - [OK] `CheckinAnalyticsHandler.handle_wellness_score(self, user_id, entities)` - Show wellness score replacement text plus analytics overview.

#### `communication/command_handlers/checkin_handler.py`
**Functions:**
- [OK] `_handle_checkin_status(self, user_id)` - Handle check-in status request
- [OK] `_handle_continue_checkin(self, user_id, entities)` - Handle continuing a check-in
- [OK] `_handle_start_checkin(self, user_id)` - Handle starting a check-in by delegating to conversation manager
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for check-ins.
- [OK] `get_help(self)` - Get help text for check-in commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle check-in interactions.
**Classes:**
- [OK] `CheckinHandler` - Handler for check-in interactions
  - [OK] `CheckinHandler._handle_checkin_status(self, user_id)` - Handle check-in status request
  - [OK] `CheckinHandler._handle_continue_checkin(self, user_id, entities)` - Handle continuing a check-in
  - [OK] `CheckinHandler._handle_start_checkin(self, user_id)` - Handle starting a check-in by delegating to conversation manager
  - [OK] `CheckinHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `CheckinHandler.get_examples(self)` - Get example commands for check-ins.
  - [OK] `CheckinHandler.get_help(self)` - Get help text for check-in commands.
  - [OK] `CheckinHandler.handle(self, user_id, parsed_command)` - Handle check-in interactions.

#### `communication/command_handlers/create_menu_handler.py`
**Functions:**
- [MISSING] `can_handle(self, intent)` - No description
- [MISSING] `get_examples(self)` - No description
- [MISSING] `get_help(self)` - No description
- [MISSING] `handle(self, user_id, parsed_command)` - No description
**Classes:**
- [OK] `CreateMenuHandler` - Show the Discord create hub (template and note buttons).
  - [MISSING] `CreateMenuHandler.can_handle(self, intent)` - No description
  - [MISSING] `CreateMenuHandler.get_examples(self)` - No description
  - [MISSING] `CreateMenuHandler.get_help(self)` - No description
  - [MISSING] `CreateMenuHandler.handle(self, user_id, parsed_command)` - No description

#### `communication/command_handlers/handler_registry.py`
**Functions:**
- [MISSING] `_import_handler_class(spec)` - No description
- [MISSING] `_load_handler(registry_key, handlers)` - No description
- [OK] `ensure_handlers_loaded(handlers)` - Load handler modules once.
- [OK] `get_handler_for_intent(handlers, intent)` - Return the first registered handler that accepts the intent.
- [OK] `get_loaded_handlers(handlers)` - Return all non-None handler instances, loading any that are still unset.
**Classes:**
- [MISSING] `_HandlerSpec` - No description

#### `communication/command_handlers/health_handler.py`
**Functions:**
- [MISSING] `_handle_connect(self, user_id)` - No description
- [MISSING] `_handle_delete(self, user_id)` - No description
- [MISSING] `_handle_enable(self, user_id)` - No description
- [MISSING] `_handle_pause(self, user_id)` - No description
- [MISSING] `_handle_status(self, user_id)` - No description
- [MISSING] `_handle_sync(self, user_id)` - No description
- [MISSING] `can_handle(self, intent)` - No description
- [OK] `get_examples(self)` - Return example phrases for Google Health commands.
- [OK] `get_help(self)` - Return short help text for Google Health commands.
- [OK] `get_help_text(self)` - Return formatted help for Google Health integration commands.
- [MISSING] `handle(self, user_id, parsed_command)` - No description
**Classes:**
- [OK] `HealthHandler` - Handler for Google Health connect, status, pause, delete, and debug sync.
  - [MISSING] `HealthHandler._handle_connect(self, user_id)` - No description
  - [MISSING] `HealthHandler._handle_delete(self, user_id)` - No description
  - [MISSING] `HealthHandler._handle_enable(self, user_id)` - No description
  - [MISSING] `HealthHandler._handle_pause(self, user_id)` - No description
  - [MISSING] `HealthHandler._handle_status(self, user_id)` - No description
  - [MISSING] `HealthHandler._handle_sync(self, user_id)` - No description
  - [MISSING] `HealthHandler.can_handle(self, intent)` - No description
  - [OK] `HealthHandler.get_examples(self)` - Return example phrases for Google Health commands.
  - [OK] `HealthHandler.get_help(self)` - Return short help text for Google Health commands.
  - [OK] `HealthHandler.get_help_text(self)` - Return formatted help for Google Health integration commands.
  - [MISSING] `HealthHandler.handle(self, user_id, parsed_command)` - No description

#### `communication/command_handlers/interaction_handlers.py`
**Functions:**
- [OK] `_handle_commands_list(self, user_id)` - Handle commands list request
- [OK] `_handle_examples(self, user_id, entities)` - Handle examples request
- [OK] `_handle_general_help(self, user_id, entities)` - Handle general help request
- [OK] `_handle_messages(self, user_id)` - Handle messages request with message history and settings
- [OK] `_handle_status(self, user_id)` - Handle status request with detailed system information
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_all_handlers()` - Get all registered handlers
- [OK] `get_examples(self)` - Get example commands for help.
- [OK] `get_help(self)` - Get help text for help commands.
- [OK] `get_interaction_handler(intent)` - Get the appropriate handler for an intent
- [OK] `handle(self, user_id, parsed_command)` - Handle help and command information interactions.
**Classes:**
- [OK] `HelpHandler` - Handler for help and command information
  - [OK] `HelpHandler._handle_commands_list(self, user_id)` - Handle commands list request
  - [OK] `HelpHandler._handle_examples(self, user_id, entities)` - Handle examples request
  - [OK] `HelpHandler._handle_general_help(self, user_id, entities)` - Handle general help request
  - [OK] `HelpHandler._handle_messages(self, user_id)` - Handle messages request with message history and settings
  - [OK] `HelpHandler._handle_status(self, user_id)` - Handle status request with detailed system information
  - [OK] `HelpHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `HelpHandler.get_examples(self)` - Get example commands for help.
  - [OK] `HelpHandler.get_help(self)` - Get help text for help commands.
  - [OK] `HelpHandler.handle(self, user_id, parsed_command)` - Handle help and command information interactions.

#### `communication/command_handlers/natural_language_handler.py`
**Functions:**
- [MISSING] `_handle_show(self, user_id)` - No description
- [MISSING] `_handle_update(self, user_id, entities)` - No description
- [MISSING] `can_handle(self, intent)` - No description
- [MISSING] `get_examples(self)` - No description
- [MISSING] `get_help(self)` - No description
- [MISSING] `handle(self, user_id, parsed_command)` - No description
**Classes:**
- [OK] `NaturalLanguageHandler` - Handler for natural-language phrase preference commands.
  - [MISSING] `NaturalLanguageHandler._handle_show(self, user_id)` - No description
  - [MISSING] `NaturalLanguageHandler._handle_update(self, user_id, entities)` - No description
  - [MISSING] `NaturalLanguageHandler.can_handle(self, intent)` - No description
  - [MISSING] `NaturalLanguageHandler.get_examples(self)` - No description
  - [MISSING] `NaturalLanguageHandler.get_help(self)` - No description
  - [MISSING] `NaturalLanguageHandler.handle(self, user_id, parsed_command)` - No description

#### `communication/command_handlers/notebook_handler.py`
**Functions:**
- [OK] `_apply_entry_ref_mutation(self, user_id, entities, flag)` - Pin/unpin or archive/unarchive by entry_ref; shared helper for pin/archive handlers.
- [OK] `_build_paginated_list_response(self, entries, header, offset, limit)` - Build a paginated list response for tag-style list handlers.
- [OK] `_entry_failure_response(result, fallback)` - Preserve known reference errors and log unconfirmed mutation outcomes.
- [OK] `_format_entry_id(self, entry)` - Format entry ID as short ID (e.g., n3f2a9c - no dash for easier mobile typing).
- [OK] `_format_entry_list_line(self, entry)` - Format one notebook entry for list/search/inbox output.
- [OK] `_format_entry_response(self, entry)` - Formats a single entry for display.
- [OK] `_format_journal_submitted_date_label(submitted_at)` - Format journal submitted_at for display (month/day, with year when not current).
- [OK] `_format_no_search_hits_message(query)` - Build the Discord/user message when search has no matches.

Explains substring search, archived exclusion, and next-step commands.
- [OK] `_format_no_tag_hits_message(tag)` - Build the user message when listing by tag returns no entries.
- [OK] `_handle_add_list_item(self, user_id, entities)` - Handle adding item to list.
- [OK] `_handle_add_tags(self, user_id, entities)` - Handle adding tags to entry.
- [OK] `_handle_append_to_entry(self, user_id, entities)` - Handle appending to entry body.
- [OK] `_handle_archive_entry(self, user_id, entities, archived)` - Handle archiving/unarchiving entry.
- [OK] `_handle_create_journal(self, user_id, entities)` - Handle journal entry creation.
- [OK] `_handle_create_list(self, user_id, entities)` - Handle list creation.
- [OK] `_handle_create_note(self, user_id, entities)` - Handle note creation.
- [OK] `_handle_create_quick_note(self, user_id, entities)` - Handle quick note creation. No body text is required.
- [OK] `_handle_edit_entry(self, user_id, entities)` - Start a replace or append session for the next free-text message.
- [OK] `_handle_list_archived(self, user_id, entities)` - Handle listing archived entries.
- [OK] `_handle_list_by_tag(self, user_id, entities)` - Handle listing entries by tag.
- [OK] `_handle_list_inbox(self, user_id, entities)` - Handle listing inbox entries.
- [OK] `_handle_list_pinned(self, user_id, entities)` - Handle listing pinned entries.
- [OK] `_handle_list_recent(self, user_id, entities, notes_only)` - Handle listing recent entries.
- [OK] `_handle_pin_entry(self, user_id, entities, pinned)` - Handle pinning/unpinning entry.
- [OK] `_handle_remove_list_item(self, user_id, entities)` - Handle removing item from list.
- [OK] `_handle_remove_tags(self, user_id, entities)` - Handle removing tags from entry.
- [OK] `_handle_search_entries(self, user_id, entities)` - Handle searching entries.
- [OK] `_handle_set_entry_body(self, user_id, entities)` - Handle setting entry body.
- [OK] `_handle_show_entry(self, user_id, entities)` - Handle showing an entry.
- [OK] `_handle_toggle_list_item_done(self, user_id, entities, done)` - Handle toggling list item done status.
- [OK] `_page_request(entities)` - Build a notebook page request from command entities.
- [OK] `_pagination_action_rich_data(action, params, page)` - Return channel-neutral metadata for rendering a next-page action.
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for notebook.
- [OK] `get_help(self)` - Get help text for notebook commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle notebook interactions.
**Classes:**
- [OK] `NotebookHandler` - Handler for notebook management interactions.
  - [OK] `NotebookHandler._apply_entry_ref_mutation(self, user_id, entities, flag)` - Pin/unpin or archive/unarchive by entry_ref; shared helper for pin/archive handlers.
  - [OK] `NotebookHandler._build_paginated_list_response(self, entries, header, offset, limit)` - Build a paginated list response for tag-style list handlers.
  - [OK] `NotebookHandler._format_entry_id(self, entry)` - Format entry ID as short ID (e.g., n3f2a9c - no dash for easier mobile typing).
  - [OK] `NotebookHandler._format_entry_list_line(self, entry)` - Format one notebook entry for list/search/inbox output.
  - [OK] `NotebookHandler._format_entry_response(self, entry)` - Formats a single entry for display.
  - [OK] `NotebookHandler._handle_add_list_item(self, user_id, entities)` - Handle adding item to list.
  - [OK] `NotebookHandler._handle_add_tags(self, user_id, entities)` - Handle adding tags to entry.
  - [OK] `NotebookHandler._handle_append_to_entry(self, user_id, entities)` - Handle appending to entry body.
  - [OK] `NotebookHandler._handle_archive_entry(self, user_id, entities, archived)` - Handle archiving/unarchiving entry.
  - [OK] `NotebookHandler._handle_create_journal(self, user_id, entities)` - Handle journal entry creation.
  - [OK] `NotebookHandler._handle_create_list(self, user_id, entities)` - Handle list creation.
  - [OK] `NotebookHandler._handle_create_note(self, user_id, entities)` - Handle note creation.
  - [OK] `NotebookHandler._handle_create_quick_note(self, user_id, entities)` - Handle quick note creation. No body text is required.
  - [OK] `NotebookHandler._handle_edit_entry(self, user_id, entities)` - Start a replace or append session for the next free-text message.
  - [OK] `NotebookHandler._handle_list_archived(self, user_id, entities)` - Handle listing archived entries.
  - [OK] `NotebookHandler._handle_list_by_tag(self, user_id, entities)` - Handle listing entries by tag.
  - [OK] `NotebookHandler._handle_list_inbox(self, user_id, entities)` - Handle listing inbox entries.
  - [OK] `NotebookHandler._handle_list_pinned(self, user_id, entities)` - Handle listing pinned entries.
  - [OK] `NotebookHandler._handle_list_recent(self, user_id, entities, notes_only)` - Handle listing recent entries.
  - [OK] `NotebookHandler._handle_pin_entry(self, user_id, entities, pinned)` - Handle pinning/unpinning entry.
  - [OK] `NotebookHandler._handle_remove_list_item(self, user_id, entities)` - Handle removing item from list.
  - [OK] `NotebookHandler._handle_remove_tags(self, user_id, entities)` - Handle removing tags from entry.
  - [OK] `NotebookHandler._handle_search_entries(self, user_id, entities)` - Handle searching entries.
  - [OK] `NotebookHandler._handle_set_entry_body(self, user_id, entities)` - Handle setting entry body.
  - [OK] `NotebookHandler._handle_show_entry(self, user_id, entities)` - Handle showing an entry.
  - [OK] `NotebookHandler._handle_toggle_list_item_done(self, user_id, entities, done)` - Handle toggling list item done status.
  - [OK] `NotebookHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `NotebookHandler.get_examples(self)` - Get example commands for notebook.
  - [OK] `NotebookHandler.get_help(self)` - Get help text for notebook commands.
  - [OK] `NotebookHandler.handle(self, user_id, parsed_command)` - Handle notebook interactions.

#### `communication/command_handlers/profile_handler.py`
**Functions:**
- [OK] `_format_account_features_section(self, account_data)` - Format the account features block, using Unknown when features cannot be read.
- [OK] `_format_gender_identity(self, gender_identity)` - Format gender identity from a list or string.
- [OK] `_format_notes_for_ai_line(self, context_data)` - Format the first notes-for-AI value, truncated for channel display.
- [OK] `_format_profile_health_lines(self, context_data)` - Format health-related custom fields, skipping the section on error.
- [OK] `_format_profile_list_section(self, context_data, key, label, warning_noun)` - Format a simple list field from context, skipping the line on error.
- [OK] `_format_profile_text(self, account_data, context_data, preferences_data)` - Create a clean, readable profile string for channels like Discord.
- [OK] `_format_support_network_section(self, context_data)` - Format the first few loved-ones entries for the profile display.
- [MISSING] `_get_tasks()` - No description
- [OK] `_handle_profile_stats(self, user_id)` - Handle profile statistics
- [OK] `_handle_show_profile(self, user_id)` - Handle showing user profile with comprehensive personalization data
- [OK] `_handle_update_profile(self, user_id, entities)` - Handle comprehensive profile updates
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for profile management.
- [OK] `get_help(self)` - Get help text for profile management commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle profile management interactions.
- [OK] `handle_show_profile(self, user_id, entities)` - Public entry point for /profile.
**Classes:**
- [OK] `ProfileHandler` - Handler for profile management interactions
  - [OK] `ProfileHandler._format_account_features_section(self, account_data)` - Format the account features block, using Unknown when features cannot be read.
  - [OK] `ProfileHandler._format_gender_identity(self, gender_identity)` - Format gender identity from a list or string.
  - [OK] `ProfileHandler._format_notes_for_ai_line(self, context_data)` - Format the first notes-for-AI value, truncated for channel display.
  - [OK] `ProfileHandler._format_profile_health_lines(self, context_data)` - Format health-related custom fields, skipping the section on error.
  - [OK] `ProfileHandler._format_profile_list_section(self, context_data, key, label, warning_noun)` - Format a simple list field from context, skipping the line on error.
  - [OK] `ProfileHandler._format_profile_text(self, account_data, context_data, preferences_data)` - Create a clean, readable profile string for channels like Discord.
  - [OK] `ProfileHandler._format_support_network_section(self, context_data)` - Format the first few loved-ones entries for the profile display.
  - [OK] `ProfileHandler._handle_profile_stats(self, user_id)` - Handle profile statistics
  - [OK] `ProfileHandler._handle_show_profile(self, user_id)` - Handle showing user profile with comprehensive personalization data
  - [OK] `ProfileHandler._handle_update_profile(self, user_id, entities)` - Handle comprehensive profile updates
  - [OK] `ProfileHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `ProfileHandler.get_examples(self)` - Get example commands for profile management.
  - [OK] `ProfileHandler.get_help(self)` - Get help text for profile management commands.
  - [OK] `ProfileHandler.handle(self, user_id, parsed_command)` - Handle profile management interactions.
  - [OK] `ProfileHandler.handle_show_profile(self, user_id, entities)` - Public entry point for /profile.

#### `communication/command_handlers/schedule_handler.py`
**Functions:**
- [OK] `_handle_add_schedule_period(self, user_id, entities)` - Add a new schedule period with enhanced options
- [OK] `_handle_edit_schedule_period(self, user_id, entities)` - Edit an existing schedule period with enhanced options
- [OK] `_handle_schedule_status(self, user_id, entities)` - Show status of schedules
- [OK] `_handle_show_schedule(self, user_id, entities)` - Show schedule for a specific category or all categories
- [OK] `_handle_update_schedule(self, user_id, entities)` - Update schedule settings
- [OK] `_normalize_schedule_time(self, time_str)` - Convert a whole clock expression to the scheduler's HH:MM format.
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for schedule management.
- [OK] `get_help(self)` - Get help text for schedule management commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle schedule management interactions.
- [OK] `handle_show_schedule(self, user_id, entities)` - Public entry point for /schedule.
**Classes:**
- [OK] `ScheduleManagementHandler` - Handler for schedule management interactions
  - [OK] `ScheduleManagementHandler._handle_add_schedule_period(self, user_id, entities)` - Add a new schedule period with enhanced options
  - [OK] `ScheduleManagementHandler._handle_edit_schedule_period(self, user_id, entities)` - Edit an existing schedule period with enhanced options
  - [OK] `ScheduleManagementHandler._handle_schedule_status(self, user_id, entities)` - Show status of schedules
  - [OK] `ScheduleManagementHandler._handle_show_schedule(self, user_id, entities)` - Show schedule for a specific category or all categories
  - [OK] `ScheduleManagementHandler._handle_update_schedule(self, user_id, entities)` - Update schedule settings
  - [OK] `ScheduleManagementHandler._normalize_schedule_time(self, time_str)` - Convert a whole clock expression to the scheduler's HH:MM format.
  - [OK] `ScheduleManagementHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `ScheduleManagementHandler.get_examples(self)` - Get example commands for schedule management.
  - [OK] `ScheduleManagementHandler.get_help(self)` - Get help text for schedule management commands.
  - [OK] `ScheduleManagementHandler.handle(self, user_id, parsed_command)` - Handle schedule management interactions.
  - [OK] `ScheduleManagementHandler.handle_show_schedule(self, user_id, entities)` - Public entry point for /schedule.

#### `communication/command_handlers/shared_types.py`
**Classes:**
- [OK] `InteractionResponse` - Response from an interaction handler
- [OK] `PaginationAction` - Channel-neutral metadata for requesting the next page of results.
- [OK] `ParsedCommand` - Parsed command with intent and entities

#### `communication/command_handlers/task_analytics_handler.py`
**Functions:**
- [OK] `handle_task_analytics(self, user_id, entities)` - Show comprehensive task analytics and insights.
- [OK] `handle_task_stats(self, user_id, entities)` - Show detailed task statistics.
**Classes:**
- [OK] `TaskAnalyticsHandler` - Handle task analytics and task statistics commands.
  - [OK] `TaskAnalyticsHandler.handle_task_analytics(self, user_id, entities)` - Show comprehensive task analytics and insights.
  - [OK] `TaskAnalyticsHandler.handle_task_stats(self, user_id, entities)` - Show detailed task statistics.

#### `communication/command_handlers/task_handler.py`
**Functions:**
- [OK] `_add_one_calendar_month(dt)` - Advance *dt* by one calendar month, clamping the day to the target month's last day.
- [OK] `_ask_which_task(user_id, intent, entities)` - Remember the pending action and ask which task it should apply to.
- [OK] `_default_due_date_for_recurring_time(self, due_time)` - Return today for future recurring times, otherwise tomorrow.
- [OK] `_find_task_by_identifier(self, tasks, identifier)` - Find a task by number, name, canonical id, or short_id.

Shared method to eliminate code duplication. Used by complete, delete, and update handlers.

Args:
    tasks: List of task dictionaries to search
    identifier: Task identifier (number, name, id, or short_id)

Returns:
    Task dictionary if found, None otherwise
- [OK] `_get_task_candidates(self, tasks, identifier)` - Return candidate tasks matching identifier by id, number, or name.
- [OK] `_handle_add_link_to_task(self, user_id, entities)` - Save a web link on an existing task.
- [OK] `_handle_append_note_to_task(self, user_id, entities)` - Append text to a task description without replacing existing notes.
- [OK] `_handle_complete_task(self, user_id, entities)` - Handle task completion
- [OK] `_handle_complete_task__find_most_urgent_task(self, tasks)` - Find the most urgent task based on priority and due date
- [OK] `_handle_create_task(self, user_id, entities)` - Handle task creation
- [OK] `_handle_create_task__parse_relative_date(self, date_str)` - Convert relative date strings to proper dates
- [OK] `_handle_create_task_from_template(self, user_id, entities)` - Create a task using a built-in or user-defined template.
- [OK] `_handle_delete_task(self, user_id, entities)` - Handle task deletion
- [OK] `_handle_list_task_templates(self, user_id, entities)` - List built-in and user-defined task templates.
- [OK] `_handle_list_tasks(self, user_id, entities)` - Handle task listing with enhanced filtering and details
- [OK] `_handle_list_tasks__apply_filters(self, user_id, tasks, filter_type, priority_filter, tag_filter)` - Apply filters to tasks and return filtered list.
- [OK] `_handle_list_tasks__build_filter_info(self, filter_type, priority_filter, tag_filter)` - Build filter information list.
- [OK] `_handle_list_tasks__build_list_rich_data(self, user_id, page, page_tasks)` - Pagination metadata and Discord task-list picker payload.
- [OK] `_handle_list_tasks__build_pagination_rich_data(self, page)` - Return channel-neutral Show More metadata when more tasks exist.
- [OK] `_handle_list_tasks__build_response(self, task_list, filter_info, page, all_tasks)` - Build the main task list response.
- [OK] `_handle_list_tasks__format_due_date(self, due_date, due_time)` - Format due date with urgency indicator and optional time.
- [OK] `_handle_list_tasks__format_list(self, tasks, start_index)` - Format task list with enhanced details.
- [OK] `_handle_list_tasks__generate_suggestions(self, tasks, filter_info)` - Task list uses Show More pagination only; no filter shortcut buttons.
- [OK] `_handle_list_tasks__no_tasks_response(self, filter_type, priority_filter, tag_filter)` - Get appropriate response when no tasks match filters.
- [OK] `_handle_list_tasks__sort_tasks(self, tasks)` - Sort tasks by priority and due date.
- [OK] `_handle_remove_link_from_task(self, user_id, entities)` - Remove a saved web link from an existing task.
- [OK] `_handle_simplify_task(self, user_id, entities)` - Suggest smaller steps, or save one typed step under the original task.
- [OK] `_handle_skip_task_occurrence(self, user_id, entities)` - Skip this occurrence without marking the work done.
- [OK] `_handle_snooze_task_reminder(self, user_id, entities)` - Snooze a task reminder without changing the due date.
- [OK] `_handle_snooze_task_reminder__ask_when(self, user_id, task, tonight_label)` - Ask when to ping again and attach Discord snooze choices.
- [OK] `_handle_snooze_task_reminder__resolve_task(self, user_id, task_identifier)` - Find the task to snooze, or return a follow-up question.
- [OK] `_handle_uncomplete_task(self, user_id, entities)` - Handle uncomplete/restore: move a completed task back to active.
- [OK] `_handle_update_task(self, user_id, entities)` - Handle task updates
- [OK] `_matches_task_offer_reply(text, pattern)` - Return True when *text* matches a pending create-offer yes/no pattern.
- [OK] `_parse_time_string(self, time_str)` - Parse time string to HH:MM format
- [OK] `_resolve_active_task_for_command(self, user_id, task_identifier)` - Find the active task for snooze, skip, or simplify, or ask a follow-up.
- [OK] `_resolve_pronoun_task_identifier(user_id, task_identifier)` - Replace a follow-up pronoun with a real task id, or ask which task.
- [OK] `_sorted_active_tasks(user_id)` - Return active tasks in the same order as `show my task list`.
- [OK] `_task_identifier(task)` - Return canonical task identifier for command routing.
- [OK] `_task_service()` - Return the cached ``tasks.task_service`` module (lazy import for circular-import safety).
- [OK] `_task_short_identifier(task)` - Return canonical short_id for task matching/display.
- [OK] `_valid_pending_restore(user_id)` - Return a non-expired pending restore choice, or None.
- [OK] `_valid_pending_simplify(user_id)` - Return a non-expired pending simplify prompt, or None.
- [OK] `_valid_pending_task_action(user_id)` - Return a non-expired pending update/complete/note action, or None.
- [OK] `_valid_pending_task_offer(user_id)` - Return a non-expired pending create offer, or None.
- [OK] `can_handle(self, intent)` - Check if this handler can handle the given intent.
- [OK] `get_examples(self)` - Get example commands for task management.
- [OK] `get_help(self)` - Get help text for task management commands.
- [OK] `handle(self, user_id, parsed_command)` - Handle task management interactions.
- [OK] `handle_list_tasks(self, user_id, entities)` - Public entry point for /tasks (list tasks).
- [OK] `handle_pending_restore(user_id, message)` - Restore the last task with its steps, or the task alone.
- [OK] `handle_pending_simplify(user_id, message)` - Add suggested steps, or one typed step, under the task from the last prompt.
- [OK] `handle_pending_task_action(user_id, message)` - Apply a remembered task action when the user answers with a number or name.
- [OK] `handle_pending_task_offer(user_id, message)` - Create or decline a pending offered task when the user answers yes/no.
**Classes:**
- [OK] `TaskManagementHandler` - Handler for task management interactions
  - [OK] `TaskManagementHandler._default_due_date_for_recurring_time(self, due_time)` - Return today for future recurring times, otherwise tomorrow.
  - [OK] `TaskManagementHandler._find_task_by_identifier(self, tasks, identifier)` - Find a task by number, name, canonical id, or short_id.

Shared method to eliminate code duplication. Used by complete, delete, and update handlers.

Args:
    tasks: List of task dictionaries to search
    identifier: Task identifier (number, name, id, or short_id)

Returns:
    Task dictionary if found, None otherwise
  - [OK] `TaskManagementHandler._get_task_candidates(self, tasks, identifier)` - Return candidate tasks matching identifier by id, number, or name.
  - [OK] `TaskManagementHandler._handle_add_link_to_task(self, user_id, entities)` - Save a web link on an existing task.
  - [OK] `TaskManagementHandler._handle_append_note_to_task(self, user_id, entities)` - Append text to a task description without replacing existing notes.
  - [OK] `TaskManagementHandler._handle_complete_task(self, user_id, entities)` - Handle task completion
  - [OK] `TaskManagementHandler._handle_complete_task__find_most_urgent_task(self, tasks)` - Find the most urgent task based on priority and due date
  - [OK] `TaskManagementHandler._handle_create_task(self, user_id, entities)` - Handle task creation
  - [OK] `TaskManagementHandler._handle_create_task__parse_relative_date(self, date_str)` - Convert relative date strings to proper dates
  - [OK] `TaskManagementHandler._handle_create_task_from_template(self, user_id, entities)` - Create a task using a built-in or user-defined template.
  - [OK] `TaskManagementHandler._handle_delete_task(self, user_id, entities)` - Handle task deletion
  - [OK] `TaskManagementHandler._handle_list_task_templates(self, user_id, entities)` - List built-in and user-defined task templates.
  - [OK] `TaskManagementHandler._handle_list_tasks(self, user_id, entities)` - Handle task listing with enhanced filtering and details
  - [OK] `TaskManagementHandler._handle_list_tasks__apply_filters(self, user_id, tasks, filter_type, priority_filter, tag_filter)` - Apply filters to tasks and return filtered list.
  - [OK] `TaskManagementHandler._handle_list_tasks__build_filter_info(self, filter_type, priority_filter, tag_filter)` - Build filter information list.
  - [OK] `TaskManagementHandler._handle_list_tasks__build_list_rich_data(self, user_id, page, page_tasks)` - Pagination metadata and Discord task-list picker payload.
  - [OK] `TaskManagementHandler._handle_list_tasks__build_pagination_rich_data(self, page)` - Return channel-neutral Show More metadata when more tasks exist.
  - [OK] `TaskManagementHandler._handle_list_tasks__build_response(self, task_list, filter_info, page, all_tasks)` - Build the main task list response.
  - [OK] `TaskManagementHandler._handle_list_tasks__format_due_date(self, due_date, due_time)` - Format due date with urgency indicator and optional time.
  - [OK] `TaskManagementHandler._handle_list_tasks__format_list(self, tasks, start_index)` - Format task list with enhanced details.
  - [OK] `TaskManagementHandler._handle_list_tasks__generate_suggestions(self, tasks, filter_info)` - Task list uses Show More pagination only; no filter shortcut buttons.
  - [OK] `TaskManagementHandler._handle_list_tasks__no_tasks_response(self, filter_type, priority_filter, tag_filter)` - Get appropriate response when no tasks match filters.
  - [OK] `TaskManagementHandler._handle_list_tasks__sort_tasks(self, tasks)` - Sort tasks by priority and due date.
  - [OK] `TaskManagementHandler._handle_remove_link_from_task(self, user_id, entities)` - Remove a saved web link from an existing task.
  - [OK] `TaskManagementHandler._handle_simplify_task(self, user_id, entities)` - Suggest smaller steps, or save one typed step under the original task.
  - [OK] `TaskManagementHandler._handle_skip_task_occurrence(self, user_id, entities)` - Skip this occurrence without marking the work done.
  - [OK] `TaskManagementHandler._handle_snooze_task_reminder(self, user_id, entities)` - Snooze a task reminder without changing the due date.
  - [OK] `TaskManagementHandler._handle_snooze_task_reminder__ask_when(self, user_id, task, tonight_label)` - Ask when to ping again and attach Discord snooze choices.
  - [OK] `TaskManagementHandler._handle_snooze_task_reminder__resolve_task(self, user_id, task_identifier)` - Find the task to snooze, or return a follow-up question.
  - [OK] `TaskManagementHandler._handle_uncomplete_task(self, user_id, entities)` - Handle uncomplete/restore: move a completed task back to active.
  - [OK] `TaskManagementHandler._handle_update_task(self, user_id, entities)` - Handle task updates
  - [OK] `TaskManagementHandler._parse_time_string(self, time_str)` - Parse time string to HH:MM format
  - [OK] `TaskManagementHandler._resolve_active_task_for_command(self, user_id, task_identifier)` - Find the active task for snooze, skip, or simplify, or ask a follow-up.
  - [OK] `TaskManagementHandler.can_handle(self, intent)` - Check if this handler can handle the given intent.
  - [OK] `TaskManagementHandler.get_examples(self)` - Get example commands for task management.
  - [OK] `TaskManagementHandler.get_help(self)` - Get help text for task management commands.
  - [OK] `TaskManagementHandler.handle(self, user_id, parsed_command)` - Handle task management interactions.
  - [OK] `TaskManagementHandler.handle_list_tasks(self, user_id, entities)` - Public entry point for /tasks (list tasks).

#### `communication/command_handlers/trend_analytics_handler.py`
**Functions:**
- [OK] `handle_energy_trends(self, user_id, entities)` - Show energy trends analysis.
- [OK] `handle_mood_trends(self, user_id, entities)` - Show mood trends analysis.
**Classes:**
- [OK] `TrendAnalyticsHandler` - Handle mood and energy trend analytics.
  - [OK] `TrendAnalyticsHandler.handle_energy_trends(self, user_id, entities)` - Show energy trends analysis.
  - [OK] `TrendAnalyticsHandler.handle_mood_trends(self, user_id, entities)` - Show mood trends analysis.

#### `communication/communication_channels/__init__.py`

#### `communication/communication_channels/base/base_channel.py`
**Functions:**
- [OK] `__init__(self, config)` - Initialize the object.
- [OK] `__post_init__(self)` - Post-initialization setup.
- [OK] `_set_status(self, status, error_message)` - Internal method to update status
- [OK] `channel_type(self)` - Return whether this channel is sync or async
- [OK] `get_error(self)` - Get last error message
- [OK] `get_status(self)` - Get current channel status
- [OK] `health_check(self)` - Perform a health check. Returns True if healthy.
- [OK] `initialize(self)` - Initialize the channel. Returns True if successful.
- [OK] `is_ready(self)` - Check if channel is ready to send/receive messages
- [OK] `receive_messages(self)` - Receive messages. Returns list of message dictionaries.
- [OK] `send_message(self, recipient, message)` - Send a message. Returns True if successful.

Email may return "unconfirmed" when the body was sent and the
acceptance reply was lost. Callers must not send another copy.
- [OK] `shutdown(self)` - Shutdown the channel. Returns True if successful.
**Classes:**
- [OK] `BaseChannel` - Abstract base class for all communication channels
  - [OK] `BaseChannel.__init__(self, config)` - Initialize the object.
  - [OK] `BaseChannel._set_status(self, status, error_message)` - Internal method to update status
  - [OK] `BaseChannel.channel_type(self)` - Return whether this channel is sync or async
  - [OK] `BaseChannel.get_error(self)` - Get last error message
  - [OK] `BaseChannel.get_status(self)` - Get current channel status
  - [OK] `BaseChannel.health_check(self)` - Perform a health check. Returns True if healthy.
  - [OK] `BaseChannel.initialize(self)` - Initialize the channel. Returns True if successful.
  - [OK] `BaseChannel.is_ready(self)` - Check if channel is ready to send/receive messages
  - [OK] `BaseChannel.receive_messages(self)` - Receive messages. Returns list of message dictionaries.
  - [OK] `BaseChannel.send_message(self, recipient, message)` - Send a message. Returns True if successful.

Email may return "unconfirmed" when the body was sent and the
acceptance reply was lost. Callers must not send another copy.
  - [OK] `BaseChannel.shutdown(self)` - Shutdown the channel. Returns True if successful.
- [OK] `ChannelConfig` - Configuration for communication channels
  - [OK] `ChannelConfig.__post_init__(self)` - Post-initialization setup.
- [MISSING] `ChannelStatus` - No description
- [MISSING] `ChannelType` - No description

#### `communication/communication_channels/base/command_registry.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the command registry
- [OK] `__init__(self, bot)` - Initialize Discord command registry
- [OK] `__post_init__(self)` - Post-initialization setup
- [MISSING] `discord_command_callback(interaction)` - No description
- [OK] `get_all_commands(self)` - Get all registered commands
- [OK] `get_command(self, command_name)` - Get a command by name or alias
- [OK] `get_command_registry(channel_type, platform_instance)` - Get the appropriate command registry for a channel type
- [OK] `get_enabled_commands(self)` - Get all enabled commands
- [OK] `is_command_registered(self, command_name)` - Check if a command is registered
- [OK] `register_command(self, command_def)` - Register a command definition
- [OK] `register_with_platform(self, command_def)` - Register command with the specific platform (Discord, etc.)
- [OK] `register_with_platform(self, command_def)` - Register command with Discord
- [OK] `register_with_platform(self, command_def)` - Register command with email system
- [OK] `unregister_command(self, command_name)` - Unregister a command
- [OK] `unregister_from_platform(self, command_name)` - Unregister command from the specific platform
- [OK] `unregister_from_platform(self, command_name)` - Unregister command from Discord
- [OK] `unregister_from_platform(self, command_name)` - Unregister command from email system
**Classes:**
- [OK] `CommandDefinition` - Definition of a command that can be registered
  - [OK] `CommandDefinition.__post_init__(self)` - Post-initialization setup
- [OK] `CommandRegistry` - Abstract base class for command registration utilities
  - [OK] `CommandRegistry.__init__(self)` - Initialize the command registry
  - [OK] `CommandRegistry.get_all_commands(self)` - Get all registered commands
  - [OK] `CommandRegistry.get_command(self, command_name)` - Get a command by name or alias
  - [OK] `CommandRegistry.get_enabled_commands(self)` - Get all enabled commands
  - [OK] `CommandRegistry.is_command_registered(self, command_name)` - Check if a command is registered
  - [OK] `CommandRegistry.register_command(self, command_def)` - Register a command definition
  - [OK] `CommandRegistry.register_with_platform(self, command_def)` - Register command with the specific platform (Discord, etc.)
  - [OK] `CommandRegistry.unregister_command(self, command_name)` - Unregister a command
  - [OK] `CommandRegistry.unregister_from_platform(self, command_name)` - Unregister command from the specific platform
- [OK] `DiscordCommandRegistry` - Discord-specific command registry
  - [OK] `DiscordCommandRegistry.__init__(self, bot)` - Initialize Discord command registry
  - [OK] `DiscordCommandRegistry.register_with_platform(self, command_def)` - Register command with Discord
  - [OK] `DiscordCommandRegistry.unregister_from_platform(self, command_name)` - Unregister command from Discord
- [OK] `EmailCommandRegistry` - Email-specific command registry
  - [OK] `EmailCommandRegistry.register_with_platform(self, command_def)` - Register command with email system
  - [OK] `EmailCommandRegistry.unregister_from_platform(self, command_name)` - Unregister command from email system

#### `communication/communication_channels/base/message_formatter.py`
**Functions:**
- [OK] `create_interactive_elements(self, suggestions)` - Create interactive elements (buttons, menus, etc.) from suggestions
- [OK] `create_interactive_elements(self, suggestions)` - Create text-based interactive elements
- [OK] `create_interactive_elements(self, suggestions)` - Create email-friendly interactive elements
- [OK] `create_rich_content(self, message, rich_data)` - Create rich content (embed, card, etc.) from rich data
- [OK] `create_rich_content(self, message, rich_data)` - Create rich text content
- [OK] `create_rich_content(self, message, rich_data)` - Create rich email content
- [OK] `format_message(self, message, rich_data)` - Format a message with optional rich data
- [OK] `format_message(self, message, rich_data)` - Format a message as plain text
- [OK] `format_message(self, message, rich_data)` - Format a message for email
- [OK] `get_message_formatter(channel_type)` - Get the appropriate message formatter for a channel type
**Classes:**
- [OK] `EmailMessageFormatter` - Email-specific message formatter
  - [OK] `EmailMessageFormatter.create_interactive_elements(self, suggestions)` - Create email-friendly interactive elements
  - [OK] `EmailMessageFormatter.create_rich_content(self, message, rich_data)` - Create rich email content
  - [OK] `EmailMessageFormatter.format_message(self, message, rich_data)` - Format a message for email
- [OK] `MessageFormatter` - Abstract base class for message formatting utilities
  - [OK] `MessageFormatter.create_interactive_elements(self, suggestions)` - Create interactive elements (buttons, menus, etc.) from suggestions
  - [OK] `MessageFormatter.create_rich_content(self, message, rich_data)` - Create rich content (embed, card, etc.) from rich data
  - [OK] `MessageFormatter.format_message(self, message, rich_data)` - Format a message with optional rich data
- [OK] `TextMessageFormatter` - Simple text-based message formatter for plain text channels
  - [OK] `TextMessageFormatter.create_interactive_elements(self, suggestions)` - Create text-based interactive elements
  - [OK] `TextMessageFormatter.create_rich_content(self, message, rich_data)` - Create rich text content
  - [OK] `TextMessageFormatter.format_message(self, message, rich_data)` - Format a message as plain text

#### `communication/communication_channels/base/rich_formatter.py`
**Functions:**
- [OK] `__init__(self)` - Initialize Discord formatter
- [OK] `create_embed(self, message, rich_data)` - Create a rich embed/card from rich data
- [OK] `create_embed(self, message, rich_data)` - Create a Discord embed from rich data
- [OK] `create_embed(self, message, rich_data)` - Create rich HTML content for email
- [OK] `create_interactive_view(self, suggestions)` - Create interactive view with buttons/menus from suggestions
- [OK] `create_interactive_view(self, suggestions)` - Create a Discord view with buttons from suggestions
- [OK] `create_interactive_view(self, suggestions)` - Create HTML buttons for email
- [OK] `get_color_for_type(self, content_type)` - Get appropriate color for content type
- [OK] `get_color_for_type(self, content_type)` - Get Discord color for content type
- [OK] `get_color_for_type(self, content_type)` - Get HTML color for content type
- [OK] `get_rich_formatter(channel_type)` - Get the appropriate rich formatter for a channel type
**Classes:**
- [OK] `DiscordRichFormatter` - Discord-specific rich formatting utilities
  - [OK] `DiscordRichFormatter.__init__(self)` - Initialize Discord formatter
  - [OK] `DiscordRichFormatter.create_embed(self, message, rich_data)` - Create a Discord embed from rich data
  - [OK] `DiscordRichFormatter.create_interactive_view(self, suggestions)` - Create a Discord view with buttons from suggestions
  - [OK] `DiscordRichFormatter.get_color_for_type(self, content_type)` - Get Discord color for content type
- [OK] `EmailRichFormatter` - Email-specific rich formatting utilities
  - [OK] `EmailRichFormatter.create_embed(self, message, rich_data)` - Create rich HTML content for email
  - [OK] `EmailRichFormatter.create_interactive_view(self, suggestions)` - Create HTML buttons for email
  - [OK] `EmailRichFormatter.get_color_for_type(self, content_type)` - Get HTML color for content type
- [OK] `RichFormatter` - Abstract base class for rich formatting utilities
  - [OK] `RichFormatter.create_embed(self, message, rich_data)` - Create a rich embed/card from rich data
  - [OK] `RichFormatter.create_interactive_view(self, suggestions)` - Create interactive view with buttons/menus from suggestions
  - [OK] `RichFormatter.get_color_for_type(self, content_type)` - Get appropriate color for content type

#### `communication/communication_channels/discord/api_client.py`
**Functions:**
- [OK] `__init__(self, bot)` - Initialize the Discord API client
- [OK] `_get_channel_or_user(self, recipient)` - Get a Discord channel or user by ID
- [OK] `_rate_limit_check(self)` - Check and enforce rate limits
- [OK] `check_permissions(self, channel_id, permissions)` - Check bot permissions in a channel
- [OK] `get_channels(self, guild_id)` - Get text channels from a guild or all guilds
- [OK] `get_connection_latency(self)` - Get the bot's connection latency
- [OK] `get_discord_api_client(bot)` - Get a Discord API client instance
- [OK] `get_guilds(self)` - Get all guilds the bot is in
- [OK] `get_users(self, guild_id)` - Get users from a guild or all guilds
- [OK] `is_connected(self)` - Check if the bot is connected to Discord
- [OK] `send_dm(self, user_id, message, options)` - Send a direct message to a Discord user

Args:
    user_id: Discord user ID
    message: Message content
    options: Additional send options

Returns:
    True if DM was sent successfully
- [OK] `send_message(self, recipient, message, options)` - Send a message to a Discord channel or user

Args:
    recipient: Channel ID or user ID
    message: Message content
    options: Additional send options

Returns:
    True if message was sent successfully
**Classes:**
- [OK] `DiscordAPIClient` - Discord API client for handling Discord-specific operations
  - [OK] `DiscordAPIClient.__init__(self, bot)` - Initialize the Discord API client
  - [OK] `DiscordAPIClient._get_channel_or_user(self, recipient)` - Get a Discord channel or user by ID
  - [OK] `DiscordAPIClient._rate_limit_check(self)` - Check and enforce rate limits
  - [OK] `DiscordAPIClient.check_permissions(self, channel_id, permissions)` - Check bot permissions in a channel
  - [OK] `DiscordAPIClient.get_channels(self, guild_id)` - Get text channels from a guild or all guilds
  - [OK] `DiscordAPIClient.get_connection_latency(self)` - Get the bot's connection latency
  - [OK] `DiscordAPIClient.get_guilds(self)` - Get all guilds the bot is in
  - [OK] `DiscordAPIClient.get_users(self, guild_id)` - Get users from a guild or all guilds
  - [OK] `DiscordAPIClient.is_connected(self)` - Check if the bot is connected to Discord
  - [OK] `DiscordAPIClient.send_dm(self, user_id, message, options)` - Send a direct message to a Discord user

Args:
    user_id: Discord user ID
    message: Message content
    options: Additional send options

Returns:
    True if DM was sent successfully
  - [OK] `DiscordAPIClient.send_message(self, recipient, message, options)` - Send a message to a Discord channel or user

Args:
    recipient: Channel ID or user ID
    message: Message content
    options: Additional send options

Returns:
    True if message was sent successfully
- [OK] `MessageData` - Data structure for Discord messages
- [OK] `SendMessageOptions` - Options for sending messages

#### `communication/communication_channels/discord/bot.py`
**Functions:**
- [OK] `__init__(self, config)` - Special Python method
- [MISSING] `_check_new_authorized_users()` - No description
- [MISSING] `_cleanup_aiohttp_sessions(self)` - No description
- [MISSING] `_cleanup_event_loop_safely(self, loop)` - No description
- [MISSING] `_cleanup_session_with_timeout(self, session)` - No description
- [MISSING] `_on_ready_handler()` - No description
- [MISSING] `_schedule_ready_tasks(self, bot)` - No description
- [MISSING] `_sync_app_cmds()` - No description
- [MISSING] `channel_type(self)` - No description
- [MISSING] `initialize(self)` - No description
- [MISSING] `initialize__bot_main_loop(self)` - No description
- [MISSING] `initialize__process_command_queue(self)` - No description
- [MISSING] `initialize__register_commands(self)` - No description
- [MISSING] `initialize__register_events(self)` - No description
- [MISSING] `initialize__run_bot_in_thread(self)` - No description
- [MISSING] `on_disconnect()` - No description
- [MISSING] `on_error(event)` - No description
- [MISSING] `on_guild_join(guild)` - No description
- [MISSING] `on_interaction(interaction)` - No description
- [MISSING] `on_message(message)` - No description
- [MISSING] `on_raw_reaction_add(payload)` - No description
- [MISSING] `on_ready()` - No description
- [MISSING] `receive_messages(self)` - No description
- [MISSING] `send_dm(self, user_id, message)` - No description
- [MISSING] `send_message(self, recipient, message)` - No description
- [MISSING] `shutdown(self)` - No description
- [MISSING] `shutdown__session_cleanup_context(self)` - No description
**Classes:**
- [OK] `DiscordBot` - Discord channel host; feature behavior lives in focused submodules.
  - [OK] `DiscordBot.__init__(self, config)` - Special Python method
  - [MISSING] `DiscordBot._cleanup_aiohttp_sessions(self)` - No description
  - [MISSING] `DiscordBot._cleanup_event_loop_safely(self, loop)` - No description
  - [MISSING] `DiscordBot._cleanup_session_with_timeout(self, session)` - No description
  - [MISSING] `DiscordBot._schedule_ready_tasks(self, bot)` - No description
  - [MISSING] `DiscordBot.channel_type(self)` - No description
  - [MISSING] `DiscordBot.initialize(self)` - No description
  - [MISSING] `DiscordBot.initialize__bot_main_loop(self)` - No description
  - [MISSING] `DiscordBot.initialize__process_command_queue(self)` - No description
  - [MISSING] `DiscordBot.initialize__register_commands(self)` - No description
  - [MISSING] `DiscordBot.initialize__register_events(self)` - No description
  - [MISSING] `DiscordBot.initialize__run_bot_in_thread(self)` - No description
  - [MISSING] `DiscordBot.receive_messages(self)` - No description
  - [MISSING] `DiscordBot.send_dm(self, user_id, message)` - No description
  - [MISSING] `DiscordBot.send_message(self, recipient, message)` - No description
  - [MISSING] `DiscordBot.shutdown(self)` - No description
  - [MISSING] `DiscordBot.shutdown__session_cleanup_context(self)` - No description

#### `communication/communication_channels/discord/events/__init__.py`

#### `communication/communication_channels/discord/events/command_registration.py`
**Functions:**
- [MISSING] `_app_cb(interaction, _mapped, _name)` - No description
- [MISSING] `_dynamic(ctx, _mapped, _name)` - No description
- [OK] `register_discord_commands(host)` - Register dynamic slash and prefix commands on the host's Discord client.

#### `communication/communication_channels/discord/events/connection_health.py`
**Functions:**
- [MISSING] `_check_dns_resolution(self, hostname)` - No description
- [MISSING] `_check_network_connectivity(self, hostname, port)` - No description
- [MISSING] `_check_network_health(self)` - No description
- [MISSING] `_get_detailed_connection_status(self)` - No description
- [MISSING] `_shared__update_connection_status(self, status, error_info)` - No description
- [MISSING] `_should_attempt_reconnection(self)` - No description
- [MISSING] `_wait_for_network_recovery(self, max_wait)` - No description
- [MISSING] `can_send_messages(self)` - No description
- [MISSING] `get_connection_status_summary(self)` - No description
- [MISSING] `get_health_status(self)` - No description
- [MISSING] `health_check(self)` - No description
- [MISSING] `is_actually_connected(self)` - No description
- [MISSING] `manual_reconnect(self)` - No description
**Classes:**
- [OK] `DiscordConnectionHealthMixin` - Connection-health surface for the Discord bot host.
  - [MISSING] `DiscordConnectionHealthMixin._check_dns_resolution(self, hostname)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._check_network_connectivity(self, hostname, port)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._check_network_health(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._get_detailed_connection_status(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._shared__update_connection_status(self, status, error_info)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._should_attempt_reconnection(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin._wait_for_network_recovery(self, max_wait)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.can_send_messages(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.get_connection_status_summary(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.get_health_status(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.health_check(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.is_actually_connected(self)` - No description
  - [MISSING] `DiscordConnectionHealthMixin.manual_reconnect(self)` - No description

#### `communication/communication_channels/discord/events/interaction_router.py`
**Functions:**
- [MISSING] `_build_suggestion_button_response(bot, custom_id, button_label, internal_user_id)` - No description
- [MISSING] `_extract_suggestion_button_label(interaction, custom_id)` - No description
- [MISSING] `_handle_application_command_interaction(bot, interaction)` - No description
- [MISSING] `_handle_component_interaction(bot, interaction)` - No description
- [OK] `_handle_modal_submit_interaction(bot, interaction)` - Route a Discord modal submit to the create-hub handler when it matches.
- [MISSING] `_handle_start_command_welcome(interaction, discord_user_id)` - No description
- [MISSING] `_handle_suggestion_button(bot, interaction, custom_id)` - No description
- [MISSING] `_handle_welcome_button(bot, interaction, custom_id)` - No description
- [MISSING] `_send_suggestion_followup(bot, interaction, response)` - No description
- [OK] `handle_discord_interaction(bot, interaction)` - Handle Discord interactions (slash commands, buttons, etc.).

#### `communication/communication_channels/discord/events/lifecycle.py`
**Functions:**
- [OK] `handle_disconnect(bot)` - Handle Discord disconnect events.
- [OK] `handle_error(bot, event)` - Handle Discord error events.
- [OK] `handle_guild_join(guild)` - Handle when the bot is added to a new Discord server.
- [OK] `run_on_ready_internal(bot)` - Run post-ready startup tasks once per connection.

#### `communication/communication_channels/discord/events/message_handler.py`
**Functions:**
- [MISSING] `_handle_unrecognized_user_message(message, discord_user_id)` - No description
- [MISSING] `_process_identified_user_message(bot, message, internal_user_id, discord_user_id)` - No description
- [MISSING] `_sync_discord_user_id(internal_user_id, discord_user_id)` - No description
- [OK] `handle_discord_message(bot, message)` - Process inbound Discord messages through the interaction manager.

#### `communication/communication_channels/discord/events/message_reactions.py`
**Functions:**
- [OK] `_reaction_kind(emoji)` - Return up or down for a clearly positive or negative emoji, otherwise None.
- [OK] `handle_message_reaction(bot, payload)` - Turn a positive or negative reaction into more similar messages, or retire that one.

#### `communication/communication_channels/discord/events/protocol.py`
**Functions:**
- [OK] `_check_dns_resolution(self, hostname)` - Return whether DNS resolution succeeds for the given hostname.
- [OK] `_check_network_connectivity(self, hostname, port)` - Return whether a TCP connection to the host/port succeeds.
- [OK] `_create_action_row(self, button_labels, button_payloads)` - Create a Discord UI view containing the given suggestion or pagination buttons.
- [OK] `_create_discord_embed(self, message, rich_data)` - Build a Discord embed from a plain-text message and optional rich_data payload.
- [OK] `_get_action_row_inputs(self, suggestions, rich_data)` - Derive button labels and payloads for suggestion or pagination action rows.
- [OK] `_has_display_rich_data(self, rich_data)` - Return whether rich_data contains fields that should render in a Discord embed.
- [OK] `_resolve_interaction_view_from_rich_data(self, rich_data)` - Resolve a requested channel-specific interaction view.
- [OK] `_schedule_ready_tasks(self, bot)` - Schedule post-ready maintenance such as slash-command sync after login.
- [OK] `_send_to_channel(self, channel, message, rich_data, suggestions, owner_user_id)` - Send a message (with optional embed, rich data, and buttons) to a channel.
- [OK] `_set_status(self, status, reason)` - Update channel lifecycle status, optionally recording a human-readable reason.
- [OK] `_shared__update_connection_status(self, status, error_info)` - Record detailed Discord connection status and optional diagnostic metadata.
- [OK] `_start_discord_webhook_server_for_ready(self)` - Start the Discord webhook server once the bot connection is ready.
- [OK] `get_status(self)` - Return the channel lifecycle status for this Discord bot instance.
**Classes:**
- [OK] `DiscordHandlerHost` - Structural typing surface of ``DiscordBot`` used by extracted handler modules.
  - [OK] `DiscordHandlerHost._check_dns_resolution(self, hostname)` - Return whether DNS resolution succeeds for the given hostname.
  - [OK] `DiscordHandlerHost._check_network_connectivity(self, hostname, port)` - Return whether a TCP connection to the host/port succeeds.
  - [OK] `DiscordHandlerHost._create_action_row(self, button_labels, button_payloads)` - Create a Discord UI view containing the given suggestion or pagination buttons.
  - [OK] `DiscordHandlerHost._create_discord_embed(self, message, rich_data)` - Build a Discord embed from a plain-text message and optional rich_data payload.
  - [OK] `DiscordHandlerHost._get_action_row_inputs(self, suggestions, rich_data)` - Derive button labels and payloads for suggestion or pagination action rows.
  - [OK] `DiscordHandlerHost._has_display_rich_data(self, rich_data)` - Return whether rich_data contains fields that should render in a Discord embed.
  - [OK] `DiscordHandlerHost._resolve_interaction_view_from_rich_data(self, rich_data)` - Resolve a requested channel-specific interaction view.
  - [OK] `DiscordHandlerHost._schedule_ready_tasks(self, bot)` - Schedule post-ready maintenance such as slash-command sync after login.
  - [OK] `DiscordHandlerHost._send_to_channel(self, channel, message, rich_data, suggestions, owner_user_id)` - Send a message (with optional embed, rich data, and buttons) to a channel.
  - [OK] `DiscordHandlerHost._set_status(self, status, reason)` - Update channel lifecycle status, optionally recording a human-readable reason.
  - [OK] `DiscordHandlerHost._shared__update_connection_status(self, status, error_info)` - Record detailed Discord connection status and optional diagnostic metadata.
  - [OK] `DiscordHandlerHost._start_discord_webhook_server_for_ready(self)` - Start the Discord webhook server once the bot connection is ready.
  - [OK] `DiscordHandlerHost.get_status(self)` - Return the channel lifecycle status for this Discord bot instance.

#### `communication/communication_channels/discord/events/status.py`
**Classes:**
- [OK] `DiscordConnectionStatus` - Detailed Discord connection status for better error reporting.

#### `communication/communication_channels/discord/interaction_views.py`
**Functions:**
- [OK] `_defer_if_no_running_loop(factory)` - Return a view immediately when in an event loop, otherwise defer creation.
- [MISSING] `create_checkin_view(user_id)` - No description
- [MISSING] `create_create_hub_view(user_id)` - No description
- [MISSING] `create_task_list_view(user_id)` - No description
- [MISSING] `create_task_reminder_view(user_id)` - No description
- [MISSING] `create_task_simplify_view(user_id)` - No description
- [MISSING] `create_task_snooze_view(user_id)` - No description
- [OK] `create_view()` - Create the Discord interaction view inside the channel loop.

#### `communication/communication_channels/discord/onboarding/__init__.py`

#### `communication/communication_channels/discord/onboarding/account_flow_handler.py`
**Functions:**
- [OK] `__init__(self, account_identifier, discord_user_id)` - Special Python method
- [OK] `__init__(self, account_identifier, discord_user_id)` - Special Python method
- [OK] `__init__(self, preferred_name, discord_user_id, timeout)` - Initialize the feature selection view for account creation.

Creates a Discord UI view with select menus and buttons for configuring
account features (tasks, check-ins, messages, timezone) during account creation.

Args:
    preferred_name: The display name for the account being created
    discord_user_id: The Discord user ID of the account creator
    timeout: View timeout in seconds (default: 300.0)
- [OK] `__init__(self, parent_view)` - Initialize the task management feature select menu.

Creates a Discord select menu for enabling or disabling task management
features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
- [OK] `__init__(self, parent_view)` - Initialize the check-in feature select menu.

Creates a Discord select menu for enabling or disabling check-in
features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
- [OK] `__init__(self, parent_view)` - Initialize the automated messages feature select menu.

Creates a Discord select menu for enabling or disabling automated
messages features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
- [OK] `__init__(self, parent_view)` - Initialize the timezone selection menu.

Creates a Discord select menu for choosing the user's timezone during
account creation. Limited to 25 options (Discord's maximum).

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
- [OK] `__init__(self, parent_view)` - Initialize the account creation button.

Creates a Discord button that finalizes account creation with the
selected features when clicked.

Args:
    parent_view: The parent FeatureSelectionView containing the selected features
- [MISSING] `callback(self, interaction)` - No description
- [MISSING] `callback(self, interaction)` - No description
- [MISSING] `callback(self, interaction)` - No description
- [MISSING] `callback(self, interaction)` - No description
- [OK] `callback(self, interaction)` - Create the account with selected features.
- [OK] `enter_confirmation_code(self, interaction, button)` - Open the confirmation modal from a Discord component interaction.
- [OK] `on_submit(self, interaction)` - Verify the supplied code and complete the pending account link.
- [MISSING] `on_submit(self, modal_interaction)` - No description
- [MISSING] `on_submit(self, modal_interaction)` - No description
- [OK] `on_timeout(self)` - Handle view timeout.
- [OK] `start_account_creation_flow(interaction, discord_user_id, discord_username)` - Start the account creation flow via Discord modal.

Args:
    interaction: The Discord interaction (button click)
    discord_user_id: The user's Discord ID
    discord_username: Optional Discord username to prefill
- [OK] `start_account_linking_flow(interaction, discord_user_id)` - Start the account linking flow with confirmation code.

Args:
    interaction: The Discord interaction (button click)
    discord_user_id: The user's Discord ID
**Classes:**
- [OK] `CheckinFeatureSelect` - Select menu for check-in feature.
  - [OK] `CheckinFeatureSelect.__init__(self, parent_view)` - Initialize the check-in feature select menu.

Creates a Discord select menu for enabling or disabling check-in
features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
  - [MISSING] `CheckinFeatureSelect.callback(self, interaction)` - No description
- [OK] `CreateAccountButton` - Button to finalize account creation.
  - [OK] `CreateAccountButton.__init__(self, parent_view)` - Initialize the account creation button.

Creates a Discord button that finalizes account creation with the
selected features when clicked.

Args:
    parent_view: The parent FeatureSelectionView containing the selected features
  - [OK] `CreateAccountButton.callback(self, interaction)` - Create the account with selected features.
- [MISSING] `CreateAccountModal` - No description
  - [MISSING] `CreateAccountModal.on_submit(self, modal_interaction)` - No description
- [OK] `FeatureSelectionView` - View for selecting account features during creation.
  - [OK] `FeatureSelectionView.__init__(self, preferred_name, discord_user_id, timeout)` - Initialize the feature selection view for account creation.

Creates a Discord UI view with select menus and buttons for configuring
account features (tasks, check-ins, messages, timezone) during account creation.

Args:
    preferred_name: The display name for the account being created
    discord_user_id: The Discord user ID of the account creator
    timeout: View timeout in seconds (default: 300.0)
  - [OK] `FeatureSelectionView.on_timeout(self)` - Handle view timeout.
- [MISSING] `LinkAccountModal` - No description
  - [MISSING] `LinkAccountModal.on_submit(self, modal_interaction)` - No description
- [OK] `MessageFeatureSelect` - Select menu for automated messages feature.
  - [OK] `MessageFeatureSelect.__init__(self, parent_view)` - Initialize the automated messages feature select menu.

Creates a Discord select menu for enabling or disabling automated
messages features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
  - [MISSING] `MessageFeatureSelect.callback(self, interaction)` - No description
- [OK] `TaskFeatureSelect` - Select menu for task management feature.
  - [OK] `TaskFeatureSelect.__init__(self, parent_view)` - Initialize the task management feature select menu.

Creates a Discord select menu for enabling or disabling task management
features during account creation.

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
  - [MISSING] `TaskFeatureSelect.callback(self, interaction)` - No description
- [OK] `TimezoneSelect` - Select menu for timezone selection.
  - [OK] `TimezoneSelect.__init__(self, parent_view)` - Initialize the timezone selection menu.

Creates a Discord select menu for choosing the user's timezone during
account creation. Limited to 25 options (Discord's maximum).

Args:
    parent_view: The parent FeatureSelectionView to update when selection changes
  - [MISSING] `TimezoneSelect.callback(self, interaction)` - No description
- [OK] `_ConfirmLinkModal` - Collect and submit the confirmation code for a pending account link.
  - [OK] `_ConfirmLinkModal.__init__(self, account_identifier, discord_user_id)` - Special Python method
  - [OK] `_ConfirmLinkModal.on_submit(self, interaction)` - Verify the supplied code and complete the pending account link.
- [OK] `_ConfirmLinkView` - Expose a component interaction that is allowed to open the code modal.
  - [OK] `_ConfirmLinkView.__init__(self, account_identifier, discord_user_id)` - Special Python method
  - [OK] `_ConfirmLinkView.enter_confirmation_code(self, interaction, button)` - Open the confirmation modal from a Discord component interaction.

#### `communication/communication_channels/discord/onboarding/welcome_handler.py`
**Functions:**
- [OK] `__init__(self, discord_user_id)` - Initialize the welcome view with account action buttons.

Creates a Discord UI view with buttons for creating a new account
or linking to an existing account. Buttons persist without timeout.

Args:
    discord_user_id: The Discord user ID for the welcome session
- [OK] `clear_welcomed_status(discord_user_id)` - Clear the welcomed status for a Discord user (e.g., when they deauthorize).
- [OK] `get_welcome_message(discord_user_id, discord_username, is_authorization)` - Get a welcome message for a new Discord user.

Args:
    discord_user_id: The user's Discord ID
    discord_username: The user's Discord username (optional, for prefilling)
    is_authorization: True if this is triggered by app authorization (DM), False for server messages

Returns:
    str: Welcome message text
- [OK] `get_welcome_message_view(discord_user_id)` - Create a Discord View with buttons for account creation and linking.

Args:
    discord_user_id: The user's Discord ID

Returns:
    discord.ui.View with buttons for account actions
- [OK] `has_been_welcomed(discord_user_id)` - Check if a Discord user has already been sent a welcome message.
- [OK] `mark_as_welcomed(discord_user_id)` - Mark a Discord user as having been welcomed.
**Classes:**
- [MISSING] `WelcomeView` - No description
  - [OK] `WelcomeView.__init__(self, discord_user_id)` - Initialize the welcome view with account action buttons.

Creates a Discord UI view with buttons for creating a new account
or linking to an existing account. Buttons persist without timeout.

Args:
    discord_user_id: The Discord user ID for the welcome session

#### `communication/communication_channels/discord/ui/__init__.py`

#### `communication/communication_channels/discord/ui/checkin_view.py`
**Functions:**
- [OK] `__init__(self, user_id)` - Initialize the check-in view with action buttons.

Creates a Discord UI view with buttons for canceling check-ins,
skipping questions, and accessing help during the check-in flow.

Args:
    user_id: The internal user ID for the check-in session
- [OK] `_require_checkin_owner(interaction, owner_id)` - Reject check-in button clicks from accounts other than the session owner.
- [OK] `cancel_checkin_button(self, interaction, button)` - Handle Cancel Check-in button click
- [OK] `get_checkin_view(user_id)` - Create a Discord View with buttons for check-in flow.

Args:
    user_id: The user's internal user ID

Returns:
    discord.ui.View with buttons for check-in actions
- [OK] `more_button(self, interaction, button)` - Handle More button click - show additional information
- [OK] `skip_question_button(self, interaction, button)` - Handle Skip Question button click
**Classes:**
- [MISSING] `CheckinView` - No description
  - [OK] `CheckinView.__init__(self, user_id)` - Initialize the check-in view with action buttons.

Creates a Discord UI view with buttons for canceling check-ins,
skipping questions, and accessing help during the check-in flow.

Args:
    user_id: The internal user ID for the check-in session
  - [OK] `CheckinView.cancel_checkin_button(self, interaction, button)` - Handle Cancel Check-in button click
  - [OK] `CheckinView.more_button(self, interaction, button)` - Handle More button click - show additional information
  - [OK] `CheckinView.skip_question_button(self, interaction, button)` - Handle Skip Question button click

#### `communication/communication_channels/discord/ui/create_item_ui.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `__init__(self)` - Special Python method
- [OK] `__init__(self)` - Special Python method
- [OK] `_bind_modal_button_callback(label, discord_bot, modal_builder)` - Return a Discord button callback that opens a create-hub modal.
- [OK] `_build_custom_task_modal(user_id, discord_bot)` - Return an empty custom-task modal.
- [OK] `_build_new_note_modal(user_id, discord_bot)` - Return a Discord modal for creating a titled note.
- [OK] `_build_quick_note_modal(user_id, discord_bot)` - Return a Discord modal for capturing a quick note.
- [OK] `_build_task_modal(user_id, discord_bot)` - Return a task create modal, optionally prefilled from a template.
- [OK] `_build_template_task_modal(user_id, discord_bot, template_id)` - Return a task modal prefilled from a built-in template.
- [OK] `_create_failure_response(item_name, command_example)` - Return actionable recovery text when a create-hub handler fails.
- [OK] `_modal_field_values(interaction)` - Read text-input values from a modal-submit interaction payload.
- [OK] `_run_handler(user_id, intent, entities, original_message)` - Run a create-hub command handler intent and return its response.
- [OK] `_submit_task_form(modal_interaction, discord_bot)` - Defer and run a create-task intent after a modal submit.
- [MISSING] `callback(interaction)` - No description
- [OK] `create_hub_rich_data(user_id)` - Rich-data marker for attaching the create hub view when sending on Discord.
- [OK] `entities_from_shared_fields()` - Build handler entities dict from shared modal fields.
- [OK] `get_create_hub_view(user_id, discord_bot)` - Return a button menu for task templates and note/task modals.
- [OK] `handle_create_hub_modal_submit(interaction, discord_bot)` - Handle a create-hub task modal submit, including after a bot restart.

Returns True when this interaction was a create-hub task modal.
- [MISSING] `on_submit(self, modal_interaction)` - No description
- [MISSING] `on_submit(self, modal_interaction)` - No description
- [MISSING] `on_submit(self, modal_interaction)` - No description
- [OK] `parse_modal_tags(tags_value)` - Parse comma- or space-separated tags from a modal text field.
**Classes:**
- [MISSING] `NewNoteModal` - No description
  - [OK] `NewNoteModal.__init__(self)` - Special Python method
  - [MISSING] `NewNoteModal.on_submit(self, modal_interaction)` - No description
- [MISSING] `QuickNoteModal` - No description
  - [OK] `QuickNoteModal.__init__(self)` - Special Python method
  - [MISSING] `QuickNoteModal.on_submit(self, modal_interaction)` - No description
- [MISSING] `TaskFormModal` - No description
  - [OK] `TaskFormModal.__init__(self)` - Special Python method
  - [MISSING] `TaskFormModal.on_submit(self, modal_interaction)` - No description

#### `communication/communication_channels/discord/ui/helpers.py`
**Functions:**
- [OK] `deliver_handler_response(interaction, response, discord_bot)` - Send a handler response via interaction followup (call after defer).
- [OK] `internal_user_id(interaction)` - Map a Discord interaction to the internal MHM user id.
- [OK] `run_discord_handler_intent(user_id, intent, entities, original_message)` - Run a command handler for a Discord UI action.

#### `communication/communication_channels/discord/ui/rich_delivery.py`
**Functions:**
- [MISSING] `_create_action_row(self, suggestions, suggestion_payloads)` - No description
- [OK] `_create_discord_embed(self, message, rich_data)` - Create a Discord embed from rich response data.
- [OK] `_discord_button_style_for_suggestion(self, label)` - Choose Discord button style from suggestion label semantics.
- [MISSING] `_get_action_row_inputs(self, suggestions, rich_data)` - No description
- [MISSING] `_get_pagination_actions(self, rich_data)` - No description
- [MISSING] `_get_suggestion_payloads(self, rich_data)` - No description
- [MISSING] `_has_display_rich_data(self, rich_data)` - No description
- [MISSING] `_pagination_action_button_data(self, action)` - No description
- [MISSING] `_pagination_action_value(self, action, field, default)` - No description
- [OK] `_remember_outbound_message(self, sent, rich_data)` - Store the Discord message id for the message that was just sent.
- [MISSING] `_resolve_interaction_view_from_rich_data(self, rich_data)` - No description
- [OK] `_send_message_internal(self, recipient, message, rich_data, suggestions, custom_view)` - Send a Discord message inside the bot event loop.
- [OK] `_send_to_channel(self, channel, message, rich_data, suggestions, owner_user_id)` - Send a message directly to a Discord channel.
- [OK] `_validate_discord_user_accessibility(self, user_id)` - Validate if a Discord user ID is still accessible.
**Classes:**
- [OK] `DiscordRichDeliveryMixin` - Rich delivery surface shared by the thin Discord bot host.
  - [MISSING] `DiscordRichDeliveryMixin._create_action_row(self, suggestions, suggestion_payloads)` - No description
  - [OK] `DiscordRichDeliveryMixin._create_discord_embed(self, message, rich_data)` - Create a Discord embed from rich response data.
  - [OK] `DiscordRichDeliveryMixin._discord_button_style_for_suggestion(self, label)` - Choose Discord button style from suggestion label semantics.
  - [MISSING] `DiscordRichDeliveryMixin._get_action_row_inputs(self, suggestions, rich_data)` - No description
  - [MISSING] `DiscordRichDeliveryMixin._get_pagination_actions(self, rich_data)` - No description
  - [MISSING] `DiscordRichDeliveryMixin._get_suggestion_payloads(self, rich_data)` - No description
  - [MISSING] `DiscordRichDeliveryMixin._has_display_rich_data(self, rich_data)` - No description
  - [MISSING] `DiscordRichDeliveryMixin._pagination_action_button_data(self, action)` - No description
  - [MISSING] `DiscordRichDeliveryMixin._pagination_action_value(self, action, field, default)` - No description
  - [OK] `DiscordRichDeliveryMixin._remember_outbound_message(self, sent, rich_data)` - Store the Discord message id for the message that was just sent.
  - [MISSING] `DiscordRichDeliveryMixin._resolve_interaction_view_from_rich_data(self, rich_data)` - No description
  - [OK] `DiscordRichDeliveryMixin._send_message_internal(self, recipient, message, rich_data, suggestions, custom_view)` - Send a Discord message inside the bot event loop.
  - [OK] `DiscordRichDeliveryMixin._send_to_channel(self, channel, message, rich_data, suggestions, owner_user_id)` - Send a message directly to a Discord channel.
  - [OK] `DiscordRichDeliveryMixin._validate_discord_user_accessibility(self, user_id)` - Validate if a Discord user ID is still accessible.

#### `communication/communication_channels/discord/ui/task_list_ui.py`
**Functions:**
- [OK] `__init__(self, user_id, task_id, discord_bot)` - Special Python method
- [OK] `__init__(self, user_id, task_items, discord_bot, list_offset)` - Special Python method
- [MISSING] `_bind_show_more_callback(button, payload, discord_bot, owner_user_id)` - No description
- [MISSING] `_format_task_detail(user_id, task_id)` - No description
- [MISSING] `_run_handler_intent(user_id, intent, entities, original_message)` - No description
- [MISSING] `_start_flow(self, interaction, flow_kind)` - No description
- [OK] `_task_flow_response(user_id, task_id, flow_kind)` - Start a task follow-up flow and return the first prompt.
- [OK] `breakdown_button(self, interaction, button)` - Request suggestions explicitly and show a review before saving.
- [MISSING] `callback(self, interaction)` - No description
- [MISSING] `callback(interaction)` - No description
- [MISSING] `complete_button(self, interaction, button)` - No description
- [MISSING] `due_date_button(self, interaction, button)` - No description
- [OK] `get_task_list_view(user_id, task_items, pagination_actions, discord_bot, list_offset)` - Task picker select plus optional Show More button.
- [MISSING] `more_button(self, interaction, button)` - No description
- [MISSING] `priority_button(self, interaction, button)` - No description
- [MISSING] `reminders_button(self, interaction, button)` - No description
**Classes:**
- [OK] `TaskDetailView` - Ephemeral actions for one task.
  - [OK] `TaskDetailView.__init__(self, user_id, task_id, discord_bot)` - Special Python method
  - [MISSING] `TaskDetailView._start_flow(self, interaction, flow_kind)` - No description
  - [OK] `TaskDetailView.breakdown_button(self, interaction, button)` - Request suggestions explicitly and show a review before saving.
  - [MISSING] `TaskDetailView.complete_button(self, interaction, button)` - No description
  - [MISSING] `TaskDetailView.due_date_button(self, interaction, button)` - No description
  - [MISSING] `TaskDetailView.more_button(self, interaction, button)` - No description
  - [MISSING] `TaskDetailView.priority_button(self, interaction, button)` - No description
  - [MISSING] `TaskDetailView.reminders_button(self, interaction, button)` - No description
- [OK] `TaskListSelect` - Dropdown to pick a task from the current list page.
  - [OK] `TaskListSelect.__init__(self, user_id, task_items, discord_bot, list_offset)` - Special Python method
  - [MISSING] `TaskListSelect.callback(self, interaction)` - No description

#### `communication/communication_channels/discord/ui/task_reminder_view.py`
**Functions:**
- [OK] `__init__(self, user_id, task_id, task_title)` - Store the task this custom snooze applies to.
- [OK] `__init__(self, user_id, task_id, task_title)` - Initialize a Discord task reminder view with buttons.

Args:
    user_id: The user's internal user ID
    task_id: The task ID to display in the reminder
    task_title: The title of the task to display
- [OK] `__init__(self, user_id, task_id, task_title)` - Store the task to snooze for the choice buttons.
- [OK] `__init__(self, user_id, task_id, task_title, steps)` - Store the suggested steps for this task.
- [OK] `__init__(self, parent_view)` - Special Python method
- [OK] `__init__(self, parent_view)` - Offer the suggested steps, with all of them selected.
- [OK] `_require_task_owner(interaction, owner_id)` - Reject task UI interactions from Discord accounts other than the owner.
- [OK] `_run_snooze_command(self, interaction, command)` - Defer and run a channel-agnostic snooze command.
- [OK] `add_all(self, interaction, button)` - Save every suggested step.
- [OK] `add_steps(self, interaction, titles)` - Save the chosen steps under the original task.
- [OK] `callback(self, interaction)` - Save the steps the user left selected.
- [OK] `cancel(self, interaction, button)` - Dismiss suggestions without changing the task.
- [OK] `complete_task_button(self, interaction, button)` - Handle Complete Task button click
- [OK] `finish_review(self)` - Disable this review and clear only its matching text prompt.
- [OK] `get_task_reminder_view(user_id, task_id, task_title)` - Create a Discord View with buttons for task reminder actions.

Args:
    user_id: The user's internal user ID
    task_id: The task ID
    task_title: The task title

Returns:
    discord.ui.View with buttons for task reminder actions
- [OK] `get_task_simplify_view(user_id, task_id, task_title, steps)` - Create buttons that save suggested steps under the original task.
- [OK] `get_task_snooze_choice_view(user_id, task_id, task_title)` - Create buttons for 1 hour, tonight/tomorrow morning, next week, and custom snooze.
- [OK] `interaction_check(self, interaction)` - Keep suggested steps attached to their requesting account.
- [OK] `more_button(self, interaction, button)` - Handle More button click - show additional information
- [OK] `on_submit(self, interaction)` - Snooze the reminder until the typed time.
- [OK] `on_submit(self, interaction)` - Require the original owner and an open review before saving.
- [OK] `own_step(self, interaction, button)` - Let the user write a step without a model request.
- [OK] `remind_later_button(self, interaction, button)` - Handle Remind Me Later by asking when to ping again.
- [OK] `restore_task_reminder_views(client)` - Register saved task buttons so old reminder messages survive a restart.
- [OK] `simplify_button(self, interaction, button)` - Suggest smaller steps and let the user save them as subtasks.
- [OK] `snooze_custom(self, interaction, button)` - Open a modal so the user can type a custom snooze time.
- [OK] `snooze_next_week(self, interaction, button)` - Snooze the reminder until next week.
- [OK] `snooze_one_hour(self, interaction, button)` - Snooze the reminder for one hour.
- [OK] `snooze_tonight(self, interaction, button)` - Snooze until tonight, or tomorrow morning when it is already evening.
**Classes:**
- [MISSING] `TaskBreakdownView` - No description
  - [OK] `TaskBreakdownView.__init__(self, user_id, task_id, task_title, steps)` - Store the suggested steps for this task.
  - [OK] `TaskBreakdownView.add_all(self, interaction, button)` - Save every suggested step.
  - [OK] `TaskBreakdownView.add_steps(self, interaction, titles)` - Save the chosen steps under the original task.
  - [OK] `TaskBreakdownView.cancel(self, interaction, button)` - Dismiss suggestions without changing the task.
  - [OK] `TaskBreakdownView.finish_review(self)` - Disable this review and clear only its matching text prompt.
  - [OK] `TaskBreakdownView.interaction_check(self, interaction)` - Keep suggested steps attached to their requesting account.
  - [OK] `TaskBreakdownView.own_step(self, interaction, button)` - Let the user write a step without a model request.
- [MISSING] `TaskReminderView` - No description
  - [OK] `TaskReminderView.__init__(self, user_id, task_id, task_title)` - Initialize a Discord task reminder view with buttons.

Args:
    user_id: The user's internal user ID
    task_id: The task ID to display in the reminder
    task_title: The title of the task to display
  - [OK] `TaskReminderView.complete_task_button(self, interaction, button)` - Handle Complete Task button click
  - [OK] `TaskReminderView.more_button(self, interaction, button)` - Handle More button click - show additional information
  - [OK] `TaskReminderView.remind_later_button(self, interaction, button)` - Handle Remind Me Later by asking when to ping again.
  - [OK] `TaskReminderView.simplify_button(self, interaction, button)` - Suggest smaller steps and let the user save them as subtasks.
- [MISSING] `TaskSnoozeChoiceView` - No description
  - [OK] `TaskSnoozeChoiceView.__init__(self, user_id, task_id, task_title)` - Store the task to snooze for the choice buttons.
  - [OK] `TaskSnoozeChoiceView._run_snooze_command(self, interaction, command)` - Defer and run a channel-agnostic snooze command.
  - [OK] `TaskSnoozeChoiceView.snooze_custom(self, interaction, button)` - Open a modal so the user can type a custom snooze time.
  - [OK] `TaskSnoozeChoiceView.snooze_next_week(self, interaction, button)` - Snooze the reminder until next week.
  - [OK] `TaskSnoozeChoiceView.snooze_one_hour(self, interaction, button)` - Snooze the reminder for one hour.
  - [OK] `TaskSnoozeChoiceView.snooze_tonight(self, interaction, button)` - Snooze until tonight, or tomorrow morning when it is already evening.
- [OK] `_OwnStepModal` - Save a user-written step using the same validation as suggested steps.
  - [OK] `_OwnStepModal.__init__(self, parent_view)` - Special Python method
  - [OK] `_OwnStepModal.on_submit(self, interaction)` - Require the original owner and an open review before saving.
- [MISSING] `_StepSelect` - No description
  - [OK] `_StepSelect.__init__(self, parent_view)` - Offer the suggested steps, with all of them selected.
  - [OK] `_StepSelect.callback(self, interaction)` - Save the steps the user left selected.
- [OK] `_TaskSnoozeCustomModal` - Collect a custom snooze time without changing the task due date.
  - [OK] `_TaskSnoozeCustomModal.__init__(self, user_id, task_id, task_title)` - Store the task this custom snooze applies to.
  - [OK] `_TaskSnoozeCustomModal.on_submit(self, interaction)` - Snooze the reminder until the typed time.

#### `communication/communication_channels/discord/webhooks/__init__.py`

#### `communication/communication_channels/discord/webhooks/handler.py`
**Functions:**
- [MISSING] `_send_welcome_dm()` - No description
- [OK] `handle_application_authorized(event_data, bot_instance)` - Handle APPLICATION_AUTHORIZED webhook event.

This is triggered when a user authorizes the app.
We should send them a welcome DM immediately.

Args:
    event_data: The webhook event data
    bot_instance: The Discord bot instance (for sending DMs)

Returns:
    bool: True if handled successfully
- [OK] `handle_webhook_event(event_type, event_data, bot_instance)` - Route webhook events to appropriate handlers.

Args:
    event_type: The type of webhook event
    event_data: The event data
    bot_instance: The Discord bot instance

Returns:
    bool: True if handled successfully
- [OK] `parse_webhook_event(body)` - Parse Discord webhook event from request body.

Args:
    body: JSON string of the webhook event

Returns:
    Dict with event data, or None if invalid
- [OK] `verify_webhook_signature(signature, timestamp, body, public_key)` - Verify Discord webhook signature.

Discord signs webhook requests using ed25519. For simplicity, we'll verify
the signature matches Discord's expected format.

Args:
    signature: The X-Signature-Ed25519 header value
    timestamp: The X-Signature-Timestamp header value
    body: The raw request body
    public_key: The application's public key

Returns:
    bool: True if signature is valid

#### `communication/communication_channels/discord/webhooks/server.py`
**Functions:**
- [OK] `__init__(self, port, bot_instance)` - Initialize webhook server.

Args:
    port: Port to listen on
    bot_instance: Discord bot instance (for sending DMs)
- [OK] `do_GET(self)` - Handle GET requests (health check)
- [OK] `do_OPTIONS(self)` - Handle OPTIONS requests (CORS preflight)
- [OK] `do_POST(self)` - Handle POST requests (Discord webhook events) - accepts any path
- [OK] `log_message(self, format)` - Override to use our logger instead of stderr
- [OK] `start(self)` - Start the webhook server
- [OK] `stop(self)` - Stop the webhook server
**Classes:**
- [OK] `DiscordWebhookHandler` - HTTP request handler for Discord webhook events
  - [OK] `DiscordWebhookHandler.do_GET(self)` - Handle GET requests (health check)
  - [OK] `DiscordWebhookHandler.do_OPTIONS(self)` - Handle OPTIONS requests (CORS preflight)
  - [OK] `DiscordWebhookHandler.do_POST(self)` - Handle POST requests (Discord webhook events) - accepts any path
  - [OK] `DiscordWebhookHandler.log_message(self, format)` - Override to use our logger instead of stderr
- [OK] `WebhookServer` - HTTP server for receiving Discord webhook events
  - [OK] `WebhookServer.__init__(self, port, bot_instance)` - Initialize webhook server.

Args:
    port: Port to listen on
    bot_instance: Discord bot instance (for sending DMs)
  - [OK] `WebhookServer.start(self)` - Start the webhook server
  - [OK] `WebhookServer.stop(self)` - Stop the webhook server

#### `communication/communication_channels/discord/webhooks/tunnel.py`
**Functions:**
- [OK] `_drain_ngrok_stderr(proc)` - Drain ngrok stderr so a full pipe cannot block the child process.
- [MISSING] `_has_external_ngrok_tunnel(self)` - No description
- [MISSING] `_start_discord_webhook_server_for_ready(self)` - No description
- [MISSING] `_start_ngrok_tunnel(self, port)` - No description
- [MISSING] `_stop_ngrok_tunnel(self)` - No description
**Classes:**
- [OK] `DiscordWebhookTunnelMixin` - Ngrok and webhook-server startup helpers for the Discord host.
  - [MISSING] `DiscordWebhookTunnelMixin._has_external_ngrok_tunnel(self)` - No description
  - [MISSING] `DiscordWebhookTunnelMixin._start_discord_webhook_server_for_ready(self)` - No description
  - [MISSING] `DiscordWebhookTunnelMixin._start_ngrok_tunnel(self, port)` - No description
  - [MISSING] `DiscordWebhookTunnelMixin._stop_ngrok_tunnel(self)` - No description

#### `communication/communication_channels/email/bot.py`
**Functions:**
- [OK] `__init__(self, config)` - Initialize the EmailBot with configuration.

Args:
    config: Channel configuration object. If None, creates default config
           with email-specific settings (max_retries=3, retry_delay=1.0,
           backoff_multiplier=2.0)
- [MISSING] `_get_email_config(self)` - No description
- [OK] `_mark_message_seen_sync(self, imap_uid, expected_uid_validity)` - Mark one IMAP UID \Seen and verify that the server accepted it.
- [OK] `_receive_emails_sync(self)` - Receive emails synchronously - only fetches UNSEEN emails for efficiency
- [OK] `_receive_emails_sync__extract_body(self, msg)` - Extract plain text body from email message
- [OK] `_receive_emails_sync_once(self, imap_server, smtp_user, smtp_password)` - Fetch one bounded batch using stable IMAP UIDs.
- [OK] `_send_smtp_payload(original_send, data, handed_off)` - Send one SMTP payload and note when it is the finished message body.

A dropped write is logged and raised again. The error decorator is not
used here, because its recovery step would write the body a second time.
- [OK] `_watch_smtp_body(server, handed_off)` - Mark when sendmail has written the message body, before the acceptance reply.
- [OK] `attempted_email_message_id(manager)` - Return the Message-ID from the latest email attempt, including a failed send.
- [OK] `build_outbound_message_id(sender, requested)` - Return a Message-ID for an outbound email, reusing one when the caller set it.
- [OK] `channel_type(self)` - Get the channel type for email bot.

Returns:
    ChannelType.SYNC: Email operations are synchronous
- [OK] `consume_receive_error(self)` - Return and clear the most recent inbox receive failure.
- [OK] `decode_email_subject(subject)` - Decode every encoded-word fragment using its declared charset.
- [OK] `health_check(self)` - Perform health check on email connections
- [OK] `imap_uid_validity(mail)` - Return the selected mailbox UIDVALIDITY value, when advertised.
- [OK] `initialize(self)` - Initialize the email bot
- [OK] `initialize__test_imap_connection(self)` - Test IMAP connection synchronously
- [OK] `initialize__test_smtp_connection(self)` - Test SMTP connection synchronously
- [OK] `mark_message_seen(self, imap_uid)` - Mark one inbox message read after it has been handled.
- [OK] `message_id_for_retry(manager, requested)` - Keep the Message-ID from this attempt so a retry does not mint a second one.
- [OK] `receive_messages(self)` - Receive messages from email
- [OK] `reply_kind_from_send_kwargs(kwargs)` - Choose check-in, task reminder, or general message from send options.
- [OK] `send_message(self, recipient, message)` - Send message via email
- [OK] `send_message__send_email_sync(self, recipient, message, kwargs)` - Send email synchronously and remember its Message-ID for later replies.

Returns True only after the server accepts the message.
A dropped connection is retried once when it happens before the body is sent.
If the body was already written and the acceptance reply is lost, returns
"unconfirmed" so the caller does not send a second copy.
- [OK] `shutdown(self)` - Shutdown the email bot
**Classes:**
- [MISSING] `EmailBot` - No description
  - [OK] `EmailBot.__init__(self, config)` - Initialize the EmailBot with configuration.

Args:
    config: Channel configuration object. If None, creates default config
           with email-specific settings (max_retries=3, retry_delay=1.0,
           backoff_multiplier=2.0)
  - [MISSING] `EmailBot._get_email_config(self)` - No description
  - [OK] `EmailBot._mark_message_seen_sync(self, imap_uid, expected_uid_validity)` - Mark one IMAP UID \Seen and verify that the server accepted it.
  - [OK] `EmailBot._receive_emails_sync(self)` - Receive emails synchronously - only fetches UNSEEN emails for efficiency
  - [OK] `EmailBot._receive_emails_sync__extract_body(self, msg)` - Extract plain text body from email message
  - [OK] `EmailBot._receive_emails_sync_once(self, imap_server, smtp_user, smtp_password)` - Fetch one bounded batch using stable IMAP UIDs.
  - [OK] `EmailBot.channel_type(self)` - Get the channel type for email bot.

Returns:
    ChannelType.SYNC: Email operations are synchronous
  - [OK] `EmailBot.consume_receive_error(self)` - Return and clear the most recent inbox receive failure.
  - [OK] `EmailBot.health_check(self)` - Perform health check on email connections
  - [OK] `EmailBot.initialize(self)` - Initialize the email bot
  - [OK] `EmailBot.initialize__test_imap_connection(self)` - Test IMAP connection synchronously
  - [OK] `EmailBot.initialize__test_smtp_connection(self)` - Test SMTP connection synchronously
  - [OK] `EmailBot.mark_message_seen(self, imap_uid)` - Mark one inbox message read after it has been handled.
  - [OK] `EmailBot.receive_messages(self)` - Receive messages from email
  - [OK] `EmailBot.send_message(self, recipient, message)` - Send message via email
  - [OK] `EmailBot.send_message__send_email_sync(self, recipient, message, kwargs)` - Send email synchronously and remember its Message-ID for later replies.

Returns True only after the server accepts the message.
A dropped connection is retried once when it happens before the body is sent.
If the body was already written and the acceptance reply is lost, returns
"unconfirmed" so the caller does not send a second copy.
  - [OK] `EmailBot.shutdown(self)` - Shutdown the email bot
- [OK] `EmailBotError` - Custom exception for email bot-related errors.

#### `communication/communication_channels/email/inbound_processor.py`
**Functions:**
- [OK] `__init__(self, get_email_channel, run_async_sync, is_runtime_running)` - Special Python method
- [OK] `_mark_handled_email_seen(self, email_channel, imap_uid, imap_uid_validity)` - Mark one inbox message read after handling succeeds.
- [OK] `_poll_once(self, email_channel)` - Receive available email messages once and process unseen message IDs.
- [OK] `_polling_loop(self)` - Background thread that periodically polls for incoming emails.
- [OK] `_record_poll_failure(self, error)` - Increase the poll delay and log only meaningful outage transitions.
- [OK] `_record_poll_success(self)` - Restore normal polling after a successful inbox check.
- [OK] `_remember_processed_email_id(self, email_id)` - Bound the in-memory duplicate guard after an acknowledgement succeeds.
- [OK] `_reply_subject(self, email_subject)` - Keep a single Re: prefix on the reply subject.
- [OK] `_route_registered_reply(self, user_id, reply_text, context)` - Send a check-in or task reply to that flow, otherwise use normal chat.
- [OK] `polling_thread(self)` - Return the active polling thread, if one has been started.
- [OK] `process_incoming_email(self, email_msg)` - Process an incoming email message and send a response.

Returns True only after the message is handled, so the caller can mark it read.
- [OK] `send_email_response(self, recipient_email, response_text, subject, in_reply_to, references, user_id, reply_kind, task_id)` - Send a threaded email response to a user.
- [OK] `should_ignore_inbound_sender(self, sender_email)` - Return True for known non-user/system senders that should never get replies.
- [OK] `start_polling(self)` - Start the email polling thread.
- [OK] `stop_polling(self)` - Stop the email polling thread.
**Classes:**
- [OK] `EmailInboundProcessor` - Polls the email channel, routes inbound messages, and sends replies.
  - [OK] `EmailInboundProcessor.__init__(self, get_email_channel, run_async_sync, is_runtime_running)` - Special Python method
  - [OK] `EmailInboundProcessor._mark_handled_email_seen(self, email_channel, imap_uid, imap_uid_validity)` - Mark one inbox message read after handling succeeds.
  - [OK] `EmailInboundProcessor._poll_once(self, email_channel)` - Receive available email messages once and process unseen message IDs.
  - [OK] `EmailInboundProcessor._polling_loop(self)` - Background thread that periodically polls for incoming emails.
  - [OK] `EmailInboundProcessor._record_poll_failure(self, error)` - Increase the poll delay and log only meaningful outage transitions.
  - [OK] `EmailInboundProcessor._record_poll_success(self)` - Restore normal polling after a successful inbox check.
  - [OK] `EmailInboundProcessor._remember_processed_email_id(self, email_id)` - Bound the in-memory duplicate guard after an acknowledgement succeeds.
  - [OK] `EmailInboundProcessor._reply_subject(self, email_subject)` - Keep a single Re: prefix on the reply subject.
  - [OK] `EmailInboundProcessor._route_registered_reply(self, user_id, reply_text, context)` - Send a check-in or task reply to that flow, otherwise use normal chat.
  - [OK] `EmailInboundProcessor.polling_thread(self)` - Return the active polling thread, if one has been started.
  - [OK] `EmailInboundProcessor.process_incoming_email(self, email_msg)` - Process an incoming email message and send a response.

Returns True only after the message is handled, so the caller can mark it read.
  - [OK] `EmailInboundProcessor.send_email_response(self, recipient_email, response_text, subject, in_reply_to, references, user_id, reply_kind, task_id)` - Send a threaded email response to a user.
  - [OK] `EmailInboundProcessor.should_ignore_inbound_sender(self, sender_email)` - Return True for known non-user/system senders that should never get replies.
  - [OK] `EmailInboundProcessor.start_polling(self)` - Start the email polling thread.
  - [OK] `EmailInboundProcessor.stop_polling(self)` - Stop the email polling thread.

#### `communication/communication_channels/email/quote_strip.py`
**Functions:**
- [OK] `html_to_plain_text(html_text)` - Turn an HTML email part into plain text while keeping line breaks.
- [OK] `strip_quoted_reply(body)` - Return the new reply text, without the quoted original or a standard signature.

#### `communication/communication_channels/email/reply_context.py`
**Functions:**
- [OK] `_context_path(user_id)` - Return the per-user email reply index path.
- [OK] `_load_context(user_id)` - Load the reply index, or an empty index when the file is missing.
- [OK] `_normalized_context(data)` - Return the bounded mutable shape used by reply-context transactions.
- [OK] `_save_context(user_id, data)` - Persist the reply index for one user.
- [OK] `add_handled_id(current)` - Add one inbound ID to the latest locked context document.
- [OK] `add_thread(current)` - Add one outbound thread to the latest locked context document.
- [OK] `find_reply_context(user_id, in_reply_to, references)` - Return the outbound email this reply is answering, when we sent it.
- [OK] `inbound_already_handled(user_id, message_id)` - Return True when this inbound Message-ID was already answered.
- [OK] `mark_inbound_handled(user_id, message_id)` - Remember an inbound Message-ID so a later poll does not answer it twice.
- [OK] `message_ids_in_header(value)` - Return every Message-ID found in an In-Reply-To or References header.
- [OK] `normalize_message_id(value)` - Return one Message-ID in angle brackets, or an empty string.
- [OK] `record_outbound_email(user_id, message_id)` - Store the outbound Message-ID so a later reply can find this email.

#### `communication/communication_channels/interaction_view_factory.py`
**Functions:**
- [OK] `create_interaction_view(channel_name, view_type, user_id)` - Create a channel-specific interaction view when the channel supports it.

#### `communication/communication_channels/sms/__init__.py`

#### `communication/communication_channels/sms/bot.py`
**Functions:**
- [OK] `__init__(self, config)` - Initialize SMS lifecycle state without starting a listener or sending texts.
- [OK] `channel_type(self)` - Use the synchronous channel execution model.
- [OK] `health_check(self)` - Check local readiness and listener liveness without contacting Twilio.
- [OK] `initialize(self)` - Start exactly one explicitly enabled SMS mode, failing closed on setup errors.
- [OK] `receive_messages(self)` - No external inbox; use simulate_incoming for explicit local input.
- [OK] `send_message(self, recipient, message)` - Submit once through Twilio or capture a message in the simulation outbox.
- [OK] `shutdown(self)` - Stop accepting SMS work and close the live listener if present.
- [OK] `simulate_incoming(self, sender, message)` - Resolve a unique saved phone number, run a command, and save its reply.

This can persist real command changes; use test accounts for simulation.
Never expose this entry point as an unauthenticated network endpoint.
**Classes:**
- [OK] `SmsBot` - Explicit mode selection; simulation never submits to a provider.
  - [OK] `SmsBot.__init__(self, config)` - Initialize SMS lifecycle state without starting a listener or sending texts.
  - [OK] `SmsBot.channel_type(self)` - Use the synchronous channel execution model.
  - [OK] `SmsBot.health_check(self)` - Check local readiness and listener liveness without contacting Twilio.
  - [OK] `SmsBot.initialize(self)` - Start exactly one explicitly enabled SMS mode, failing closed on setup errors.
  - [OK] `SmsBot.receive_messages(self)` - No external inbox; use simulate_incoming for explicit local input.
  - [OK] `SmsBot.send_message(self, recipient, message)` - Submit once through Twilio or capture a message in the simulation outbox.
  - [OK] `SmsBot.shutdown(self)` - Stop accepting SMS work and close the live listener if present.
  - [OK] `SmsBot.simulate_incoming(self, sender, message)` - Resolve a unique saved phone number, run a command, and save its reply.

This can persist real command changes; use test accounts for simulation.
Never expose this entry point as an unauthenticated network endpoint.

#### `communication/communication_channels/sms/phone.py`
**Functions:**
- [OK] `normalize_phone(value)` - Accept an international number with optional display punctuation.

#### `communication/communication_channels/sms/server.py`
**Functions:**
- [OK] `__init__(self, transport, port)` - Bind a loopback listener whose requests use the supplied transport validator.
- [OK] `do_POST(self)` - Validate bounded form input and return safe HTTP responses without logging content.
- [OK] `log_message(self, format)` - Do not log request parameters or identifying URLs.
- [OK] `start(self)` - Start the bound webhook server on its background thread.
- [OK] `stop(self)` - Stop the listener, release its socket, and wait briefly for its thread.
**Classes:**
- [MISSING] `Handler` - No description
  - [OK] `Handler.do_POST(self)` - Validate bounded form input and return safe HTTP responses without logging content.
  - [OK] `Handler.log_message(self, format)` - Do not log request parameters or identifying URLs.
- [MISSING] `SmsWebhookServer` - No description
  - [OK] `SmsWebhookServer.__init__(self, transport, port)` - Bind a loopback listener whose requests use the supplied transport validator.
  - [OK] `SmsWebhookServer.start(self)` - Start the bound webhook server on its background thread.
  - [OK] `SmsWebhookServer.stop(self)` - Stop the listener, release its socket, and wait briefly for its thread.

#### `communication/communication_channels/sms/twilio_transport.py`
**Functions:**
- [OK] `__init__(self, bot)` - Validate owner consent and pilot settings before creating the provider client.
- [OK] `_send(self, recipient, message)` - Submit once, distinguishing provider rejection from uncertain acceptance.
- [OK] `allowed(self, number)` - Confirm a verified recipient still belongs to an eligible paid account.
- [OK] `process(self, path, params, signature)` - Validate the fixed public URL; never trust forwarded/Host headers.
- [OK] `route(self, text, user_id, number)` - Route an explicit command or an unambiguous short reply through shared handlers.
- [OK] `send(self, recipient, message)` - Serialize one submission and preserve uncertain outcomes without automatic retry.
**Classes:**
- [OK] `TwilioTransport` - Own provider boundaries; keep task/check-in mutations in shared handlers.
  - [OK] `TwilioTransport.__init__(self, bot)` - Validate owner consent and pilot settings before creating the provider client.
  - [OK] `TwilioTransport._send(self, recipient, message)` - Submit once, distinguishing provider rejection from uncertain acceptance.
  - [OK] `TwilioTransport.allowed(self, number)` - Confirm a verified recipient still belongs to an eligible paid account.
  - [OK] `TwilioTransport.process(self, path, params, signature)` - Validate the fixed public URL; never trust forwarded/Host headers.
  - [OK] `TwilioTransport.route(self, text, user_id, number)` - Route an explicit command or an unambiguous short reply through shared handlers.
  - [OK] `TwilioTransport.send(self, recipient, message)` - Serialize one submission and preserve uncertain outcomes without automatic retry.

#### `communication/communication_channels/website/__init__.py`

#### `communication/communication_channels/website/bot.py`
**Functions:**
- [OK] `__init__(self, config)` - Special Python method
- [MISSING] `channel_type(self)` - No description
- [MISSING] `health_check(self)` - No description
- [MISSING] `initialize(self)` - No description
- [MISSING] `receive_messages(self)` - No description
- [MISSING] `send_message(self, recipient, message)` - No description
- [MISSING] `shutdown(self)` - No description
**Classes:**
- [OK] `WebsiteBot` - Always-on channel that keeps a copy of outbound messages for the website.
  - [OK] `WebsiteBot.__init__(self, config)` - Special Python method
  - [MISSING] `WebsiteBot.channel_type(self)` - No description
  - [MISSING] `WebsiteBot.health_check(self)` - No description
  - [MISSING] `WebsiteBot.initialize(self)` - No description
  - [MISSING] `WebsiteBot.receive_messages(self)` - No description
  - [MISSING] `WebsiteBot.send_message(self, recipient, message)` - No description
  - [MISSING] `WebsiteBot.shutdown(self)` - No description

#### `communication/communication_channels/website/inbox.py`
**Functions:**
- [OK] `_append_website_chat_exchange_locked(user_id, user_message, reply)` - Append a web transcript after its account-level privacy state is checked.
- [OK] `_chat_interaction_turns(user_id, existing)` - Add Discord and email exchanges that are not already website turns.
- [OK] `_chat_turns(loaded)` - Return the saved website conversation turns from one inbox document.
- [OK] `_load_website_inbox(path)` - Return the saved inbox, or an empty one when the file is not there yet.
- [OK] `_outbound_turns(user_id, existing)` - Add MHM messages sent on any channel that are not already in the transcript.
- [OK] `_pair_counts(turns)` - Count website user-then-MHM pairs already stored as chat turns.
- [OK] `_reactable_by_delivery_id(recent)` - Map delivery IDs to scheduled messages that website reactions can change.
- [OK] `_read_website_inbox(path)` - Return a fresh inbox copy so one caller cannot change the empty default.
- [OK] `_turn_sort_key(item, index)` - Oldest first. A person speaks before MHM when both share a timestamp.
- [OK] `_visible_turn(item)` - Return one stored chat turn the home page can show.
- [OK] `_with_reaction(turn, reactable)` - Attach the scheduled delivery when this MHM message can take a reaction.
- [OK] `add_exchange(current)` - Append the exchange to the latest inbox document under one lock.
- [OK] `add_message(current)` - Append to the latest inbox document while its file lock is held.
- [OK] `append_website_chat_exchange(user_id, user_message, reply)` - Keep one website message and MHM's reply so the next login can show them.
- [OK] `clear_turns(current)` - Keep the outbound inbox while deleting persistent chat text.
- [OK] `clear_website_chat_turns(user_id)` - Remove saved website conversation turns while preserving delivered messages.
- [OK] `deliver_to_website(user_id, message, category)` - Store one outbound message for every user, beside their email or Discord channel.
- [OK] `list_home_conversation(user_id)` - Return one timeline of website, Discord, and email messages, oldest first.
- [OK] `list_website_chat_turns(user_id)` - Return the website conversation for one user, oldest first.
- [OK] `list_website_messages(user_id)` - Return stored website deliveries for one user, oldest first.

#### `communication/communication_channels/whatsapp/__init__.py`

#### `communication/communication_channels/whatsapp/bot.py`
**Functions:**
- [OK] `__init__(self, config)` - Special Python method
- [OK] `channel_type(self)` - Use synchronous transport submission behind the async channel interface.
- [MISSING] `health_check(self)` - No description
- [MISSING] `initialize(self)` - No description
- [OK] `receive_messages(self)` - Return no polled messages because signed webhooks deliver inbound events.
- [MISSING] `send_message(self, recipient, message)` - No description
- [MISSING] `shutdown(self)` - No description
**Classes:**
- [MISSING] `WhatsAppBot` - No description
  - [OK] `WhatsAppBot.__init__(self, config)` - Special Python method
  - [OK] `WhatsAppBot.channel_type(self)` - Use synchronous transport submission behind the async channel interface.
  - [MISSING] `WhatsAppBot.health_check(self)` - No description
  - [MISSING] `WhatsAppBot.initialize(self)` - No description
  - [OK] `WhatsAppBot.receive_messages(self)` - Return no polled messages because signed webhooks deliver inbound events.
  - [MISSING] `WhatsAppBot.send_message(self, recipient, message)` - No description
  - [MISSING] `WhatsAppBot.shutdown(self)` - No description

#### `communication/communication_channels/whatsapp/server.py`
**Functions:**
- [OK] `__init__(self, transport, port)` - Special Python method
- [OK] `do_GET(self)` - Validate Meta's webhook challenge without exposing the verify token.
- [OK] `do_POST(self)` - Accept bounded signed event bodies and return only safe HTTP status codes.
- [OK] `log_message(self, format)` - Suppress request logging so webhook secrets and identifiers stay private.
- [MISSING] `start(self)` - No description
- [MISSING] `stop(self)` - No description
**Classes:**
- [MISSING] `Handler` - No description
  - [OK] `Handler.do_GET(self)` - Validate Meta's webhook challenge without exposing the verify token.
  - [OK] `Handler.do_POST(self)` - Accept bounded signed event bodies and return only safe HTTP status codes.
  - [OK] `Handler.log_message(self, format)` - Suppress request logging so webhook secrets and identifiers stay private.
- [MISSING] `WhatsAppWebhookServer` - No description
  - [OK] `WhatsAppWebhookServer.__init__(self, transport, port)` - Special Python method
  - [MISSING] `WhatsAppWebhookServer.start(self)` - No description
  - [MISSING] `WhatsAppWebhookServer.stop(self)` - No description

#### `communication/communication_channels/whatsapp/transport.py`
**Functions:**
- [OK] `__init__(self, bot)` - Special Python method
- [MISSING] `_incoming(self, message)` - No description
- [OK] `_open_pending(self, number, uid)` - Submit and remove saved messages after the user reopens the reply window.
- [MISSING] `_submit(self, payload, user_id)` - No description
- [MISSING] `process(self, raw, signature)` - No description
- [MISSING] `send(self, recipient, message)` - No description
**Classes:**
- [OK] `MetaTransport` - Keep provider I/O and identity checks outside shared business handlers.
  - [OK] `MetaTransport.__init__(self, bot)` - Special Python method
  - [MISSING] `MetaTransport._incoming(self, message)` - No description
  - [OK] `MetaTransport._open_pending(self, number, uid)` - Submit and remove saved messages after the user reopens the reply window.
  - [MISSING] `MetaTransport._submit(self, payload, user_id)` - No description
  - [MISSING] `MetaTransport.process(self, raw, signature)` - No description
  - [MISSING] `MetaTransport.send(self, recipient, message)` - No description

#### `communication/core/__init__.py`
**Functions:**
- [OK] `__getattr__(name)` - Lazy import handler for items with circular dependencies.

Note: This function intentionally does not use @handle_errors decorator
to avoid circular dependencies with error handling infrastructure.

#### `communication/core/channel_monitor.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the channel monitor
- [OK] `_attempt_channel_restart(self, channel_name)` - Attempt to restart a specific channel
- [OK] `_check_and_restart_stuck_channels(self)` - Check for stuck channels and attempt restarts
- [OK] `_restart_monitor_loop(self)` - Main restart monitor loop that checks channel health
- [OK] `get_channel_health_status(self)` - Get health status for all monitored channels
- [OK] `record_channel_failure(self, channel_name)` - Record a failure for a specific channel
- [OK] `record_channel_success(self, channel_name)` - Record a success for a specific channel (resets failure count)
- [OK] `reset_channel_failures(self, channel_name)` - Reset failure counts for a specific channel or all channels
- [OK] `set_channels(self, channels_dict)` - Set the channels dictionary for monitoring
- [OK] `start_restart_monitor(self)` - Start the automatic restart monitor thread
- [OK] `stop_restart_monitor(self)` - Stop the automatic restart monitor thread
**Classes:**
- [OK] `ChannelMonitor` - Monitors channel health and manages automatic restart logic
  - [OK] `ChannelMonitor.__init__(self)` - Initialize the channel monitor
  - [OK] `ChannelMonitor._attempt_channel_restart(self, channel_name)` - Attempt to restart a specific channel
  - [OK] `ChannelMonitor._check_and_restart_stuck_channels(self)` - Check for stuck channels and attempt restarts
  - [OK] `ChannelMonitor._restart_monitor_loop(self)` - Main restart monitor loop that checks channel health
  - [OK] `ChannelMonitor.get_channel_health_status(self)` - Get health status for all monitored channels
  - [OK] `ChannelMonitor.record_channel_failure(self, channel_name)` - Record a failure for a specific channel
  - [OK] `ChannelMonitor.record_channel_success(self, channel_name)` - Record a success for a specific channel (resets failure count)
  - [OK] `ChannelMonitor.reset_channel_failures(self, channel_name)` - Reset failure counts for a specific channel or all channels
  - [OK] `ChannelMonitor.set_channels(self, channels_dict)` - Set the channels dictionary for monitoring
  - [OK] `ChannelMonitor.start_restart_monitor(self)` - Start the automatic restart monitor thread
  - [OK] `ChannelMonitor.stop_restart_monitor(self)` - Stop the automatic restart monitor thread

#### `communication/core/channel_orchestrator.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the CommunicationManager singleton
- [OK] `__init____setup_event_loop(self)` - Set up a dedicated background event loop for sync->async bridging.

Always runs the managed loop in its own daemon thread so concurrent
sync callers can safely use run_coroutine_threadsafe instead of nested
or overlapping run_until_complete calls.
- [OK] `__new__(cls)` - Ensure that only one instance of the CommunicationManager exists (Singleton pattern).
- [OK] `_channel_can_send(self, channel)` - Return whether a channel is ready to send using its capability if present.
- [OK] `_channel_send_failure_detail(self, channel)` - Return a concise channel-provided failure reason, when available.
- [OK] `_check_logging_health(self)` - Check if logging is still working and recover if needed.

Verifies that the logging system is functional and attempts to restart it if issues are detected.
- [OK] `_expire_checkin_flow_if_needed(self, user_id, category)` - Expire check-in flow if this is a non-scheduled message.
- [OK] `_get_conversation_manager()` - Lazy import to avoid import cycles with message processing.
- [OK] `_get_default_channel_configs(self)` - Get default channel configurations
- [OK] `_initialize_channel_with_retry(self, channel, config)` - Initialize a channel with retry logic
- [OK] `_initialize_channel_with_retry_sync(self, channel, config)` - Synchronous version of channel initialization with retry logic
- [OK] `_register_managed_loop(cls, loop, thread)` - Track a managed loop so abandoned singleton resets can still stop it.
- [OK] `_send_ai_generated_message(self, user_id, category, messaging_service, recipient)` - Send an AI-generated personalized message using one explicit data source.

The website copy is stored only after the channel accepts the message
or reports that the body was handed off without confirmation.

Returns:
    tuple[bool, str | None]: (success, message_content) - True if sent successfully, and the message content that was sent
- [OK] `_send_retry_message_sync(self, channel_name, recipient, message)` - Retry one pending message while leaving requeue ownership to RetryManager.
- [OK] `_shutdown_all_async(self)` - Async method to shutdown all channels
- [OK] `_shutdown_sync(self)` - Synchronous shutdown method for all channels.

Stops all communication channels and cleans up resources.
- [OK] `_start_all_async(self)` - Async method to start all configured channels
- [OK] `_start_sync(self)` - Synchronous method to start all configured channels
- [OK] `_stop_loop_and_thread(loop, thread)` - Stop one managed asyncio loop and join its thread.
- [OK] `_stop_managed_event_loop(self)` - Stop this instance's background event loop thread if it is running.
- [OK] `_unregister_managed_loop(cls, loop)` - Remove a managed loop from the process-wide registry.
- [OK] `broadcast_message(self, recipients, message)` - Send message to multiple channels
- [OK] `get_active_channels(self)` - Get active channels with validation.

Returns:
    List[str]: List of active channels, empty list if failed
- [OK] `get_all_statuses(self)` - Get status of all channels
- [OK] `get_channel_connectivity_status(self, channel_name)` - Get detailed connectivity status for a channel if it exposes one.
- [OK] `get_channel_status(self, channel_name)` - Get status of a specific channel
- [OK] `get_configured_channels(self)` - Get configured channels with validation.

Returns:
    List[str]: List of configured channels, empty list if failed
- [OK] `get_last_task_reminder(self, user_id)` - Get last task reminder with validation.

Returns:
    Optional[str]: Last task reminder, None if failed
- [OK] `get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve channel recipient for a user (ServiceRequestDeliveryPort).

Returns:
    Optional[str]: Recipient ID, None if failed
- [OK] `get_registered_channels(self)` - Get registered channels with validation.

Returns:
    List[str]: List of registered channels, empty list if failed
- [OK] `handle_message_sending(self, user_id, category, is_scheduled_trigger, allow_deferral, skip_ai_cache, message_id)` - Handle sending messages for a user and category with improved recipient resolution.
Now uses scheduled check-ins instead of random replacement.
- [OK] `handle_task_reminder(self, user_id, task_identifier, message_id)` - Handle sending task reminders for a user.

``task_identifier`` matches the task record's canonical ``id`` (or another
value ``get_task_by_id`` accepts), not the legacy JSON key ``task_id``.

Returns:
    MessageSendResult: Standard send outcome for reminder dispatch.
- [OK] `health_check_all(self)` - Perform health check on all channels
- [OK] `initialize_channels_from_config(self, channel_configs)` - Initialize channels from configuration with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `initialize_channels_from_config__initialize_channels_async(self)` - Async method to initialize all configured channels
- [OK] `receive_messages(self)` - Receive messages from all communication channels
- [OK] `run_event_loop()` - Run the managed event loop forever on a dedicated thread.
- [OK] `send_account_notice(self, user_id, message)` - Send one account notice through the preferred channel and website inbox.
- [OK] `send_checkin_prompt(self, user_id, messaging_service, recipient)` - Public delivery-port wrapper for scheduled check-in prompts.
- [OK] `send_message(self, channel_name, recipient, message)` - Send message via specified channel using unified interface
- [OK] `send_message_sync(self, channel_name, recipient, message)` - Synchronous wrapper with logging health check
- [OK] `send_message_sync__queue_failed_message(self, user_id, category, message, recipient, channel_name)` - Queue a failed message for retry
- [OK] `send_message_sync__run_async_sync(self, coro)` - Run async function synchronously using the managed background loop.
- [OK] `set_scheduler_manager(self, scheduler_manager)` - Set the scheduler manager for the communication manager.
- [OK] `shutdown_managed_event_loops(cls)` - Stop every tracked communication event loop in this process.

Tests often clear ``_instance`` without calling ``stop_all()``. The
abandoned daemon loops then keep pytest-xdist workers from exiting.
- [OK] `start_all(self)` - Start all communication channels with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `start_all__start_restart_monitor(self)` - Start the automatic restart monitor thread
- [OK] `start_all__start_retry_thread(self)` - Start the retry thread for failed messages
- [OK] `stop_all(self)` - Stop all communication channels with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `stop_all__stop_restart_monitor(self)` - Stop the automatic restart monitor thread
- [OK] `stop_all__stop_retry_thread(self)` - Stop the retry thread
**Classes:**
- [OK] `BotInitializationError` - Custom exception for bot initialization failures.
- [OK] `CommunicationManager` - Manages all communication channels with improved modularity
  - [OK] `CommunicationManager.__init__(self)` - Initialize the CommunicationManager singleton
  - [OK] `CommunicationManager.__init____setup_event_loop(self)` - Set up a dedicated background event loop for sync->async bridging.

Always runs the managed loop in its own daemon thread so concurrent
sync callers can safely use run_coroutine_threadsafe instead of nested
or overlapping run_until_complete calls.
  - [OK] `CommunicationManager.__new__(cls)` - Ensure that only one instance of the CommunicationManager exists (Singleton pattern).
  - [OK] `CommunicationManager._channel_can_send(self, channel)` - Return whether a channel is ready to send using its capability if present.
  - [OK] `CommunicationManager._channel_send_failure_detail(self, channel)` - Return a concise channel-provided failure reason, when available.
  - [OK] `CommunicationManager._check_logging_health(self)` - Check if logging is still working and recover if needed.

Verifies that the logging system is functional and attempts to restart it if issues are detected.
  - [OK] `CommunicationManager._expire_checkin_flow_if_needed(self, user_id, category)` - Expire check-in flow if this is a non-scheduled message.
  - [OK] `CommunicationManager._get_default_channel_configs(self)` - Get default channel configurations
  - [OK] `CommunicationManager._initialize_channel_with_retry(self, channel, config)` - Initialize a channel with retry logic
  - [OK] `CommunicationManager._initialize_channel_with_retry_sync(self, channel, config)` - Synchronous version of channel initialization with retry logic
  - [OK] `CommunicationManager._register_managed_loop(cls, loop, thread)` - Track a managed loop so abandoned singleton resets can still stop it.
  - [OK] `CommunicationManager._send_ai_generated_message(self, user_id, category, messaging_service, recipient)` - Send an AI-generated personalized message using one explicit data source.

The website copy is stored only after the channel accepts the message
or reports that the body was handed off without confirmation.

Returns:
    tuple[bool, str | None]: (success, message_content) - True if sent successfully, and the message content that was sent
  - [OK] `CommunicationManager._send_retry_message_sync(self, channel_name, recipient, message)` - Retry one pending message while leaving requeue ownership to RetryManager.
  - [OK] `CommunicationManager._shutdown_all_async(self)` - Async method to shutdown all channels
  - [OK] `CommunicationManager._shutdown_sync(self)` - Synchronous shutdown method for all channels.

Stops all communication channels and cleans up resources.
  - [OK] `CommunicationManager._start_all_async(self)` - Async method to start all configured channels
  - [OK] `CommunicationManager._start_sync(self)` - Synchronous method to start all configured channels
  - [OK] `CommunicationManager._stop_loop_and_thread(loop, thread)` - Stop one managed asyncio loop and join its thread.
  - [OK] `CommunicationManager._stop_managed_event_loop(self)` - Stop this instance's background event loop thread if it is running.
  - [OK] `CommunicationManager._unregister_managed_loop(cls, loop)` - Remove a managed loop from the process-wide registry.
  - [OK] `CommunicationManager.broadcast_message(self, recipients, message)` - Send message to multiple channels
  - [OK] `CommunicationManager.get_active_channels(self)` - Get active channels with validation.

Returns:
    List[str]: List of active channels, empty list if failed
  - [OK] `CommunicationManager.get_all_statuses(self)` - Get status of all channels
  - [OK] `CommunicationManager.get_channel_connectivity_status(self, channel_name)` - Get detailed connectivity status for a channel if it exposes one.
  - [OK] `CommunicationManager.get_channel_status(self, channel_name)` - Get status of a specific channel
  - [OK] `CommunicationManager.get_configured_channels(self)` - Get configured channels with validation.

Returns:
    List[str]: List of configured channels, empty list if failed
  - [OK] `CommunicationManager.get_last_task_reminder(self, user_id)` - Get last task reminder with validation.

Returns:
    Optional[str]: Last task reminder, None if failed
  - [OK] `CommunicationManager.get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve channel recipient for a user (ServiceRequestDeliveryPort).

Returns:
    Optional[str]: Recipient ID, None if failed
  - [OK] `CommunicationManager.get_registered_channels(self)` - Get registered channels with validation.

Returns:
    List[str]: List of registered channels, empty list if failed
  - [OK] `CommunicationManager.handle_message_sending(self, user_id, category, is_scheduled_trigger, allow_deferral, skip_ai_cache, message_id)` - Handle sending messages for a user and category with improved recipient resolution.
Now uses scheduled check-ins instead of random replacement.
  - [OK] `CommunicationManager.handle_task_reminder(self, user_id, task_identifier, message_id)` - Handle sending task reminders for a user.

``task_identifier`` matches the task record's canonical ``id`` (or another
value ``get_task_by_id`` accepts), not the legacy JSON key ``task_id``.

Returns:
    MessageSendResult: Standard send outcome for reminder dispatch.
  - [OK] `CommunicationManager.health_check_all(self)` - Perform health check on all channels
  - [OK] `CommunicationManager.initialize_channels_from_config(self, channel_configs)` - Initialize channels from configuration with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `CommunicationManager.initialize_channels_from_config__initialize_channels_async(self)` - Async method to initialize all configured channels
  - [OK] `CommunicationManager.receive_messages(self)` - Receive messages from all communication channels
  - [OK] `CommunicationManager.send_account_notice(self, user_id, message)` - Send one account notice through the preferred channel and website inbox.
  - [OK] `CommunicationManager.send_checkin_prompt(self, user_id, messaging_service, recipient)` - Public delivery-port wrapper for scheduled check-in prompts.
  - [OK] `CommunicationManager.send_message(self, channel_name, recipient, message)` - Send message via specified channel using unified interface
  - [OK] `CommunicationManager.send_message_sync(self, channel_name, recipient, message)` - Synchronous wrapper with logging health check
  - [OK] `CommunicationManager.send_message_sync__queue_failed_message(self, user_id, category, message, recipient, channel_name)` - Queue a failed message for retry
  - [OK] `CommunicationManager.send_message_sync__run_async_sync(self, coro)` - Run async function synchronously using the managed background loop.
  - [OK] `CommunicationManager.set_scheduler_manager(self, scheduler_manager)` - Set the scheduler manager for the communication manager.
  - [OK] `CommunicationManager.shutdown_managed_event_loops(cls)` - Stop every tracked communication event loop in this process.

Tests often clear ``_instance`` without calling ``stop_all()``. The
abandoned daemon loops then keep pytest-xdist workers from exiting.
  - [OK] `CommunicationManager.start_all(self)` - Start all communication channels with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `CommunicationManager.start_all__start_restart_monitor(self)` - Start the automatic restart monitor thread
  - [OK] `CommunicationManager.start_all__start_retry_thread(self)` - Start the retry thread for failed messages
  - [OK] `CommunicationManager.stop_all(self)` - Stop all communication channels with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `CommunicationManager.stop_all__stop_restart_monitor(self)` - Stop the automatic restart monitor thread
  - [OK] `CommunicationManager.stop_all__stop_retry_thread(self)` - Stop the retry thread
- [OK] `MessageSendError` - Custom exception for message sending failures.

#### `communication/core/factory.py`
**Functions:**
- [OK] `_initialize_registry(cls)` - Initialize the channel registry from configuration
- [OK] `create_channel(cls, name, config)` - Create a channel instance
- [OK] `get_registered_channels(cls)` - Get list of registered channel types
**Classes:**
- [OK] `ChannelFactory` - Factory for creating communication channels using config-based discovery
  - [OK] `ChannelFactory._initialize_registry(cls)` - Initialize the channel registry from configuration
  - [OK] `ChannelFactory.create_channel(cls, name, config)` - Create a channel instance
  - [OK] `ChannelFactory.get_registered_channels(cls)` - Get list of registered channel types

#### `communication/core/message_send_result.py`
**Functions:**
- [OK] `deferred(cls, user_id, category)` - Result when a scheduled send is deferred (e.g. user mid-conversation flow).
- [OK] `failed(cls, user_id, category, message_id)` - Result when sending failed or prerequisites were missing.
- [OK] `matches_request(self, user_id, category)` - True if this result applies to the given test-send request identity.
- [OK] `sent(cls, user_id, category, sent_text)` - Result when a message was accepted for delivery (content may be None for some paths).
- [OK] `skipped(cls, user_id, category)` - Result when no message was sent but the run completed without transport error.
- [OK] `unconfirmed(cls, user_id, category, sent_text)` - Result when the message body was sent and acceptance was not confirmed.

The scheduler must not send another copy.
**Classes:**
- [OK] `MessageSendResult` - Outcome of ``CommunicationManager.handle_message_sending``.
  - [OK] `MessageSendResult.deferred(cls, user_id, category)` - Result when a scheduled send is deferred (e.g. user mid-conversation flow).
  - [OK] `MessageSendResult.failed(cls, user_id, category, message_id)` - Result when sending failed or prerequisites were missing.
  - [OK] `MessageSendResult.matches_request(self, user_id, category)` - True if this result applies to the given test-send request identity.
  - [OK] `MessageSendResult.sent(cls, user_id, category, sent_text)` - Result when a message was accepted for delivery (content may be None for some paths).
  - [OK] `MessageSendResult.skipped(cls, user_id, category)` - Result when no message was sent but the run completed without transport error.
  - [OK] `MessageSendResult.unconfirmed(cls, user_id, category, sent_text)` - Result when the message body was sent and acceptance was not confirmed.

The scheduler must not send another copy.

#### `communication/core/retry_manager.py`
**Functions:**
- [OK] `__init__(self, send_callback)` - Initialize the retry manager

Args:
    send_callback: Optional callable that takes (channel_name, recipient, message, **kwargs)
                  and returns bool indicating success. If None, retries will only be logged.
- [OK] `_delivery_key(user_id, category, message, recipient, channel_name)` - Return the stable identity used to deduplicate one pending delivery.
- [OK] `_process_retry_queue(self)` - Process the retry queue and attempt to resend failed messages
- [OK] `_release_pending_key(self, queued_message)` - Allow a completed or exhausted delivery to be queued again later.
- [OK] `_retry_loop(self)` - Main retry loop that processes failed messages
- [OK] `clear_queue(self)` - Clear all queued messages (use with caution)
- [OK] `get_queue_size(self)` - Get the current size of the retry queue
- [OK] `queue_failed_message(self, user_id, category, message, recipient, channel_name)` - Queue a failed delivery once while an equivalent retry is pending.
- [OK] `start_retry_thread(self)` - Start the retry thread for failed messages
- [OK] `stop_retry_thread(self)` - Stop the retry thread
**Classes:**
- [OK] `QueuedMessage` - Represents a message that failed to send and is queued for retry
- [OK] `RetryManager` - Manages message retry logic and failed message queuing
  - [OK] `RetryManager.__init__(self, send_callback)` - Initialize the retry manager

Args:
    send_callback: Optional callable that takes (channel_name, recipient, message, **kwargs)
                  and returns bool indicating success. If None, retries will only be logged.
  - [OK] `RetryManager._delivery_key(user_id, category, message, recipient, channel_name)` - Return the stable identity used to deduplicate one pending delivery.
  - [OK] `RetryManager._process_retry_queue(self)` - Process the retry queue and attempt to resend failed messages
  - [OK] `RetryManager._release_pending_key(self, queued_message)` - Allow a completed or exhausted delivery to be queued again later.
  - [OK] `RetryManager._retry_loop(self)` - Main retry loop that processes failed messages
  - [OK] `RetryManager.clear_queue(self)` - Clear all queued messages (use with caution)
  - [OK] `RetryManager.get_queue_size(self)` - Get the current size of the retry queue
  - [OK] `RetryManager.queue_failed_message(self, user_id, category, message, recipient, channel_name)` - Queue a failed delivery once while an equivalent retry is pending.
  - [OK] `RetryManager.start_retry_thread(self)` - Start the retry thread for failed messages
  - [OK] `RetryManager.stop_retry_thread(self)` - Stop the retry thread

#### `communication/core/welcome_manager.py`
**Functions:**
- [OK] `_load_welcome_tracking()` - Load the welcome tracking data.
- [OK] `_save_welcome_tracking(tracking_data)` - Save the welcome tracking data.
- [OK] `clear_welcomed_status(channel_identifier, channel_type)` - Clear the welcomed status for a user (e.g., when they deauthorize).

Args:
    channel_identifier: The user's channel-specific identifier
    channel_type: The type of channel ('discord', 'email', etc.)

Returns:
    bool: True if successful
- [OK] `get_returning_discord_user_id(discord_user_id)` - Recognize only a retained account still linked to this Discord identity.

Welcome history is not identity evidence. Non-creating reads also reject a
stale index pointing at deleted account data without reconstructing it.
- [OK] `get_welcome_message(channel_identifier, channel_type, username, is_authorization)` - Get onboarding copy, or a reconnect acknowledgement for a linked Discord account.

Args:
    channel_identifier: The user's channel-specific identifier
    channel_type: The type of channel ('discord', 'email', etc.)
    username: Optional username to prefill
    is_authorization: True if this is triggered by app authorization, False for general messages

Returns:
    str: Welcome message text
- [OK] `has_been_welcomed(channel_identifier, channel_type)` - Check if a user has already been sent a welcome message.

Args:
    channel_identifier: The user's channel-specific identifier (Discord ID, email, etc.)
    channel_type: The type of channel ('discord', 'email', etc.)

Returns:
    bool: True if user has been welcomed
- [OK] `mark_as_welcomed(channel_identifier, channel_type)` - Mark a user as having been welcomed.

Args:
    channel_identifier: The user's channel-specific identifier
    channel_type: The type of channel ('discord', 'email', etc.)

Returns:
    bool: True if successful
- [OK] `welcome_tracking_json_path()` - Path to welcome-tracking JSON under the current BASE_DATA_DIR (tests may patch BASE_DATA_DIR).

#### `communication/delivery/__init__.py`

#### `communication/delivery/message_dispatcher.py`
**Functions:**
- [OK] `__init__(self, communication_manager)` - Special Python method
- [MISSING] `_schedule_fields(msg)` - No description
- [MISSING] `deduplicate_candidate_messages(self, user_id, category, all_messages)` - No description
- [MISSING] `filter_messages_by_day_and_period(self, messages, current_days, matching_periods)` - No description
- [MISSING] `load_predefined_messages_library(self, user_id, category)` - No description
- [MISSING] `normalize_message_selection_periods(self, matching_periods, valid_periods)` - No description
- [MISSING] `select_weighted_message(self, available_messages, matching_periods)` - No description
- [OK] `send_and_store_predefined_message(self, user_id, category, messaging_service, recipient, message_to_send, matching_periods)` - Send one predefined message and keep a website copy only after the channel accepts it.
- [MISSING] `send_predefined_message(self, user_id, category, messaging_service, recipient)` - No description
**Classes:**
- [OK] `PredefinedMessageDispatcher` - Loads, filters, selects, and sends predefined category messages.
  - [OK] `PredefinedMessageDispatcher.__init__(self, communication_manager)` - Special Python method
  - [MISSING] `PredefinedMessageDispatcher.deduplicate_candidate_messages(self, user_id, category, all_messages)` - No description
  - [MISSING] `PredefinedMessageDispatcher.filter_messages_by_day_and_period(self, messages, current_days, matching_periods)` - No description
  - [MISSING] `PredefinedMessageDispatcher.load_predefined_messages_library(self, user_id, category)` - No description
  - [MISSING] `PredefinedMessageDispatcher.normalize_message_selection_periods(self, matching_periods, valid_periods)` - No description
  - [MISSING] `PredefinedMessageDispatcher.select_weighted_message(self, available_messages, matching_periods)` - No description
  - [OK] `PredefinedMessageDispatcher.send_and_store_predefined_message(self, user_id, category, messaging_service, recipient, message_to_send, matching_periods)` - Send one predefined message and keep a website copy only after the channel accepts it.
  - [MISSING] `PredefinedMessageDispatcher.send_predefined_message(self, user_id, category, messaging_service, recipient)` - No description

#### `communication/delivery/recipient_resolver.py`
**Functions:**
- [OK] `_resolve_discord_recipient(self, user_id, preferences)` - Return the Discord recipient token for outbound delivery.
- [OK] `_resolve_email_recipient(self, user_id, preferences)` - Return the user's account email address for email delivery.
- [OK] `_resolve_sms_recipient(self, user_id, preferences)` - Use the existing account phone field, requiring a country code.
- [OK] `_resolve_whatsapp_recipient(self, user_id, preferences)` - Use the independently verified WhatsApp contact field.
- [OK] `get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve channel recipient for a user.
**Classes:**
- [OK] `RecipientResolver` - Resolve a user's channel-specific outbound recipient.
  - [OK] `RecipientResolver._resolve_discord_recipient(self, user_id, preferences)` - Return the Discord recipient token for outbound delivery.
  - [OK] `RecipientResolver._resolve_email_recipient(self, user_id, preferences)` - Return the user's account email address for email delivery.
  - [OK] `RecipientResolver._resolve_sms_recipient(self, user_id, preferences)` - Use the existing account phone field, requiring a country code.
  - [OK] `RecipientResolver._resolve_whatsapp_recipient(self, user_id, preferences)` - Use the independently verified WhatsApp contact field.
  - [OK] `RecipientResolver.get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve channel recipient for a user.

#### `communication/message_processing/__init__.py`

#### `communication/message_processing/action_plan_executor.py`
**Functions:**
- [OK] `_apply_result_aware_responses(self, user_id, completed_steps)` - Rewrite each completed handler output using the action_result_response flow.
- [OK] `_combine_handler_responses(responses)` - Merge sequential handler replies into one user-visible response.
- [OK] `_execute_planned_actions(self, plan, user_id, channel_type)` - Dispatch planned actions in order and combine completed handler results.

Result-aware rewriting runs for every completed action when AI is available,
independent of the rule-parser ``enable_ai_enhancement`` flag.
- [OK] `_generate_result_aware_response(self, user_id, action, handler_response, metadata)` - Rewrite handler output using the action_result_response prompt flow.
- [OK] `_load_action_request_helpers()` - Load action request conversion helpers for plan execution.
- [OK] `_normalize_execution_metadata(metadata_list)` - Return single metadata for one-action plans, or a list for multi-action plans.
- [OK] `execute_plan(self, plan, user_id, channel_type)` - Execute a plan and return the user-visible response plus metadata.
- [OK] `get_action_plan_executor()` - Return the shared action plan executor.
- [OK] `handle_message_with_action_planner(user_id, message, channel_type)` - Plan and execute one product-AI interaction.
**Classes:**
- [OK] `ActionExecutionResult` - Product-AI execution outcome for one planned interaction.
- [OK] `ActionPlanExecutor` - Route AIActionPlan outcomes through chat or structured command dispatch.
  - [OK] `ActionPlanExecutor._apply_result_aware_responses(self, user_id, completed_steps)` - Rewrite each completed handler output using the action_result_response flow.
  - [OK] `ActionPlanExecutor._execute_planned_actions(self, plan, user_id, channel_type)` - Dispatch planned actions in order and combine completed handler results.

Result-aware rewriting runs for every completed action when AI is available,
independent of the rule-parser ``enable_ai_enhancement`` flag.
  - [OK] `ActionPlanExecutor._generate_result_aware_response(self, user_id, action, handler_response, metadata)` - Rewrite handler output using the action_result_response prompt flow.
  - [OK] `ActionPlanExecutor.execute_plan(self, plan, user_id, channel_type)` - Execute a plan and return the user-visible response plus metadata.

#### `communication/message_processing/action_request_adapter.py`
**Functions:**
- [OK] `build_action_execution_metadata(request, response)` - Capture handler execution output for result-aware response generation.
- [OK] `build_parsing_result_from_action_request(request)` - Build a ParsingResult suitable for dispatch_structured_command.
- [OK] `convert_action_request_to_parsed_command(request)` - Convert an AI-planned action request into a communication-layer ParsedCommand.
- [OK] `to_dict(self)` - Return a JSON-serializable metadata dict for prompt composition.
**Classes:**
- [OK] `AIActionExecutionMetadata` - Structured execution metadata for result-aware product-AI responses.
  - [OK] `AIActionExecutionMetadata.to_dict(self)` - Return a JSON-serializable metadata dict for prompt composition.

#### `communication/message_processing/command_parser.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the enhanced command parser.

Sets up the parser with AI chatbot integration and interaction handlers,
and initializes rule-based intent patterns for common commands.
- [OK] `_ai_enhanced_parse(self, message, user_id)` - Parse using AI chatbot capabilities
- [OK] `_assign_create_note_title_and_body(self, match, entities)` - Fill title/description from a create_note match (two groups or title:body text).
- [OK] `_assign_entry_ref_and_item_index(match, entities)` - Assign entry_ref and optional item_index from a two-group list-item match.
- [OK] `_assign_match_groups(match, entities, fields)` - Copy required regex groups onto entity keys when all groups are present.
- [OK] `_assign_optional_int_group(match, entities)` - Assign an optional integer capture, using default when missing or invalid.
- [OK] `_assign_parsed_task_identifier(self, entities, identifier)` - Strip a leading 'task ' and store the cleaned task identifier.
- [OK] `_assign_snooze_option_entities(self, entities, message, match)` - Fill snooze_option / snooze_when from a snooze command match.
- [OK] `_assign_task_link_entities(self, entities, remainder)` - Parse URL and optional label from add/remove-link remainder text.
- [OK] `_build_rule_based_result_from_pattern(self, intent, pattern, message_for_match, original_message)` - Build rule-based parsing result for one pattern match attempt.
- [OK] `_calculate_confidence(self, intent, match, message)` - Calculate confidence score for a parsed command
- [OK] `_clean_task_identifier(self, identifier)` - Strip filler words so 'the dentist task' looks up as 'dentist'.
- [OK] `_extract_entities_from_ai_response(self, ai_response)` - Extract entities from AI response text
- [OK] `_extract_entities_rule_based(self, intent, match, message)` - Extract entities using rule-based patterns
- [OK] `_extract_help_entities_rule_based(self, intent, match, message, entities)` - Extract help and examples entities.
- [OK] `_extract_history_analytics_entities_rule_based(self, intent, match, message, entities)` - Extract check-in history and analytics entities.
- [OK] `_extract_intent_from_ai_response(self, ai_response)` - Extract intent from AI response text
- [OK] `_extract_notebook_entities_rule_based(self, intent, match, message, entities)` - Extract notebook and list-related entities.
- [OK] `_extract_phrase_settings_entities_rule_based(self, intent, match, message, entities)` - Extract entities for natural-language phrase preference commands.
- [OK] `_extract_profile_entities_rule_based(self, intent, match, message, entities)` - Extract field and value for an update_profile command.
- [OK] `_extract_schedule_entities_rule_based(self, intent, match, message, entities)` - Extract schedule-related entities and return whether intent was handled.
- [OK] `_extract_task_entities(self, title)` - Extract task-related entities from a task title.
- [OK] `_extract_task_entities_rule_based(self, intent, match, message, entities)` - Extract task-related entities and return whether intent was handled.
- [OK] `_extract_task_name_from_context(self, message)` - Extract task name from natural language context
- [OK] `_extract_update_entities(self, update_text)` - Extract update entities from update text
- [OK] `_is_inline_note_capture(self, message)` - True when the message is a capture phrase such as 'jot down' or 'remember that'.
- [OK] `_is_valid_intent(self, intent)` - Check if intent is supported by any handler
- [OK] `_match_message(message_for_match)` - Attempt to match intents against the provided message.
- [OK] `_match_rule_based_intent(self, intent, message_for_match, original_message)` - Attempt matching all patterns for a specific intent.
- [OK] `_parse_create_list_title_and_items(content)` - Split list-create text into title and item strings.
- [OK] `_parse_key_value_format(self, response)` - Parse key-value format (ACTION: ..., TITLE: ..., etc.)
Returns (intent, entities) tuple
- [OK] `_parse_tags_from_tag_text(tag_text)` - Parse #tags and space-separated tags from tag text.
- [OK] `_parse_time_period(self, time_period)` - Parse a time period string (e.g. 'this week', 'last week', '3 days') into days and period_name.
- [OK] `_parse_title_body_from_content(content)` - Split note/journal content into title and optional body.

Separator priority matches notebook help / phone UX:
1. newline (multi-line body)
2. `|` (documented in NOTEBOOK_HELP_TEXT)
3. `:` (existing shorthand)
- [OK] `_rule_based_parse(self, message, user_id)` - Parse using rule-based patterns
- [OK] `_short_note_title(self, text)` - Use the full capture as title when short; otherwise keep the first words.
- [OK] `_strip_optional_pipe_prefix(text)` - Allow optional `|` after an entry ref (help shows `!append EntryRef | text`).
- [OK] `get_enhanced_command_parser()` - Get the global enhanced command parser instance
- [OK] `get_rule_based_intent_names()` - Return sorted rule-based intent names for AI command prompts.
- [OK] `get_suggestions(self, partial_message)` - Get command suggestions based on partial input
- [OK] `is_soft_create_task_message(text)` - Return True when the message is thinking out loud, not an explicit create.
- [OK] `parse(self, message, user_id)` - Parse a user message into a structured command.

Returns:
    ParsingResult with parsed command, confidence, and method used
- [OK] `parse_command(message)` - Convenience function to parse a command
**Classes:**
- [OK] `EnhancedCommandParser` - Enhanced command parser that combines rule-based and AI parsing
  - [OK] `EnhancedCommandParser.__init__(self)` - Initialize the enhanced command parser.

Sets up the parser with AI chatbot integration and interaction handlers,
and initializes rule-based intent patterns for common commands.
  - [OK] `EnhancedCommandParser._ai_enhanced_parse(self, message, user_id)` - Parse using AI chatbot capabilities
  - [OK] `EnhancedCommandParser._assign_create_note_title_and_body(self, match, entities)` - Fill title/description from a create_note match (two groups or title:body text).
  - [OK] `EnhancedCommandParser._assign_entry_ref_and_item_index(match, entities)` - Assign entry_ref and optional item_index from a two-group list-item match.
  - [OK] `EnhancedCommandParser._assign_match_groups(match, entities, fields)` - Copy required regex groups onto entity keys when all groups are present.
  - [OK] `EnhancedCommandParser._assign_optional_int_group(match, entities)` - Assign an optional integer capture, using default when missing or invalid.
  - [OK] `EnhancedCommandParser._assign_parsed_task_identifier(self, entities, identifier)` - Strip a leading 'task ' and store the cleaned task identifier.
  - [OK] `EnhancedCommandParser._assign_snooze_option_entities(self, entities, message, match)` - Fill snooze_option / snooze_when from a snooze command match.
  - [OK] `EnhancedCommandParser._assign_task_link_entities(self, entities, remainder)` - Parse URL and optional label from add/remove-link remainder text.
  - [OK] `EnhancedCommandParser._build_rule_based_result_from_pattern(self, intent, pattern, message_for_match, original_message)` - Build rule-based parsing result for one pattern match attempt.
  - [OK] `EnhancedCommandParser._calculate_confidence(self, intent, match, message)` - Calculate confidence score for a parsed command
  - [OK] `EnhancedCommandParser._clean_task_identifier(self, identifier)` - Strip filler words so 'the dentist task' looks up as 'dentist'.
  - [OK] `EnhancedCommandParser._extract_entities_from_ai_response(self, ai_response)` - Extract entities from AI response text
  - [OK] `EnhancedCommandParser._extract_entities_rule_based(self, intent, match, message)` - Extract entities using rule-based patterns
  - [OK] `EnhancedCommandParser._extract_help_entities_rule_based(self, intent, match, message, entities)` - Extract help and examples entities.
  - [OK] `EnhancedCommandParser._extract_history_analytics_entities_rule_based(self, intent, match, message, entities)` - Extract check-in history and analytics entities.
  - [OK] `EnhancedCommandParser._extract_intent_from_ai_response(self, ai_response)` - Extract intent from AI response text
  - [OK] `EnhancedCommandParser._extract_notebook_entities_rule_based(self, intent, match, message, entities)` - Extract notebook and list-related entities.
  - [OK] `EnhancedCommandParser._extract_phrase_settings_entities_rule_based(self, intent, match, message, entities)` - Extract entities for natural-language phrase preference commands.
  - [OK] `EnhancedCommandParser._extract_profile_entities_rule_based(self, intent, match, message, entities)` - Extract field and value for an update_profile command.
  - [OK] `EnhancedCommandParser._extract_schedule_entities_rule_based(self, intent, match, message, entities)` - Extract schedule-related entities and return whether intent was handled.
  - [OK] `EnhancedCommandParser._extract_task_entities(self, title)` - Extract task-related entities from a task title.
  - [OK] `EnhancedCommandParser._extract_task_entities_rule_based(self, intent, match, message, entities)` - Extract task-related entities and return whether intent was handled.
  - [OK] `EnhancedCommandParser._extract_task_name_from_context(self, message)` - Extract task name from natural language context
  - [OK] `EnhancedCommandParser._extract_update_entities(self, update_text)` - Extract update entities from update text
  - [OK] `EnhancedCommandParser._is_inline_note_capture(self, message)` - True when the message is a capture phrase such as 'jot down' or 'remember that'.
  - [OK] `EnhancedCommandParser._is_valid_intent(self, intent)` - Check if intent is supported by any handler
  - [OK] `EnhancedCommandParser._match_rule_based_intent(self, intent, message_for_match, original_message)` - Attempt matching all patterns for a specific intent.
  - [OK] `EnhancedCommandParser._parse_create_list_title_and_items(content)` - Split list-create text into title and item strings.
  - [OK] `EnhancedCommandParser._parse_key_value_format(self, response)` - Parse key-value format (ACTION: ..., TITLE: ..., etc.)
Returns (intent, entities) tuple
  - [OK] `EnhancedCommandParser._parse_tags_from_tag_text(tag_text)` - Parse #tags and space-separated tags from tag text.
  - [OK] `EnhancedCommandParser._parse_time_period(self, time_period)` - Parse a time period string (e.g. 'this week', 'last week', '3 days') into days and period_name.
  - [OK] `EnhancedCommandParser._parse_title_body_from_content(content)` - Split note/journal content into title and optional body.

Separator priority matches notebook help / phone UX:
1. newline (multi-line body)
2. `|` (documented in NOTEBOOK_HELP_TEXT)
3. `:` (existing shorthand)
  - [OK] `EnhancedCommandParser._rule_based_parse(self, message, user_id)` - Parse using rule-based patterns
  - [OK] `EnhancedCommandParser._short_note_title(self, text)` - Use the full capture as title when short; otherwise keep the first words.
  - [OK] `EnhancedCommandParser._strip_optional_pipe_prefix(text)` - Allow optional `|` after an entry ref (help shows `!append EntryRef | text`).
  - [OK] `EnhancedCommandParser.get_suggestions(self, partial_message)` - Get command suggestions based on partial input
  - [OK] `EnhancedCommandParser.parse(self, message, user_id)` - Parse a user message into a structured command.

Returns:
    ParsingResult with parsed command, confidence, and method used
- [OK] `ParsingResult` - Result of command parsing with confidence and method used

#### `communication/message_processing/command_registry.py`
**Functions:**
- [OK] `build_analytics_alias_commands()` - Return analytics command aliases mapped to canonical prompts.
- [OK] `build_base_command_definitions()` - Return channel-agnostic base commands.
- [OK] `build_command_definitions()` - Build complete command definitions with base commands and analytics aliases.
- [OK] `build_slash_command_map(command_definitions)` - Return dict like {'tasks': 'show my tasks', ...} for Discord registration.
- [OK] `command_definitions_as_dicts(command_definitions)` - Return canonical command definitions as dicts for channel registration.
- [OK] `get_mapped_message(self)` - Get the mapped message, defaulting to !{name} if not specified.
- [OK] `lookup_command_definition(command_definitions, cmd_name)` - Find a command definition by name.
**Classes:**
- [OK] `CommandDefinition` - Canonical command definition.

- name: The slash/bang command name without prefix (e.g. "tasks")
- mapped_message: The internal message text to feed the parser/handlers (e.g. "show my tasks")
    - Use None for "discoverability-only" commands (no mapping/translation)
- description: Human-facing help text
- is_flow: Whether this command should invoke a flow starter directly
  - [OK] `CommandDefinition.get_mapped_message(self)` - Get the mapped message, defaulting to !{name} if not specified.

#### `communication/message_processing/conversation_flow_manager.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `answer_active_checkin(self, user_id, message_text)` - Answer the open check-in. Return None when no check-in is active.
- [OK] `clear_all_states(self)` - Clear all user states - primarily for testing.
- [OK] `handle_contextual_question(self, user_id, message_text)` - Handle a single contextual question without entering a conversation flow.
Perfect for one-off questions that benefit from user context.
- [OK] `handle_inbound_message(self, user_id, message_text)` - Primary entry point. Takes user's message and returns a (reply_text, completed).

Now defaults to contextual chat for all messages unless user is in a specific flow
or uses a special command.
- [OK] `restart_checkin(self, user_id)` - Force restart a check-in flow, clearing any existing checkin state.
This should be used when user explicitly wants to start over.
- [OK] `start_analytics_flow(self, user_id)` - Start the analytics flow for a user.

Initiates the analytics display flow by routing the "show analytics" command
through the interaction manager. Returns the response message and completion status.

Args:
    user_id: The internal user ID to start the analytics flow for

Returns:
    tuple[str, bool]: Response message and completion status (always True for this flow)
- [OK] `start_checkin(self, user_id)` - Public method to start a check-in flow for a user.
This is the proper way to initiate check-ins from external modules.
- [OK] `start_messages_flow(self, user_id)` - Start the messages flow for a user.

Initiates the messages management flow by routing the "show messages" command
through the interaction manager. Returns the response message and completion status.

Args:
    user_id: The internal user ID to start the messages flow for

Returns:
    tuple[str, bool]: Response message and completion status (always True for this flow)
- [MISSING] `start_profile_flow(self, user_id)` - No description
- [MISSING] `start_schedule_flow(self, user_id)` - No description
- [OK] `start_tasks_flow(self, user_id)` - Starter for a future tasks multi-step flow (placeholder).
**Classes:**
- [MISSING] `ConversationManager` - No description
  - [OK] `ConversationManager.__init__(self)` - Special Python method
  - [OK] `ConversationManager.answer_active_checkin(self, user_id, message_text)` - Answer the open check-in. Return None when no check-in is active.
  - [OK] `ConversationManager.clear_all_states(self)` - Clear all user states - primarily for testing.
  - [OK] `ConversationManager.handle_contextual_question(self, user_id, message_text)` - Handle a single contextual question without entering a conversation flow.
Perfect for one-off questions that benefit from user context.
  - [OK] `ConversationManager.handle_inbound_message(self, user_id, message_text)` - Primary entry point. Takes user's message and returns a (reply_text, completed).

Now defaults to contextual chat for all messages unless user is in a specific flow
or uses a special command.
  - [OK] `ConversationManager.restart_checkin(self, user_id)` - Force restart a check-in flow, clearing any existing checkin state.
This should be used when user explicitly wants to start over.
  - [OK] `ConversationManager.start_analytics_flow(self, user_id)` - Start the analytics flow for a user.

Initiates the analytics display flow by routing the "show analytics" command
through the interaction manager. Returns the response message and completion status.

Args:
    user_id: The internal user ID to start the analytics flow for

Returns:
    tuple[str, bool]: Response message and completion status (always True for this flow)
  - [OK] `ConversationManager.start_checkin(self, user_id)` - Public method to start a check-in flow for a user.
This is the proper way to initiate check-ins from external modules.
  - [OK] `ConversationManager.start_messages_flow(self, user_id)` - Start the messages flow for a user.

Initiates the messages management flow by routing the "show messages" command
through the interaction manager. Returns the response message and completion status.

Args:
    user_id: The internal user ID to start the messages flow for

Returns:
    tuple[str, bool]: Response message and completion status (always True for this flow)
  - [MISSING] `ConversationManager.start_profile_flow(self, user_id)` - No description
  - [MISSING] `ConversationManager.start_schedule_flow(self, user_id)` - No description
  - [OK] `ConversationManager.start_tasks_flow(self, user_id)` - Starter for a future tasks multi-step flow (placeholder).

#### `communication/message_processing/email_reply_routing.py`
**Functions:**
- [OK] `build_task_reply_command(text, task_id)` - Map a short email reply onto the task it is answering.
- [OK] `route_checkin_reply(user_id, text)` - Answer the open check-in. Return None when that check-in is no longer active.
- [OK] `route_task_reply(user_id, text, task_id)` - Apply a reply to the task reminder it answers, without using another open flow.

#### `communication/message_processing/flow_message_dispatcher.py`
**Functions:**
- [OK] `_attach_flow_suggestions(response, user_id, reply_text, completed)` - Attach follow-up buttons for active multi-step flows.
- [OK] `dispatch_flow_message(user_id, message, command_parser)` - Handle message routing when user is in an active conversation flow.

Returns early response, rule_based_override for bypassed flow, or continue_parsing.
- [OK] `reattach_active_task_flow_suggestions(user_id, response)` - Keep due-date/priority/reminder buttons when a note/link command ran in-flow.
**Classes:**
- [OK] `FlowDispatchResult` - Result of flow dispatch for an in-flow user.

#### `communication/message_processing/flows/__init__.py`

#### `communication/message_processing/flows/checkin_flow.py`
**Functions:**
- [OK] `_checkin_command_unavailable(self, user_id, command)` - Explain a read-command failure without ending the active check-in.
- [OK] `_complete_checkin(self, user_id, user_state)` - Complete the check-in and provide personalized feedback
- [OK] `_generate_completion_message(self, user_id, data)` - Generate a personalized completion message based on responses
- [OK] `_get_next_question(self, user_id, user_state)` - Get the next question in the check-in flow
- [OK] `_get_personalized_welcome(self, user_id, question_count)` - Generate a personalized welcome message based on user history
- [OK] `_get_question_text(self, question_key, previous_data, user_id)` - Get appropriate question text based on question type and previous responses
- [OK] `_handle_checkin(self, user_id, user_state, message_text)` - Enhanced check-in flow with dynamic questions and better validation
- [OK] `_handle_command_during_checkin(self, user_id, message_text)` - Handle common commands while user is in a checkin flow
- [OK] `_select_checkin_questions_with_weighting(self, user_id, enabled_questions)` - Select check-in questions using weighted randomization with always/sometimes and min/max configuration.

Args:
    user_id: User ID
    enabled_questions: Dictionary of enabled questions from user preferences
        Each question can have:
        - 'enabled': bool (whether question is enabled)
        - 'always_include': bool (whether to always include this question)
        - 'sometimes_include': bool (whether to sometimes include this question)

Returns:
    List of question keys in selected order
- [OK] `_start_dynamic_checkin(self, user_id)` - Start a dynamic check-in flow based on user preferences with weighted question selection
- [OK] `_validate_response(self, question_key, response, user_id)` - Validate user response based on question type using dynamic manager
- [OK] `current_checkin_form(self, user_id)` - Expose the remaining selected questions without advancing the shared flow.
- [OK] `current_checkin_prompt(self, user_id)` - Return the open check-in question, or None when no check-in is active.
- [OK] `get_first_checkin_question_text(self, user_id)` - Public API: first weighted check-in question text for a user (no active flow).
- [OK] `submit_checkin_form(self, user_id, revision, answers)` - Validate every answer before updating state and using canonical completion.
**Classes:**
- [MISSING] `CheckinFlowMixin` - No description
  - [OK] `CheckinFlowMixin._checkin_command_unavailable(self, user_id, command)` - Explain a read-command failure without ending the active check-in.
  - [OK] `CheckinFlowMixin._complete_checkin(self, user_id, user_state)` - Complete the check-in and provide personalized feedback
  - [OK] `CheckinFlowMixin._generate_completion_message(self, user_id, data)` - Generate a personalized completion message based on responses
  - [OK] `CheckinFlowMixin._get_next_question(self, user_id, user_state)` - Get the next question in the check-in flow
  - [OK] `CheckinFlowMixin._get_personalized_welcome(self, user_id, question_count)` - Generate a personalized welcome message based on user history
  - [OK] `CheckinFlowMixin._get_question_text(self, question_key, previous_data, user_id)` - Get appropriate question text based on question type and previous responses
  - [OK] `CheckinFlowMixin._handle_checkin(self, user_id, user_state, message_text)` - Enhanced check-in flow with dynamic questions and better validation
  - [OK] `CheckinFlowMixin._handle_command_during_checkin(self, user_id, message_text)` - Handle common commands while user is in a checkin flow
  - [OK] `CheckinFlowMixin._select_checkin_questions_with_weighting(self, user_id, enabled_questions)` - Select check-in questions using weighted randomization with always/sometimes and min/max configuration.

Args:
    user_id: User ID
    enabled_questions: Dictionary of enabled questions from user preferences
        Each question can have:
        - 'enabled': bool (whether question is enabled)
        - 'always_include': bool (whether to always include this question)
        - 'sometimes_include': bool (whether to sometimes include this question)

Returns:
    List of question keys in selected order
  - [OK] `CheckinFlowMixin._start_dynamic_checkin(self, user_id)` - Start a dynamic check-in flow based on user preferences with weighted question selection
  - [OK] `CheckinFlowMixin._validate_response(self, question_key, response, user_id)` - Validate user response based on question type using dynamic manager
  - [OK] `CheckinFlowMixin.current_checkin_form(self, user_id)` - Expose the remaining selected questions without advancing the shared flow.
  - [OK] `CheckinFlowMixin.current_checkin_prompt(self, user_id)` - Return the open check-in question, or None when no check-in is active.
  - [OK] `CheckinFlowMixin.get_first_checkin_question_text(self, user_id)` - Public API: first weighted check-in question text for a user (no active flow).
  - [OK] `CheckinFlowMixin.submit_checkin_form(self, user_id, revision, answers)` - Validate every answer before updating state and using canonical completion.

#### `communication/message_processing/flows/flow_command_helpers.py`
**Functions:**
- [OK] `_checker(message_lower)` - Return whether this message is unrelated to the current flow step.
- [OK] `_entity_prefix_patterns(entity)` - Regex patterns for slash/bang and natural entity prefixes.
- [OK] `_expand_keyword_variants(base_words)` - Expand each base word into all prefix variants for flow keyword lists.
- [OK] `_natural_language_create_pattern(entities)` - Regex for natural-language commands that mention one of *entities*.
- [OK] `_prefix_variants(word)` - Return bare, bang-prefixed, and slash-prefixed forms of a control word.
- [OK] `build_unrelated_checker(current_focus, step)` - Return a closure that checks unrelated messages for a focus + step pair.
- [OK] `is_cancel_message(message_lower)` - Return True when the user wants to abandon creation (cancel/stop/quit/etc.).
- [OK] `is_delete_in_progress_message(message_lower)` - Return True when the user explicitly asked to delete the in-progress entity.
- [OK] `is_finish_list_message(message_lower)` - Return True when the user wants to end list item entry.
- [OK] `is_flow_expired(user_state)` - Return True when the flow has been idle longer than *timeout_minutes*.
- [OK] `is_journal_flow_step_back_message(message_lower)` - Step back one journal question; excludes undo-entry-creation phrases.
- [OK] `is_note_flow_step_back_message(message_lower)` - Step back one note question; excludes undo-note-creation phrases.
- [OK] `is_skip_all_message(message_lower)` - Return True when the user wants to finish with defaults for remaining steps.
- [OK] `is_skip_question_message(message_lower)` - Return True when the user wants to skip only the current question.
- [OK] `is_step_back_message(message_lower)` - Step back one question; excludes explicit undo-creation phrases.
- [OK] `is_task_flow_delete_in_progress_message(message_lower)` - Return True when the user asked to delete the in-progress task.
- [OK] `is_task_flow_step_back_message(message_lower)` - Step back one task question; excludes undo-task-creation phrases.
- [OK] `is_task_flow_undo_creation_message(message_lower)` - Return True for undo-task-creation or cancel phrases during task flow.
- [OK] `is_unrelated_flow_message(message_lower)` - Return True when *message_lower* looks like a context switch, not a step answer.

* ``FLOW_STEP_FREE_TEXT`` — only slash/bang commands and greetings are unrelated
  (journal/note body text may contain words like "create" or "new").
* Structured steps (date/time, priority, reminder) — also treat natural-language
  commands for other entities as unrelated; step answers stay in-flow.
- [OK] `message_matches_keyword(message_lower, keywords)` - Return True when *message_lower* equals or starts with a keyword phrase.
- [OK] `try_flow_control_command(message_lower, user_state, handlers)` - Handle universal flow control keywords before step-specific parsing.

Returns ``(reply, completed)`` when a control command matched, else ``None``.
**Classes:**
- [OK] `FlowControlHandlers` - Callbacks for shared multi-step flow control commands.

#### `communication/message_processing/flows/flow_constants.py`

#### `communication/message_processing/flows/flow_control_mixin.py`
**Functions:**
- [OK] `_build_flow_control_handlers(self)` - Factory for ``FlowControlHandlers`` used by entity-specific flows.
- [OK] `_clear_flow_silent(self, user_id)` - Clear flow without user-facing message (hand off to next handler).
- [OK] `_is_flow_expired(self, user_state)` - Delegate to shared idle-timeout check for this flow's timestamp key.
- [OK] `_logged_clear()` - Log unrelated-message flow clear then delegate to the flow handler.
- [OK] `_try_flow_control_command(self, user_id, user_state, message_lower, handlers)` - Run shared control-command handling with default silent clear on unrelated.
**Classes:**
- [OK] `FlowControlMixin` - Common timeout and control-command handling for entity creation flows.
  - [OK] `FlowControlMixin._build_flow_control_handlers(self)` - Factory for ``FlowControlHandlers`` used by entity-specific flows.
  - [OK] `FlowControlMixin._clear_flow_silent(self, user_id)` - Clear flow without user-facing message (hand off to next handler).
  - [OK] `FlowControlMixin._is_flow_expired(self, user_state)` - Delegate to shared idle-timeout check for this flow's timestamp key.
  - [OK] `FlowControlMixin._try_flow_control_command(self, user_id, user_state, message_lower, handlers)` - Run shared control-command handling with default silent clear on unrelated.

#### `communication/message_processing/flows/flow_state.py`
**Functions:**
- [OK] `_cache_expired_checkin_order(self, user_id, user_state)` - Cache the question order for a same-day restart after expiration.
- [OK] `_clear_flow_state(self, user_id, mark_completion)` - Clear user flow state and optionally mark completion timestamp.
- [OK] `_expire_inactive_checkins(self, user_id)` - Remove stale check-in flows that have been idle beyond the allowed window.
- [OK] `_get_cached_checkin_order(self, user_id)` - Return same-day cached question order if present and valid.
- [OK] `_get_task_flow_identifier(self, user_state)` - Get canonical task identifier from flow state.
- [OK] `_load_user_states(self)` - Load user states from disk with comprehensive logging
- [OK] `_mark_flow_completion(self, user_id)` - Record when a user flow completed to enforce post-flow cooldown.
- [OK] `_normalize_loaded_flow_task_identifiers(self)` - Move persisted legacy task key flow data to ``task_identifier`` and save once.
- [OK] `_save_user_states(self)` - Save user states to disk with comprehensive logging and error handling
- [OK] `clear_stuck_flows(self, user_id)` - Clear any stuck conversation flows for a user.
- [OK] `expire_checkin_flow_due_to_unrelated_outbound(self, user_id)` - Expire an active check-in flow when an unrelated outbound message is sent.
Safe no-op if no flow or different flow is active.
- [OK] `get_flow_block_reason(self, user_id, cooldown_minutes)` - Return active flow or cooldown block reason for scheduled sends.
- [OK] `has_active_flow(self, user_id)` - Return True when user currently has an active non-zero flow.
- [OK] `init_flow_state(self)` - Initialize flow state storage and load persisted user states.
- [OK] `is_within_post_flow_cooldown(self, user_id, cooldown_minutes)` - Return True if user is still within post-flow cooldown window.
**Classes:**
- [MISSING] `FlowStateMixin` - No description
  - [OK] `FlowStateMixin._cache_expired_checkin_order(self, user_id, user_state)` - Cache the question order for a same-day restart after expiration.
  - [OK] `FlowStateMixin._clear_flow_state(self, user_id, mark_completion)` - Clear user flow state and optionally mark completion timestamp.
  - [OK] `FlowStateMixin._expire_inactive_checkins(self, user_id)` - Remove stale check-in flows that have been idle beyond the allowed window.
  - [OK] `FlowStateMixin._get_cached_checkin_order(self, user_id)` - Return same-day cached question order if present and valid.
  - [OK] `FlowStateMixin._get_task_flow_identifier(self, user_state)` - Get canonical task identifier from flow state.
  - [OK] `FlowStateMixin._load_user_states(self)` - Load user states from disk with comprehensive logging
  - [OK] `FlowStateMixin._mark_flow_completion(self, user_id)` - Record when a user flow completed to enforce post-flow cooldown.
  - [OK] `FlowStateMixin._normalize_loaded_flow_task_identifiers(self)` - Move persisted legacy task key flow data to ``task_identifier`` and save once.
  - [OK] `FlowStateMixin._save_user_states(self)` - Save user states to disk with comprehensive logging and error handling
  - [OK] `FlowStateMixin.clear_stuck_flows(self, user_id)` - Clear any stuck conversation flows for a user.
  - [OK] `FlowStateMixin.expire_checkin_flow_due_to_unrelated_outbound(self, user_id)` - Expire an active check-in flow when an unrelated outbound message is sent.
Safe no-op if no flow or different flow is active.
  - [OK] `FlowStateMixin.get_flow_block_reason(self, user_id, cooldown_minutes)` - Return active flow or cooldown block reason for scheduled sends.
  - [OK] `FlowStateMixin.has_active_flow(self, user_id)` - Return True when user currently has an active non-zero flow.
  - [OK] `FlowStateMixin.init_flow_state(self)` - Initialize flow state storage and load persisted user states.
  - [OK] `FlowStateMixin.is_within_post_flow_cooldown(self, user_id, cooldown_minutes)` - Return True if user is still within post-flow cooldown window.

#### `communication/message_processing/flows/note_flow.py`
**Functions:**
- [OK] `_cancel_entry_edit(self, user_id, user_state)` - Abandon edit session without writing (entry already exists).
- [OK] `_cancel_journal_creation(self, user_id, user_state)` - Abandon journal entry creation without saving.
- [OK] `_cancel_list_creation(self, user_id, user_state)` - Abandon list creation without saving.
- [OK] `_cancel_note_creation(self, user_id, user_state)` - Abandon note creation without saving.
- [OK] `_entry_short_id(self, entry)` - Format a notebook entry short id for user-facing messages.
- [OK] `_finalize_journal_without_body(self, user_id, user_state)` - Save journal entry with title/tags only (Skip / timeout on body step).
- [OK] `_finalize_list_from_state(self, user_id, user_state)` - Persist collected list items and end the list flow.
- [OK] `_finalize_note_without_body(self, user_id, user_state)` - Save note with title/tags only (Skip / timeout on body step).
- [OK] `_handle_entry_edit_flow(self, user_id, user_state, message_text)` - Save the next message using the session's replace or append operation.
- [OK] `_handle_journal_body_flow(self, user_id, user_state, message_text)` - Handle continuation of journal body flow.
- [OK] `_handle_list_items_flow(self, user_id, user_state, message_text)` - Handle continuation of list items flow.
- [OK] `_handle_note_body_flow(self, user_id, user_state, message_text)` - Handle continuation of note body flow.
- [OK] `_journal_body_step_back(self, user_id, user_state)` - Body step is the only interactive step — back saves title only.
- [OK] `_list_items_step_back(self, user_id, user_state)` - Remove the last item batch and prompt for more or end list.
- [OK] `_note_body_step_back(self, user_id, user_state)` - Body step is the only interactive step — back saves title only.
- [OK] `_start_notebook_flow(self, user_id, flow, data, log_label)` - Persist a notebook conversation flow for the next inbound message.
- [OK] `get_note_body_flow_data(self, user_id)` - Return a copy of note-body flow data when that flow is active.
- [OK] `start_entry_edit_flow(self, user_id)` - Start a body edit session, preserving its operation across restarts.
- [OK] `start_journal_body_flow(self, user_id)` - Start a journal-body prompt flow. Called after a title-only create-journal command.
- [OK] `start_list_items_flow(self, user_id)` - Start a list-item collection flow. Called after a title-only create-list command.
- [OK] `start_note_body_flow(self, user_id)` - Start a note-body prompt flow. Called after a title-only create-note command.
**Classes:**
- [MISSING] `NoteFlowMixin` - No description
  - [OK] `NoteFlowMixin._cancel_entry_edit(self, user_id, user_state)` - Abandon edit session without writing (entry already exists).
  - [OK] `NoteFlowMixin._cancel_journal_creation(self, user_id, user_state)` - Abandon journal entry creation without saving.
  - [OK] `NoteFlowMixin._cancel_list_creation(self, user_id, user_state)` - Abandon list creation without saving.
  - [OK] `NoteFlowMixin._cancel_note_creation(self, user_id, user_state)` - Abandon note creation without saving.
  - [OK] `NoteFlowMixin._entry_short_id(self, entry)` - Format a notebook entry short id for user-facing messages.
  - [OK] `NoteFlowMixin._finalize_journal_without_body(self, user_id, user_state)` - Save journal entry with title/tags only (Skip / timeout on body step).
  - [OK] `NoteFlowMixin._finalize_list_from_state(self, user_id, user_state)` - Persist collected list items and end the list flow.
  - [OK] `NoteFlowMixin._finalize_note_without_body(self, user_id, user_state)` - Save note with title/tags only (Skip / timeout on body step).
  - [OK] `NoteFlowMixin._handle_entry_edit_flow(self, user_id, user_state, message_text)` - Save the next message using the session's replace or append operation.
  - [OK] `NoteFlowMixin._handle_journal_body_flow(self, user_id, user_state, message_text)` - Handle continuation of journal body flow.
  - [OK] `NoteFlowMixin._handle_list_items_flow(self, user_id, user_state, message_text)` - Handle continuation of list items flow.
  - [OK] `NoteFlowMixin._handle_note_body_flow(self, user_id, user_state, message_text)` - Handle continuation of note body flow.
  - [OK] `NoteFlowMixin._journal_body_step_back(self, user_id, user_state)` - Body step is the only interactive step — back saves title only.
  - [OK] `NoteFlowMixin._list_items_step_back(self, user_id, user_state)` - Remove the last item batch and prompt for more or end list.
  - [OK] `NoteFlowMixin._note_body_step_back(self, user_id, user_state)` - Body step is the only interactive step — back saves title only.
  - [OK] `NoteFlowMixin._start_notebook_flow(self, user_id, flow, data, log_label)` - Persist a notebook conversation flow for the next inbound message.
  - [OK] `NoteFlowMixin.get_note_body_flow_data(self, user_id)` - Return a copy of note-body flow data when that flow is active.
  - [OK] `NoteFlowMixin.start_entry_edit_flow(self, user_id)` - Start a body edit session, preserving its operation across restarts.
  - [OK] `NoteFlowMixin.start_journal_body_flow(self, user_id)` - Start a journal-body prompt flow. Called after a title-only create-journal command.
  - [OK] `NoteFlowMixin.start_list_items_flow(self, user_id)` - Start a list-item collection flow. Called after a title-only create-list command.
  - [OK] `NoteFlowMixin.start_note_body_flow(self, user_id)` - Start a note-body prompt flow. Called after a title-only create-note command.

#### `communication/message_processing/flows/task_flow.py`
**Functions:**
- [OK] `_build_day_based_reminder_period(self, due_datetime, start_val, end_val)` - Pick one day in the N..M days-before range with a daytime reminder window.
- [OK] `_build_future_reminder_period(self, due_datetime, start_delta, end_delta)` - Create reminder period dict when reminder window is in the future.
- [OK] `_build_reminder_deltas(self, unit, start_val, end_val)` - Return start/end timedeltas for a parsed reminder range.
- [OK] `_continue_after_task_priority(self, user_id, task_id, ask_reminders)` - Advance from optional priority setup to reminders when useful.
- [OK] `_generate_context_aware_reminder_suggestions(self, user_id, task_id)` - Generate reminder period suggestions based on task's due date/time.

Examples:
- Task due in 6 days (no time) -> "1 to 2 days before", "3 to 4 days before"
- Task due in 12 days at 10:00 AM -> "1 to 2 hours before", "1 to 2 days before", "3 to 5 days before"
- [OK] `_get_reminder_parse_patterns(self)` - Return ordered regex patterns for reminder phrase parsing.
- [OK] `_get_task_due_datetime_for_reminders(self, user_id, task_id)` - Resolve task due datetime for reminder calculations.
- [OK] `_handle_task_due_date_flow(self, user_id, user_state, message_text)` - Handle continuation of task due date/time flow.
- [OK] `_handle_task_priority_flow(self, user_id, user_state, message_text)` - Handle optional priority follow-up after task creation.
- [OK] `_handle_task_reminder_followup(self, user_id, user_state, message_text)` - Handle user's response to reminder period question after task creation.

Parses natural language responses like:
- "30 minutes to an hour before"
- "3 to 5 hours before"
- "1 to 2 days before"
- "No reminders needed" / "No" / "Skip"
- [OK] `_normalize_reminder_text(self, text)` - Normalize reminder text variants before regex matching.
- [OK] `_parse_date_time_from_text(self, text)` - Parse date and time from natural language text.

Date phrases use ``parse_relative_date`` (same policy as task create).
Time is parsed separately. Absolute dates still use ``parse_flexible_date_only``.

Returns: (date_str in YYYY-MM-DD format, time_str in HH:MM format or None)
- [OK] `_parse_reminder_periods_from_text(self, user_id, task_id, text)` - Parse reminder periods from natural language text.

Examples:
- "30 minutes to an hour before" -> reminder 30-60 min before due time
- "3 to 5 hours before" -> reminder 3-5 hours before due time
- "1 to 2 days before" -> one reminder on either 1 or 2 days before due date

Returns list of reminder period dicts with date, start_time, end_time.
- [OK] `_parse_reminder_range(self, match)` - Parse first and optional second numeric range from regex match.
- [OK] `_parse_time_from_text(self, text)` - Parse clock time with the same helper as create-task (noon / midnight included).
- [OK] `_restore_task_followup_flow(self, user_id, task_id, flow, extra_data, flow_history)` - Re-enter a prior task follow-up step after back/undo navigation.
- [OK] `_skip_due_date_question()` - Skip due date; go to priority or finish without reminders.
- [OK] `_skip_priority_question()` - Skip priority and continue to reminders or finish.
- [OK] `_skip_reminders()` - Skip reminder setup and finalize the task.
- [OK] `_start_task_followup_flow(self, user_id, task_id, flow, extra_data, log_label)` - Persist a task follow-up flow with shared task identifier state.
- [OK] `_strip_time_tokens_from_date_phrase(text)` - Remove clock tokens so the leftover phrase can go through parse_relative_date.
- [OK] `_task_flow_due_date_prompt(self)` - User-facing prompt for the due date/time follow-up step.
- [OK] `_task_flow_priority_prompt(self)` - User-facing prompt for the priority follow-up step.
- [OK] `_task_flow_skip_all(self, user_id)` - Finish task follow-up with defaults (Skip All / timeout).
- [OK] `_task_flow_step_back(self, user_id, user_state)` - Go back one task follow-up step using ``flow_history``.
- [OK] `_task_flow_undo_creation(self, user_id, user_state)` - Delete in-progress task and abandon follow-up (cancel / undo creation).
- [OK] `_try_task_flow_control_command(self, user_id, user_state, message_lower)` - Handle shared skip/undo/back/delete commands for task follow-up flows.
- [OK] `start_task_due_date_flow(self, user_id, task_id, ask_priority)` - Start a task due date/time flow.
Called by task handler after creating a task without a due date.
- [OK] `start_task_priority_flow(self, user_id, task_id, ask_reminders)` - Start a priority follow-up after task creation.
- [OK] `start_task_reminder_followup(self, user_id, task_id)` - Start a task reminder follow-up flow.
Called by task handler after creating a task with a due date.
**Classes:**
- [MISSING] `TaskFlowMixin` - No description
  - [OK] `TaskFlowMixin._build_day_based_reminder_period(self, due_datetime, start_val, end_val)` - Pick one day in the N..M days-before range with a daytime reminder window.
  - [OK] `TaskFlowMixin._build_future_reminder_period(self, due_datetime, start_delta, end_delta)` - Create reminder period dict when reminder window is in the future.
  - [OK] `TaskFlowMixin._build_reminder_deltas(self, unit, start_val, end_val)` - Return start/end timedeltas for a parsed reminder range.
  - [OK] `TaskFlowMixin._continue_after_task_priority(self, user_id, task_id, ask_reminders)` - Advance from optional priority setup to reminders when useful.
  - [OK] `TaskFlowMixin._generate_context_aware_reminder_suggestions(self, user_id, task_id)` - Generate reminder period suggestions based on task's due date/time.

Examples:
- Task due in 6 days (no time) -> "1 to 2 days before", "3 to 4 days before"
- Task due in 12 days at 10:00 AM -> "1 to 2 hours before", "1 to 2 days before", "3 to 5 days before"
  - [OK] `TaskFlowMixin._get_reminder_parse_patterns(self)` - Return ordered regex patterns for reminder phrase parsing.
  - [OK] `TaskFlowMixin._get_task_due_datetime_for_reminders(self, user_id, task_id)` - Resolve task due datetime for reminder calculations.
  - [OK] `TaskFlowMixin._handle_task_due_date_flow(self, user_id, user_state, message_text)` - Handle continuation of task due date/time flow.
  - [OK] `TaskFlowMixin._handle_task_priority_flow(self, user_id, user_state, message_text)` - Handle optional priority follow-up after task creation.
  - [OK] `TaskFlowMixin._handle_task_reminder_followup(self, user_id, user_state, message_text)` - Handle user's response to reminder period question after task creation.

Parses natural language responses like:
- "30 minutes to an hour before"
- "3 to 5 hours before"
- "1 to 2 days before"
- "No reminders needed" / "No" / "Skip"
  - [OK] `TaskFlowMixin._normalize_reminder_text(self, text)` - Normalize reminder text variants before regex matching.
  - [OK] `TaskFlowMixin._parse_date_time_from_text(self, text)` - Parse date and time from natural language text.

Date phrases use ``parse_relative_date`` (same policy as task create).
Time is parsed separately. Absolute dates still use ``parse_flexible_date_only``.

Returns: (date_str in YYYY-MM-DD format, time_str in HH:MM format or None)
  - [OK] `TaskFlowMixin._parse_reminder_periods_from_text(self, user_id, task_id, text)` - Parse reminder periods from natural language text.

Examples:
- "30 minutes to an hour before" -> reminder 30-60 min before due time
- "3 to 5 hours before" -> reminder 3-5 hours before due time
- "1 to 2 days before" -> one reminder on either 1 or 2 days before due date

Returns list of reminder period dicts with date, start_time, end_time.
  - [OK] `TaskFlowMixin._parse_reminder_range(self, match)` - Parse first and optional second numeric range from regex match.
  - [OK] `TaskFlowMixin._parse_time_from_text(self, text)` - Parse clock time with the same helper as create-task (noon / midnight included).
  - [OK] `TaskFlowMixin._restore_task_followup_flow(self, user_id, task_id, flow, extra_data, flow_history)` - Re-enter a prior task follow-up step after back/undo navigation.
  - [OK] `TaskFlowMixin._start_task_followup_flow(self, user_id, task_id, flow, extra_data, log_label)` - Persist a task follow-up flow with shared task identifier state.
  - [OK] `TaskFlowMixin._task_flow_due_date_prompt(self)` - User-facing prompt for the due date/time follow-up step.
  - [OK] `TaskFlowMixin._task_flow_priority_prompt(self)` - User-facing prompt for the priority follow-up step.
  - [OK] `TaskFlowMixin._task_flow_skip_all(self, user_id)` - Finish task follow-up with defaults (Skip All / timeout).
  - [OK] `TaskFlowMixin._task_flow_step_back(self, user_id, user_state)` - Go back one task follow-up step using ``flow_history``.
  - [OK] `TaskFlowMixin._task_flow_undo_creation(self, user_id, user_state)` - Delete in-progress task and abandon follow-up (cancel / undo creation).
  - [OK] `TaskFlowMixin._try_task_flow_control_command(self, user_id, user_state, message_lower)` - Handle shared skip/undo/back/delete commands for task follow-up flows.
  - [OK] `TaskFlowMixin.start_task_due_date_flow(self, user_id, task_id, ask_priority)` - Start a task due date/time flow.
Called by task handler after creating a task without a due date.
  - [OK] `TaskFlowMixin.start_task_priority_flow(self, user_id, task_id, ask_reminders)` - Start a priority follow-up after task creation.
  - [OK] `TaskFlowMixin.start_task_reminder_followup(self, user_id, task_id)` - Start a task reminder follow-up flow.
Called by task handler after creating a task with a due date.

#### `communication/message_processing/help_responses.py`
**Functions:**
- [OK] `get_commands_response(command_definitions)` - Return a concise, channel-agnostic commands list for quick discovery.
- [OK] `get_help_response(user_id, message)` - Get a help response when command parsing fails.

#### `communication/message_processing/intent_validation.py`
**Functions:**
- [OK] `canonicalize_intent_name(raw, known_intents)` - Normalize spaced or hyphenated ACTION names to live parser intent names.

``create task`` becomes ``create_task``. ``start check-in`` becomes
``start_checkin`` when that intent exists (hyphen compact-match).
- [OK] `is_valid_intent(intent, interaction_handlers)` - Return True if any handler can handle the given intent.

Args:
    intent: The intent string to validate.
    interaction_handlers: Mapping of handler name to handler instance;
        each value must have a can_handle(intent) method.

Returns:
    True if any handler's can_handle(intent) returns True, False otherwise.

#### `communication/message_processing/interaction_manager.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `_augment_suggestions(self, parsed_command, response)` - Add context-aware follow-up suggestions to an interaction response.
- [OK] `_get_commands_response(self)` - Return the channel-agnostic slash-command discovery list.
- [OK] `_get_help_response(self, user_id, message)` - Return contextual help text and parser suggestions.
- [MISSING] `_handle_contextual_chat(self, user_id, message, channel_type)` - No description
- [OK] `_handle_structured_command(self, user_id, parsing_result, channel_type)` - Delegate structured command handling to the shared dispatcher.
- [MISSING] `_is_valid_intent(self, intent)` - No description
- [OK] `_try_partial_structured_command(self, user_id, parsing_result, channel_type)` - Run rule-based command dispatch when planner failed but parse had usable intent.
- [OK] `get_available_commands(self, user_id)` - Return handler-keyed help, examples, and supported discovery intents.

``user_id`` is retained for the shared interface; discovery does not
execute commands or change user data. Errors return an empty mapping.
- [OK] `get_command_definitions(self)` - Return serializable command definitions for channel discovery.
- [OK] `get_interaction_manager()` - Lazily construct and reuse the process-wide parser/handler manager.
- [OK] `get_slash_command_map(self)` - Return canonical slash-name to command-text mappings without dispatch.
- [OK] `get_user_suggestions(self, user_id, context)` - Read contextual follow-up suggestions; return [] on failure.
- [OK] `handle_message(self, user_id, message, channel_type)` - Route one message for an internal MHM user and return an InteractionResponse.

Prefix commands and active flows run before command parsing; confident
commands dispatch to deterministic handlers. Optional chat/planning paths
retain their own AI policy checks and fallbacks. Handlers may persist
user changes or advance a pending flow; this method is not a preview.
It returns content for the channel adapter to deliver, rather than
sending the returned reply itself. Unexpected errors produce a completed
retry response; ``completed=False`` can indicate a pending interaction.
- [OK] `handle_user_message(user_id, message, channel_type)` - Route a linked user's message and mirror non-website exchanges to the inbox.

Returns the handler response for delivery by the caller; command handlers may
persist changes. Website calls skip mirroring to avoid a duplicate exchange.
Unexpected routing or mirroring errors return a completed retry response;
callers must not assume a failure response rolls back handler side effects.
- [OK] `slash_command_map(self)` - Backward-compatible property exposing the canonical slash command map.
**Classes:**
- [OK] `InteractionManager` - Main manager for handling user interactions across all channels.
  - [OK] `InteractionManager.__init__(self)` - Special Python method
  - [OK] `InteractionManager._augment_suggestions(self, parsed_command, response)` - Add context-aware follow-up suggestions to an interaction response.
  - [OK] `InteractionManager._get_commands_response(self)` - Return the channel-agnostic slash-command discovery list.
  - [OK] `InteractionManager._get_help_response(self, user_id, message)` - Return contextual help text and parser suggestions.
  - [MISSING] `InteractionManager._handle_contextual_chat(self, user_id, message, channel_type)` - No description
  - [OK] `InteractionManager._handle_structured_command(self, user_id, parsing_result, channel_type)` - Delegate structured command handling to the shared dispatcher.
  - [MISSING] `InteractionManager._is_valid_intent(self, intent)` - No description
  - [OK] `InteractionManager._try_partial_structured_command(self, user_id, parsing_result, channel_type)` - Run rule-based command dispatch when planner failed but parse had usable intent.
  - [OK] `InteractionManager.get_available_commands(self, user_id)` - Return handler-keyed help, examples, and supported discovery intents.

``user_id`` is retained for the shared interface; discovery does not
execute commands or change user data. Errors return an empty mapping.
  - [OK] `InteractionManager.get_command_definitions(self)` - Return serializable command definitions for channel discovery.
  - [OK] `InteractionManager.get_slash_command_map(self)` - Return canonical slash-name to command-text mappings without dispatch.
  - [OK] `InteractionManager.get_user_suggestions(self, user_id, context)` - Read contextual follow-up suggestions; return [] on failure.
  - [OK] `InteractionManager.handle_message(self, user_id, message, channel_type)` - Route one message for an internal MHM user and return an InteractionResponse.

Prefix commands and active flows run before command parsing; confident
commands dispatch to deterministic handlers. Optional chat/planning paths
retain their own AI policy checks and fallbacks. Handlers may persist
user changes or advance a pending flow; this method is not a preview.
It returns content for the channel adapter to deliver, rather than
sending the returned reply itself. Unexpected errors produce a completed
retry response; ``completed=False`` can indicate a pending interaction.
  - [OK] `InteractionManager.slash_command_map(self)` - Backward-compatible property exposing the canonical slash command map.

#### `communication/message_processing/message_route_classifier.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `_route_prefixed_command(self, message, prefix)` - Classify a slash or bang command with validation.
- [MISSING] `get_bang_command_map(self)` - No description
- [MISSING] `get_command_definitions(self)` - No description
- [MISSING] `get_command_mapping(self, command_name)` - No description
- [MISSING] `get_slash_command_map(self)` - No description
- [MISSING] `is_flow_command(self, command_name)` - No description
- [OK] `route_message(self, message)` - Classify a message and return routing metadata.
**Classes:**
- [OK] `MessageRouteClassifier` - Classify messages by slash/bang prefix using the canonical command registry.
  - [OK] `MessageRouteClassifier.__init__(self)` - Special Python method
  - [OK] `MessageRouteClassifier._route_prefixed_command(self, message, prefix)` - Classify a slash or bang command with validation.
  - [MISSING] `MessageRouteClassifier.get_bang_command_map(self)` - No description
  - [MISSING] `MessageRouteClassifier.get_command_definitions(self)` - No description
  - [MISSING] `MessageRouteClassifier.get_command_mapping(self, command_name)` - No description
  - [MISSING] `MessageRouteClassifier.get_slash_command_map(self)` - No description
  - [MISSING] `MessageRouteClassifier.is_flow_command(self, command_name)` - No description
  - [OK] `MessageRouteClassifier.route_message(self, message)` - Classify a message and return routing metadata.
- [OK] `MessageType` - Types of messages for routing classification.
- [OK] `RoutingResult` - Result of message route classification.

#### `communication/message_processing/parsing_shortcuts.py`
**Functions:**
- [OK] `_extract_update_task_entities(message)` - Extract task_identifier and field updates from an update-task message.
- [OK] `_get_task_management_handler()` - Lazy import to avoid circular imports with command handlers.
- [OK] `coerce_unknown_update_task(parsing_result, message)` - Coerce update_task when parser returned unknown but message clearly asks to update.
- [OK] `reinforce_update_task_parsing(parsing_result, message)` - Guard and augment update_task entities when confidence is high enough.
- [OK] `try_parsing_shortcuts(user_id, message, channel_type, handle_structured_command, augment_suggestions)` - Try shortcut paths that bypass the main parser.

#### `communication/message_processing/phone_reply_routing.py`
**Functions:**
- [OK] `route_phone_reply(state, text, user_id, number, channel)` - Resolve a single prompt or require an explicit target before a mutation.

#### `communication/message_processing/prefix_command_processor.py`
**Functions:**
- [MISSING] `_convert_mapped_command(message_stripped, cmd_name, cmd_def, prefix)` - No description
- [MISSING] `_process_prefixed_command(user_id, message_stripped, user_state, command_definitions, prefix)` - No description
- [MISSING] `_start_flow_command(user_id, cmd_name)` - No description
- [OK] `process_prefix_command(user_id, message_stripped, user_state, command_definitions)` - Process slash or bang prefixed commands.

Returns an early InteractionResponse or a converted message for continued parsing.
**Classes:**
- [OK] `PrefixCommandResult` - Result of prefix command processing.

#### `communication/message_processing/response_enhancer.py`
**Functions:**
- [OK] `_should_skip_ai_enhancement(intent)` - Return True when AI must not rewrite a deterministic command response.
- [OK] `enhance_response_with_ai(user_id, response, parsed_command)` - Enhance a structured response with AI contextual information.
- [OK] `generate_result_text(user_id, source, metadata)` - Send exactly one result prompt and retain the handler reply on failure.

#### `communication/message_processing/structured_command_dispatcher.py`
**Functions:**
- [OK] `dispatch_structured_command(user_id, parsing_result, channel_type)` - Handle a structured command using interaction handlers.

#### `communication/message_processing/task_phrase_parser.py`
**Functions:**
- [OK] `extract_recurrence_entities(title)` - Extract recurrence fields from natural task text.
- [OK] `extract_task_entities(title)` - Extract task-related entities from a task title.
- [OK] `extract_task_urls(title)` - Strip web links from a create-task title and return them separately.
- [OK] `normalize_task_title(title)` - Normalize whitespace and dangling connectors after entity extraction.
- [OK] `recurrence_unit_to_pattern(unit)` - Map a plural natural-language recurrence unit to a task recurrence pattern.
- [OK] `remove_task_phrase(title, phrase)` - Remove a parsed metadata phrase from a task title.

#### `communication/message_processing/user_suggestions.py`
**Functions:**
- [MISSING] `add_suggestion(text)` - No description
- [MISSING] `augment_suggestions(parsed_command, response)` - No description
- [OK] `get_user_suggestions(user_id, context)` - Get personalized suggestions for the user.

#### `communication/reminders/__init__.py`

#### `communication/reminders/checkin_prompt_dispatcher.py`
**Functions:**
- [OK] `__init__(self, communication_manager)` - Special Python method
- [OK] `handle_scheduled_checkin(self, user_id, messaging_service, recipient, message_id)` - Validate check-in feature settings and send the scheduled prompt when due.
- [OK] `send_checkin_prompt(self, user_id, messaging_service, recipient, message_id)` - Start the dynamic check-in flow and send its prompt through the channel.

The flow is kept only after the channel accepts the message. A failed
send clears it so a later attempt can send the same prompt.
- [OK] `should_send_checkin_prompt(self, user_id, checkin_prefs)` - Return True when the user's check-in settings allow an automatic prompt.
**Classes:**
- [OK] `CheckinPromptDispatcher` - Handles scheduled check-in prompt eligibility and delivery.
  - [OK] `CheckinPromptDispatcher.__init__(self, communication_manager)` - Special Python method
  - [OK] `CheckinPromptDispatcher.handle_scheduled_checkin(self, user_id, messaging_service, recipient, message_id)` - Validate check-in feature settings and send the scheduled prompt when due.
  - [OK] `CheckinPromptDispatcher.send_checkin_prompt(self, user_id, messaging_service, recipient, message_id)` - Start the dynamic check-in flow and send its prompt through the channel.

The flow is kept only after the channel accepts the message. A failed
send clears it so a later attempt can send the same prompt.
  - [OK] `CheckinPromptDispatcher.should_send_checkin_prompt(self, user_id, checkin_prefs)` - Return True when the user's check-in settings allow an automatic prompt.

#### `communication/reminders/reminder_dispatcher.py`
**Functions:**
- [OK] `__init__(self, communication_manager)` - Special Python method
- [OK] `create_task_reminder_message(self, task, focus_step)` - Create a formatted task reminder message.
- [OK] `create_task_reminder_view(self, user_id, task_identifier, task, messaging_service, task_title)` - Create a channel-specific interactive reminder view when supported.
- [OK] `handle_task_reminder(self, user_id, task_identifier, message_id)` - Send a reminder for a task and return the standard send contract.

``task_identifier`` matches the task record's canonical ``id`` or another
value ``get_task_by_id`` accepts.
**Classes:**
- [OK] `TaskReminderDispatcher` - Loads task reminder context, formats the reminder, and sends it.
  - [OK] `TaskReminderDispatcher.__init__(self, communication_manager)` - Special Python method
  - [OK] `TaskReminderDispatcher.create_task_reminder_message(self, task, focus_step)` - Create a formatted task reminder message.
  - [OK] `TaskReminderDispatcher.create_task_reminder_view(self, user_id, task_identifier, task, messaging_service, task_title)` - Create a channel-specific interactive reminder view when supported.
  - [OK] `TaskReminderDispatcher.handle_task_reminder(self, user_id, task_identifier, message_id)` - Send a reminder for a task and return the standard send contract.

``task_identifier`` matches the task record's canonical ``id`` or another
value ``get_task_by_id`` accepts.

### `core/` - Core System Modules

#### `core/__init__.py`
**Functions:**
- [OK] `__getattr__(name)` - Lazy import handler for package-level facade exports.

#### `core/admin_account_provisioning.py`
**Functions:**
- [OK] `build_features_dict(features_enabled)` - Build features dictionary in the account.json format.
- [OK] `build_user_preferences_from_account_data(account_data)` - Build the user_preferences dict passed to create_user_files.
- [OK] `determine_chat_id(channel_type, email, phone, discord_user_id)` - Determine chat_id based on channel type.
- [OK] `provision_admin_account(account_data)` - Create a full admin-provisioned user account from collected dialog data.

Returns the new user_id on success, or None on failure.
- [OK] `schedule_new_user_if_available(user_id)` - Register the new user with the scheduler when the service is running.
- [OK] `setup_task_tags_for_new_user(user_id, account_data)` - Set up custom or default task tags when task management is enabled.
- [OK] `update_user_index_with_retry(user_id, max_retries)` - Update user index with retries to handle parallel test race conditions.
- [OK] `wait_for_user_files_ready(user_id, max_wait_attempts)` - Wait until account.json and preferences.json are readable with expected data.

#### `core/ai_usage_configuration.py`
**Functions:**
- [OK] `read_ai_usage_override(base_dir)` - Read an admin override, return None for environment defaults, or fail closed.

#### `core/ai_usage_settings.py`
**Functions:**
- [OK] `environment_ai_usage_settings()` - Return the operational environment defaults without changing them.
- [OK] `read_ai_usage_settings()` - Read one fresh policy snapshot; unreadable saved controls disable AI.

Atomic shared storage makes subsequent calls in separate desktop/service
processes observe saved changes without restarting or mutating environment.
- [OK] `save_ai_usage_settings(mode, disabled_features)` - Validate and atomically persist installation-wide administrator choices.

#### `core/auto_cleanup.py`
**Functions:**
- [OK] `_calculate_cache_size__calculate_pyc_files_size(pyc_files)` - Calculate total size of standalone .pyc files.
- [OK] `_calculate_cache_size__calculate_pycache_directories_size(pycache_dirs)` - Calculate total size of __pycache__ directories.
- [OK] `_get_cleanup_status__build_status_response(last_date, days_since, next_cleanup)` - Build the final status response dictionary.
- [OK] `_get_cleanup_status__calculate_days_since_cleanup(last_cleanup_timestamp)` - Calculate days since last cleanup.
- [OK] `_get_cleanup_status__format_next_cleanup_date(last_date)` - Format the next cleanup date or return 'Overdue'.
- [OK] `_get_cleanup_status__get_invalid_tracker_status()` - Get status when cleanup tracker exists but contains an invalid timestamp.
- [OK] `_get_cleanup_status__get_never_cleaned_status()` - Get status when cleanup has never been performed.
- [OK] `_perform_cleanup__discover_cache_files(root_path)` - Discover all cache files and directories in the given root path.
- [OK] `_perform_cleanup__log_completion_results(removed_dirs, removed_files, total_size)` - Log the final cleanup results and statistics.
- [OK] `_perform_cleanup__log_discovery_results(pycache_dirs, pyc_files)` - Calculate total size and log discovery results.
- [OK] `_perform_cleanup__remove_cache_directories(pycache_dirs)` - Remove all __pycache__ directories.
- [OK] `_perform_cleanup__remove_cache_files(pycache_dirs, pyc_files)` - Remove all discovered cache directories and files.
- [OK] `_perform_cleanup__remove_cache_files_list(pyc_files)` - Remove all standalone .pyc files.
- [OK] `archive_old_messages_for_all_users()` - Archive old messages for all users during monthly cleanup.
This runs alongside the cache cleanup to maintain message file sizes.
- [OK] `auto_cleanup_if_needed(root_path, interval_days)` - Main function to check if cleanup is needed and perform it if so.
Returns True if cleanup was performed, False if not needed.
- [OK] `calculate_cache_size(pycache_dirs, pyc_files)` - Calculate total size of cache files.
- [OK] `cleanup_data_directory()` - Clean up old files in the data directory (backups, requests, archives).
This can be called independently of the full auto_cleanup cycle.
Returns True if cleanup was performed, False otherwise.
- [OK] `cleanup_old_backup_files()` - Clean up old backup files from data/backups directory.

Uses the shared BackupManager retention policy (age cutoff plus separate
weekly and non-weekly keep limits).
- [OK] `cleanup_old_message_archives()` - Clean up old message archive files from user directories.
Removes archive files older than 90 days (archives are already compressed).
- [OK] `cleanup_old_request_files()` - Clean up old request files from data/requests directory.
Removes request files older than 7 days.
- [OK] `cleanup_tests_data_directory()` - Clean up temporary files and directories in tests/data/ directory.
Removes tmp_* directories, test JSON files, and other test artifacts.
This is separate from production data cleanup.
- [OK] `find_pyc_files(root_path)` - Find all .pyc files recursively.
- [OK] `find_pycache_dirs(root_path)` - Find all __pycache__ directories recursively.
- [OK] `get_cleanup_status()` - Get information about the cleanup status.
- [OK] `get_last_cleanup_timestamp()` - Get the timestamp of the last cleanup from tracker file.
- [OK] `perform_cleanup(root_path)` - Perform the actual cleanup of cache files.
- [OK] `should_run_cleanup(interval_days)` - Check if cleanup should run based on last cleanup time.
- [OK] `update_cleanup_timestamp()` - Update the cleanup tracker file with current timestamp.

#### `core/billing.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `_get(self, path)` - Read one Stripe object through the authenticated API boundary.
- [MISSING] `_post(self, path, fields)` - No description
- [OK] `account_billing_summary(account)` - Build the non-sensitive billing view returned to the signed-in website.
- [OK] `billing_status(account)` - Return a safe local status; accounts without one retain complimentary access.
- [OK] `checkout_configured(self, plan)` - Return whether Checkout has both required Stripe identifiers.
- [OK] `create_checkout_session(self)` - Create one hosted monthly-subscription Checkout Session.
- [OK] `create_portal_session(self)` - Create a short-lived Stripe Customer Portal session.
- [OK] `from_config(cls)` - Build a Stripe client from the configured secret values.
- [OK] `has_service_access(account)` - Whether automated MHM deliveries are currently entitled to run.
- [OK] `local_status_for_stripe(status)` - Map Stripe's richer subscription lifecycle to MHM's access states.
- [OK] `new_account_billing(created_at)` - Return the explicit 30-day billing state for a new account.
- [OK] `retrieve_subscription(self, subscription_id)` - Return Stripe's current Subscription state for entitlement reconciliation.
- [OK] `subscription_price_plan(subscription)` - Grant a tier only from the reconciled subscription's configured Stripe price.
- [OK] `test_mode(self)` - Expose mode without exposing the Stripe secret.
- [OK] `verify_webhook(self, payload, signature_header)` - Verify Stripe's signed raw body and return its snapshot event.
**Classes:**
- [OK] `StripeAPIError` - Raised when Stripe cannot create a hosted billing session.
- [OK] `StripeBillingClient` - Minimal async client for Stripe-hosted Checkout, Portal, and webhooks.
  - [OK] `StripeBillingClient.__init__(self)` - Special Python method
  - [OK] `StripeBillingClient._get(self, path)` - Read one Stripe object through the authenticated API boundary.
  - [MISSING] `StripeBillingClient._post(self, path, fields)` - No description
  - [OK] `StripeBillingClient.checkout_configured(self, plan)` - Return whether Checkout has both required Stripe identifiers.
  - [OK] `StripeBillingClient.create_checkout_session(self)` - Create one hosted monthly-subscription Checkout Session.
  - [OK] `StripeBillingClient.create_portal_session(self)` - Create a short-lived Stripe Customer Portal session.
  - [OK] `StripeBillingClient.from_config(cls)` - Build a Stripe client from the configured secret values.
  - [OK] `StripeBillingClient.retrieve_subscription(self, subscription_id)` - Return Stripe's current Subscription state for entitlement reconciliation.
  - [OK] `StripeBillingClient.test_mode(self)` - Expose mode without exposing the Stripe secret.
  - [OK] `StripeBillingClient.verify_webhook(self, payload, signature_header)` - Verify Stripe's signed raw body and return its snapshot event.
- [OK] `StripeWebhookError` - Raised when a webhook payload is invalid or unauthenticated.

#### `core/billing_notices.py`
**Functions:**
- [OK] `pending_billing_notice(account)` - Return the next unsent billing notice identity and customer-facing text.
- [OK] `process_billing_notices(delivery)` - Deliver and persist each account's next one-time billing notice.

#### `core/channel_access.py`
**Functions:**
- [OK] `channel_allowed(account, channel)` - Apply plan rules using the trusted account lookup ID for owner SMS.
- [OK] `delivery_channel_allowed(user_id, channel)` - Apply account rules to both synchronous and asynchronous send entry points.

#### `core/chat_interactions_document.py`
**Functions:**
- [OK] `build_chat_interactions_document(interactions)` - Wrap interaction rows in the v2 chat-interactions envelope.

#### `core/config.py`
**Functions:**
- [OK] `__init__(self, message, missing_configs, warnings)` - Initialize the object.
- [OK] `_normalize_path(value)` - Normalize path strings from environment to avoid Windows escape issues.
- Removes CR/LF control chars
- Strips surrounding quotes
- Normalizes separators to OS-specific
- [OK] `_resolve_openai_api_key()` - Prefer the local project key over stale keys inherited from desktop apps.

An explicitly empty local key disables the inherited credential. Deployments
without a local key continue to use the process environment.
- [OK] `ensure_user_directory(user_id)` - Ensure user directory exists if using subdirectories.
- [OK] `get_available_channels()` - Get list of available communication channels based on configuration.

Returns:
    List[str]: List of available channel names that can be used with ChannelFactory
- [OK] `get_backups_dir()` - Get the backups directory, redirected under tests when MHM_TESTING=1.
Returns tests/data/backups if testing, otherwise BASE_DATA_DIR/backups.
- [OK] `get_channel_class_mapping()` - Get mapping of channel names to their class names for dynamic imports.

Returns:
    Dict[str, str]: Mapping of channel name to fully qualified class name
- [OK] `get_google_health_oauth_scopes()` - Return normalized full-scope URLs for OAuth.
- [OK] `get_user_data_dir(user_id)` - Get the data directory for a specific user.
- [OK] `get_user_file_path(user_id, file_type)` - Get the file path for a specific user file type.
- [OK] `is_google_health_enabled()` - Return whether Google Health integration is enabled (reads env at call time).
- [OK] `parse_google_health_sync_times()` - Parse comma-separated HH:MM sync schedule times.
- [OK] `print_configuration_report()` - Print a detailed configuration report to the console.
- [OK] `validate_ai_configuration()` - Validate AI-related configuration settings.
- [OK] `validate_all_configuration()` - Comprehensive configuration validation that checks all aspects of the configuration.

Returns:
    Dict containing validation results with the following structure:
    {
        'valid': bool,
        'errors': List[str],
        'warnings': List[str],
        'available_channels': List[str],
        'summary': str
    }
- [OK] `validate_and_raise_if_invalid()` - Validate configuration and raise ConfigValidationError if invalid.

Note: This function intentionally does not use @handle_errors decorator
because it is designed to raise ConfigValidationError exceptions, which
should propagate to the caller for proper error handling.

Returns:
    List of available communication channels if validation passes.

Raises:
    ConfigValidationError: If configuration is invalid with detailed error information.
- [OK] `validate_communication_channels()` - Validate communication channel configurations.
- [OK] `validate_core_paths()` - Validate that all core paths are accessible and can be created if needed.
- [OK] `validate_environment_variables()` - Check for common environment variable issues.
- [OK] `validate_file_organization_settings()` - Validate file organization settings.
- [OK] `validate_google_health_configuration()` - Validate Google Health integration settings.
- [OK] `validate_logging_configuration()` - Validate logging configuration.
- [OK] `validate_scheduler_configuration()` - Validate scheduler configuration.
**Classes:**
- [OK] `ConfigValidationError` - Custom exception for configuration validation errors with detailed information.
  - [OK] `ConfigValidationError.__init__(self, message, missing_configs, warnings)` - Initialize the object.

#### `core/delivery.py`
**Functions:**
- [OK] `get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve the channel recipient for a user.
- [OK] `handle_message_sending(self, user_id, category, is_scheduled_trigger, allow_deferral, skip_ai_cache, message_id)` - Send a scheduled or manual category message.
- [OK] `handle_task_reminder(self, user_id, task_identifier, message_id)` - Send a task reminder.
- [OK] `matches_request(self, user_id, category)` - Return True when this result belongs to a request identity.
- [OK] `send_account_notice(self, user_id, message)` - Send a billing or account lifecycle notice through the user's channel.
- [OK] `send_checkin_prompt(self, user_id, messaging_service, recipient)` - Send a check-in prompt for a user.
**Classes:**
- [OK] `MessageSendOutcome` - Result shape returned by delivery sends.
  - [OK] `MessageSendOutcome.matches_request(self, user_id, category)` - Return True when this result belongs to a request identity.
- [OK] `SchedulerDeliveryPort` - Delivery operations the scheduler needs.
  - [OK] `SchedulerDeliveryPort.handle_message_sending(self, user_id, category, is_scheduled_trigger, allow_deferral, skip_ai_cache, message_id)` - Send a scheduled or manual category message.
  - [OK] `SchedulerDeliveryPort.handle_task_reminder(self, user_id, task_identifier, message_id)` - Send a task reminder.
  - [OK] `SchedulerDeliveryPort.send_account_notice(self, user_id, message)` - Send a billing or account lifecycle notice through the user's channel.
- [OK] `ServiceRequestDeliveryPort` - Delivery operations needed by file-flag service requests.
  - [OK] `ServiceRequestDeliveryPort.get_recipient_for_service(self, user_id, messaging_service, preferences)` - Resolve the channel recipient for a user.
  - [OK] `ServiceRequestDeliveryPort.send_checkin_prompt(self, user_id, messaging_service, recipient)` - Send a check-in prompt for a user.

#### `core/error_handling.py`
**Functions:**
- [OK] `__enter__(self)` - Enter the context manager for safe file operations.

Returns:
    self: The SafeFileContext instance
- [OK] `__exit__(self, _exc_type, exc_val, _exc_tb)` - Exit the context manager and handle any exceptions.

Args:
    _exc_type: Type of exception if any occurred (unused; required by protocol)
    exc_val: Exception value if any occurred
    _exc_tb: Exception traceback if any occurred (unused; required by protocol)
- [OK] `__init__(self, message, details, recoverable)` - Initialize a new MHM error.

Args:
    message: Human-readable error message
    details: Optional dictionary with additional error details
    recoverable: Whether this error can be recovered from
- [OK] `__init__(self, name, description)` - Initialize an error recovery strategy.

Args:
    name: The name of the recovery strategy
    description: A description of what this strategy does
- [OK] `__init__(self)` - Initialize the FileNotFoundRecovery strategy.
- [OK] `__init__(self)` - Initialize the JSONDecodeRecovery strategy.
- [OK] `__init__(self)` - Initialize the NetworkRecovery strategy.
- [OK] `__init__(self)` - Initialize the ConfigurationRecovery strategy.
- [OK] `__init__(self)` - Initialize the ErrorHandler with default recovery strategies.

Sets up recovery strategies for common error types like missing files and corrupted JSON.
- [OK] `__init__(self, file_path, operation, user_id, category)` - Initialize the safe file context.

Args:
    file_path: Path to the file being operated on
    operation: Description of the operation being performed
    user_id: ID of the user performing the operation
    category: Category of the operation
- [OK] `_default_new_checkins_file_payload()` - Empty v2 envelope when recovery creates ``checkins.json``.
``schema_version`` must stay aligned with ``storage.user_data_v2_base.SCHEMA_VERSION``.
- [OK] `_get_user_friendly_message(self, error, context)` - Convert technical error to user-friendly message.
- [OK] `_log_error(self, error, context)` - Log error with context as a single structured ERROR line.
- [OK] `_recovery_default_document_for_path(file_path, context)` - Default on-disk shape for user JSON files when recovery recreates them.

Shared by file-not-found and JSON-decode recovery so defaults stay aligned.
- [OK] `_show_user_error(self, error, context, custom_message)` - Show user-friendly error message.
- [MISSING] `async_wrapper()` - No description
- [OK] `can_handle(self, error)` - Check if this strategy can handle the given error.
- [OK] `can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle FileNotFoundError or file operation errors containing "not found"
- [OK] `can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle JSON decode errors or JSON-related file operation errors
- [OK] `can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle network-related errors
- [OK] `can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle configuration-related errors
- [OK] `decorator(func)` - Wrap func so errors are handled, using an async wrapper for coroutines.
- [OK] `handle_ai_error(error, operation, user_id)` - Convenience function for handling AI-related errors.
- [OK] `handle_communication_error(error, channel, operation, user_id)` - Convenience function for handling communication errors.
- [OK] `handle_configuration_error(error, setting, operation)` - Convenience function for handling configuration errors.
- [OK] `handle_error(self, error, context, operation, user_friendly)` - Handle an error with recovery strategies and logging.

Args:
    error: The exception that occurred
    context: Additional context about the error
    operation: Description of the operation that failed
    user_friendly: Whether to show user-friendly error messages

Returns:
    True if error was recovered from, False otherwise
- [OK] `handle_errors(operation, context, user_friendly, default_return, re_raise, retry_after_recovery)` - Decorator to automatically handle errors in functions.

Args:
    operation: Description of the operation (defaults to function name)
    context: Additional context to pass to error handler
    user_friendly: Whether to show user-friendly error messages
    default_return: Value to return if error occurs and can't be recovered
    re_raise: If True, log/handle the error then re-raise instead of returning default_return
    retry_after_recovery: Re-run the wrapped function once after successful
        recovery. This must be explicitly enabled because repeating a side
        effect can duplicate messages, writes, or external requests.
- [OK] `handle_file_error(error, file_path, operation, user_id, category)` - Convenience function for handling file-related errors.
- [OK] `handle_network_error(error, operation, user_id)` - Convenience function for handling network errors.
- [OK] `handle_validation_error(error, field, operation, user_id)` - Convenience function for handling validation errors.
- [OK] `recover(self, error, context)` - Attempt to recover from the error. Returns True if successful.
- [OK] `recover(self, error, context)` - Attempt to recover from the error by creating missing files with default data.

Args:
    error: The exception that occurred
    context: Additional context containing file_path and other relevant information

Returns:
    True if recovery was successful, False otherwise
- [OK] `recover(self, error, context)` - Attempt to recover from the error by recreating corrupted JSON files.

Args:
    error: The exception that occurred
    context: Additional context containing file_path and other relevant information

Returns:
    True if recovery was successful, False otherwise
- [OK] `recover(self, error, context)` - Attempt to recover from network errors by waiting and retrying.

Args:
    error: The exception that occurred
    context: Additional context containing operation details

Returns:
    True if recovery was successful, False otherwise
- [OK] `recover(self, error, context)` - Attempt to recover from configuration errors by using default values.

Args:
    error: The exception that occurred
    context: Additional context containing configuration details

Returns:
    True if recovery was successful, False otherwise
- [OK] `safe_file_operation(file_path, operation, user_id, category)` - Context manager for safe file operations with automatic error handling.

Usage:
    with safe_file_operation("path/to/file.json", "loading user data", user_id="123"):
        # file operations here
- [MISSING] `wrapper()` - No description
**Classes:**
- [OK] `AIError` - Raised when AI operations fail.
- [OK] `CommunicationError` - Raised when communication channels fail.
- [OK] `ConfigurationError` - Raised when configuration is invalid or missing.
- [OK] `ConfigurationRecovery` - Recovery strategy for configuration-related errors.
  - [OK] `ConfigurationRecovery.__init__(self)` - Initialize the ConfigurationRecovery strategy.
  - [OK] `ConfigurationRecovery.can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle configuration-related errors
  - [OK] `ConfigurationRecovery.recover(self, error, context)` - Attempt to recover from configuration errors by using default values.

Args:
    error: The exception that occurred
    context: Additional context containing configuration details

Returns:
    True if recovery was successful, False otherwise
- [OK] `DataError` - Raised when there are issues with data files or data integrity.
- [OK] `ErrorHandler` - Centralized error handler for MHM.
  - [OK] `ErrorHandler.__init__(self)` - Initialize the ErrorHandler with default recovery strategies.

Sets up recovery strategies for common error types like missing files and corrupted JSON.
  - [OK] `ErrorHandler._get_user_friendly_message(self, error, context)` - Convert technical error to user-friendly message.
  - [OK] `ErrorHandler._log_error(self, error, context)` - Log error with context as a single structured ERROR line.
  - [OK] `ErrorHandler._show_user_error(self, error, context, custom_message)` - Show user-friendly error message.
  - [OK] `ErrorHandler.handle_error(self, error, context, operation, user_friendly)` - Handle an error with recovery strategies and logging.

Args:
    error: The exception that occurred
    context: Additional context about the error
    operation: Description of the operation that failed
    user_friendly: Whether to show user-friendly error messages

Returns:
    True if error was recovered from, False otherwise
- [OK] `ErrorRecoveryStrategy` - Base class for error recovery strategies.
  - [OK] `ErrorRecoveryStrategy.__init__(self, name, description)` - Initialize an error recovery strategy.

Args:
    name: The name of the recovery strategy
    description: A description of what this strategy does
  - [OK] `ErrorRecoveryStrategy.can_handle(self, error)` - Check if this strategy can handle the given error.
  - [OK] `ErrorRecoveryStrategy.recover(self, error, context)` - Attempt to recover from the error. Returns True if successful.
- [OK] `FileNotFoundRecovery` - Recovery strategy for missing files.
  - [OK] `FileNotFoundRecovery.__init__(self)` - Initialize the FileNotFoundRecovery strategy.
  - [OK] `FileNotFoundRecovery.can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle FileNotFoundError or file operation errors containing "not found"
  - [OK] `FileNotFoundRecovery.recover(self, error, context)` - Attempt to recover from the error by creating missing files with default data.

Args:
    error: The exception that occurred
    context: Additional context containing file_path and other relevant information

Returns:
    True if recovery was successful, False otherwise
- [OK] `FileOperationError` - Raised when file operations fail.
- [OK] `JSONDecodeRecovery` - Recovery strategy for corrupted JSON files.
  - [OK] `JSONDecodeRecovery.__init__(self)` - Initialize the JSONDecodeRecovery strategy.
  - [OK] `JSONDecodeRecovery.can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle JSON decode errors or JSON-related file operation errors
  - [OK] `JSONDecodeRecovery.recover(self, error, context)` - Attempt to recover from the error by recreating corrupted JSON files.

Args:
    error: The exception that occurred
    context: Additional context containing file_path and other relevant information

Returns:
    True if recovery was successful, False otherwise
- [OK] `MHMError` - Base exception for all MHM-specific errors.
  - [OK] `MHMError.__init__(self, message, details, recoverable)` - Initialize a new MHM error.

Args:
    message: Human-readable error message
    details: Optional dictionary with additional error details
    recoverable: Whether this error can be recovered from
- [OK] `NetworkRecovery` - Recovery strategy for network-related errors.
  - [OK] `NetworkRecovery.__init__(self)` - Initialize the NetworkRecovery strategy.
  - [OK] `NetworkRecovery.can_handle(self, error)` - Check if this strategy can handle the given error.

Args:
    error: The exception to check

Returns:
    True if this strategy can handle network-related errors
  - [OK] `NetworkRecovery.recover(self, error, context)` - Attempt to recover from network errors by waiting and retrying.

Args:
    error: The exception that occurred
    context: Additional context containing operation details

Returns:
    True if recovery was successful, False otherwise
- [OK] `RecoveryError` - Raised when error recovery fails.
- [OK] `SafeFileContext` - Context manager for safe file operations.
  - [OK] `SafeFileContext.__enter__(self)` - Enter the context manager for safe file operations.

Returns:
    self: The SafeFileContext instance
  - [OK] `SafeFileContext.__exit__(self, _exc_type, exc_val, _exc_tb)` - Exit the context manager and handle any exceptions.

Args:
    _exc_type: Type of exception if any occurred (unused; required by protocol)
    exc_val: Exception value if any occurred
    _exc_tb: Exception traceback if any occurred (unused; required by protocol)
  - [OK] `SafeFileContext.__init__(self, file_path, operation, user_id, category)` - Initialize the safe file context.

Args:
    file_path: Path to the file being operated on
    operation: Description of the operation being performed
    user_id: ID of the user performing the operation
    category: Category of the operation
- [OK] `SchedulerError` - Raised when scheduler operations fail.
- [OK] `UserInterfaceError` - Raised when UI operations fail.
- [OK] `ValidationError` - Raised when data validation fails.

#### `core/file_auditor.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [MISSING] `_classify_path(path)` - No description
- [OK] `_decorator(func)` - Return the wrapped function unchanged in fallback mode.
- [OK] `_get_audit_directories(self)` - Get configurable audit directories from environment or use defaults.
- [MISSING] `_split_env_list(value)` - No description
- [OK] `critical(self)` - No-op critical logging for fallback logger.
- [OK] `debug(self)` - No-op debug logging for fallback logger.
- [OK] `error(self)` - No-op error logging for fallback logger.
- [OK] `handle_errors()` - Create a fallback no-op decorator when error handling imports are unavailable.
- [OK] `info(self)` - No-op info logging for fallback logger.
- [OK] `record_created(path, reason, extra)` - Programmatically record a file creation event.

Safe to call even if auditor disabled. Includes optional stack if FILE_AUDIT_STACK=1.
- [OK] `start(self)` - Start the file auditor (no-op for now).
- [MISSING] `start_auditor()` - No description
- [OK] `stop(self)` - Stop the file auditor (no-op for now).
- [MISSING] `stop_auditor()` - No description
- [OK] `warning(self)` - No-op warning logging for fallback logger.
**Classes:**
- [OK] `FileAuditor` - Auditor for tracking file creation and modification patterns.
  - [OK] `FileAuditor.__init__(self)` - Special Python method
  - [OK] `FileAuditor._get_audit_directories(self)` - Get configurable audit directories from environment or use defaults.
  - [OK] `FileAuditor.start(self)` - Start the file auditor (no-op for now).
  - [OK] `FileAuditor.stop(self)` - Stop the file auditor (no-op for now).
- [MISSING] `_DummyLogger` - No description
  - [OK] `_DummyLogger.critical(self)` - No-op critical logging for fallback logger.
  - [OK] `_DummyLogger.debug(self)` - No-op debug logging for fallback logger.
  - [OK] `_DummyLogger.error(self)` - No-op error logging for fallback logger.
  - [OK] `_DummyLogger.info(self)` - No-op info logging for fallback logger.
  - [OK] `_DummyLogger.warning(self)` - No-op warning logging for fallback logger.

#### `core/file_locking.py`
**Functions:**
- [OK] `_thread_lock_for(path)` - Return a process-local mutex for *path* (normalized absolute path).
- [OK] `file_lock(file_path, timeout, retry_interval)` - Lock a data path with a crash-safe, reentrant Windows sidecar lock.
- [OK] `file_lock(file_path, timeout, retry_interval)` - Context manager for file locking on Unix/Linux.

Uses fcntl.flock() on a sidecar `{file_path}.lock` so the data inode
is not exclusive-locked (a locked data fd can read as empty).

Args:
    file_path: Path to the file to lock
    timeout: Maximum time to wait for lock (seconds)
    retry_interval: Time between lock attempts (seconds)

Yields:
    File handle for the data path (opened in 'r+b' mode)

Raises:
    TimeoutError: If lock cannot be acquired within timeout
    OSError: If file operations fail
- [OK] `safe_json_read(file_path, default)` - Safely read JSON file with file locking.

Args:
    file_path: Path to JSON file
    default: Default value to return if file doesn't exist or is invalid

Returns:
    dict: Parsed JSON data or default value
- [OK] `safe_json_write(file_path, data, indent)` - Safely write JSON file with file locking and atomic write.

Uses atomic write pattern: write to temp file, then rename.
This prevents corruption if the process crashes during write.

Args:
    file_path: Path to JSON file
    data: Data to write (must be JSON-serializable)
    indent: JSON indentation level

Returns:
    bool: True if write succeeded, False otherwise

#### `core/file_operations.py`
**Functions:**
- [OK] `_atomic_json_replace(data, file_path)` - Write JSON through a unique sibling file and atomically replace the target.
- [OK] `_create_user_files__account_file(user_id, user_prefs, categories, tasks_enabled, checkins_enabled)` - Create account.json with actual user data.
- [OK] `_create_user_files__checkins_file(user_id)` - Create checkins.json only if checkins are enabled.
- [OK] `_create_user_files__context_file(user_id, user_prefs)` - Create user_context.json with actual personalization data.
- [OK] `_create_user_files__determine_feature_enablement(user_prefs)` - Determine which features are enabled based on user preferences.

Args:
    user_prefs: User preferences dictionary

Returns:
    tuple: (tasks_enabled, checkins_enabled)
- [OK] `_create_user_files__log_files(user_id)` - Initialize empty log files if they don't exist.
- [OK] `_create_user_files__message_files(user_id, categories)` - Create message files for each enabled category directly.
- [OK] `_create_user_files__preferences_file(user_id, user_prefs, categories, tasks_enabled, checkins_enabled)` - Create preferences.json with actual user data.
- [OK] `_create_user_files__schedules_file(user_id, categories, user_prefs, tasks_enabled, checkins_enabled)` - Create schedules file with appropriate structure.
- [OK] `_create_user_files__sent_messages_file(user_id)` - Create sent_messages.json in messages/ subdirectory.
- [OK] `_create_user_files__task_files(user_id)` - Create canonical v2 tasks.json if tasks are enabled (no v1 split files).
- [OK] `_create_user_files__update_user_references(user_id)` - Auto-update message references and user index.
- [OK] `create_user_files(user_id, categories, user_preferences)` - Creates files for a new user in the appropriate structure.
Ensures schedules.json contains a block for each category, plus checkin and task reminder blocks.

Args:
    user_id: The user ID
    categories: List of message categories the user is opted into
    user_preferences: Optional user preferences dict to determine which files to create

Returns:
    bool: True if successful, False if failed
- [OK] `determine_file_path(file_type, identifier)` - Determine file path based on file type and identifier.
Updated to support new organized structure.

Args:
    file_type: Type of file ('users', 'messages', 'schedules', 'sent_messages', 'default_messages', 'tasks')
    identifier: Identifier for the file (format depends on file_type)

Returns:
    str: Full file path, empty string if invalid

Raises:
    FileOperationError: If file_type is unknown or identifier format is invalid
- [OK] `load_json_data(file_path)` - Load data from a JSON file with comprehensive error handling and auto-create user files if missing.

Args:
    file_path: Path to the JSON file to load
    recover: False returns None on read/parse failure without repairing or creating files.

Returns:
    dict/list: Loaded JSON data; failures return an empty dict, or None with recover=False.
- [OK] `save_json_data(data, file_path)` - Save data to a JSON file with comprehensive error handling.

Args:
    data: Data to save (must be JSON serializable)
    file_path: Path where to save the file

Returns:
    bool: True if successful, False if failed

Raises:
    FileOperationError: If saving fails
- [OK] `update_json_data(file_path, updater)` - Apply one read-modify-write transaction while holding the file lock.
- [OK] `verify_file_access(paths)` - Verify that files exist and are accessible.

Args:
    paths: List of file paths to verify

Returns:
    bool: True if all files exist and are accessible, False otherwise

Raises:
    FileOperationError: If any file is not found or inaccessible

#### `core/headless_service.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the headless service manager.
- [OK] `can_start_headless_service(self)` - Check if it's safe to start a headless service.
- [OK] `get_headless_service_status(self)` - Get status of headless service processes.
- [OK] `get_service_info(self)` - Get comprehensive information about all MHM services.
- [OK] `main()` - Main entry point for headless service management.
- [OK] `reschedule_messages(self, user_id, category)` - Reschedule messages using the service's built-in reschedule system.
- [OK] `send_test_message(self, user_id, category)` - Send a test message using the service's built-in test message system.
- [OK] `start_headless_service(self)` - Start the headless MHM service safely.
- [OK] `stop_headless_service(self)` - Stop the headless MHM service safely using the service's built-in shutdown mechanism.
- [OK] `stop_ui_services(self)` - Stop UI-managed services using the service's built-in shutdown mechanism.
**Classes:**
- [OK] `HeadlessServiceManager` - Manages headless MHM service operations safely alongside UI management.
  - [OK] `HeadlessServiceManager.__init__(self)` - Initialize the headless service manager.
  - [OK] `HeadlessServiceManager.can_start_headless_service(self)` - Check if it's safe to start a headless service.
  - [OK] `HeadlessServiceManager.get_headless_service_status(self)` - Get status of headless service processes.
  - [OK] `HeadlessServiceManager.get_service_info(self)` - Get comprehensive information about all MHM services.
  - [OK] `HeadlessServiceManager.reschedule_messages(self, user_id, category)` - Reschedule messages using the service's built-in reschedule system.
  - [OK] `HeadlessServiceManager.send_test_message(self, user_id, category)` - Send a test message using the service's built-in test message system.
  - [OK] `HeadlessServiceManager.start_headless_service(self)` - Start the headless MHM service safely.
  - [OK] `HeadlessServiceManager.stop_headless_service(self)` - Stop the headless MHM service safely using the service's built-in shutdown mechanism.
  - [OK] `HeadlessServiceManager.stop_ui_services(self)` - Stop UI-managed services using the service's built-in shutdown mechanism.

#### `core/health_context_builder.py`
**Functions:**
- [OK] `_about_quantity(text)` - Prefix a rounded count with about. An under-bucket phrase stays as written.
- [OK] `_append_signal_note(notes, bucket, text)` - Record a phrase under sleep, movement, or readiness.
- [OK] `_consecutive_streak_signals(signals_by_date)` - Return consecutive calendar days ending at end_date that match predicate.
- [MISSING] `_format_checkin_entry_for_prompt(entry)` - No description
- [OK] `_format_health_signal_coarse(signal)` - Plain-language wellness notes for AI prompts.

May include rounded sleep hours, step counts, and active minutes. Avoids
internal field labels and never includes HR/HRV numbers or device names.
- [OK] `_format_health_streak_phrases(user_id, anchor_signal)` - Build multi-day streak phrases from recent signals.

Only reports streaks of at least MIN_STREAK_DAYS consecutive calendar days.
- [OK] `_format_rounded_active_minutes(active_minutes)` - Return '45 active minutes' or empty when unavailable.
- [OK] `_format_rounded_sleep_hours(hours)` - Return '5.5 hours of sleep' or empty when unavailable.
- [OK] `_format_rounded_steps(steps)` - Return '2,400 steps' or empty when unavailable.
- [OK] `_health_signal_notes(signal)` - Turn one health signal into sleep, movement, and readiness phrases.

``voice`` is ``you`` for a reply or ``their`` for an AI prompt. Callers
choose how many notes to keep.
- [OK] `_health_streaks(user_id, anchor_signal)` - Return each multi-day streak as bucket, phrase, and rounded median metric.

The metric is the middle sleep hours, or steps before active minutes, across
the days that formed the streak. It is empty when those days have no number.
A lighter-sleep streak also leaves the metric empty, because those nights
were restless rather than short.
- [OK] `_is_lighter_sleep_day(signal)` - True when sleep quality was low and the night was not also short.
- [OK] `_is_short_sleep_day(signal)` - True when the night was short: low hours, or below the usual amount.
- [OK] `_join_wellness_phrases(phrases)` - Join one, two, or three wellness phrases into a single sentence.
- [OK] `_median_number(values)` - Return the median of finite numbers. An even count averages the two middle values.
- [OK] `_round_half_away_from_zero(value)` - Round a .5 tie away from zero so 0.5 becomes 1 and 2.5 becomes 3.
- [OK] `_round_sleep_hours(hours)` - Round sleep hours to the nearest half hour, with ties away from zero.
- [OK] `_select_one_note_per_bucket(notes)` - Keep the first sleep note, the first movement note, and the first readiness note.
- [OK] `_signal_band(value)` - Normalize a coarse signal label such as high, low, or unknown.
- [OK] `_streak_reply_phrase(streak, metric)` - Keep the streak, with the rounded middle value in parentheses.
- [OK] `build_personalized_checkin_context(user_id)` - Build scheduled-message context from recent check-ins only.
- [OK] `build_personalized_google_health_context(user_id)` - Build scheduled-message context from Google Health signals only.
- [OK] `build_personalized_profile_context(user_id)` - Build bounded scheduled-message context from the user's profile fields.
- [OK] `build_recent_health_patterns(user_id)` - Return 'Recent wellness patterns: ...' for scheduled messages and chat.

Includes rounded sleep/steps/active minutes and multi-day streaks when
available; never HR/HRV numbers.
- [OK] `build_safe_health_guidance_summary(user_id)` - Return coarse wellness guidance for AI context.

Tone tokens only — never includes sleep hours, steps, HR, HRV, or device names.
- [OK] `build_user_facing_signal_wellness_snippet(user_id)` - Return a coarse, user-facing wellness read from the active health signal.

Used when message_guidance is empty or confidence is low but recent wearable
data still supports an honest wellness reply. Keeps one sleep note, one
movement note, and one readiness note. A multi-day streak is that bucket's
note. The count in parentheses is the rounded median of the days in the
streak. A lighter-sleep streak names the run and leaves the hours out.
Never includes HR/HRV numbers.
- [OK] `context_has_usable_health_wellness(context)` - True when recent Google Health guidance can ground a wellness reply.
- [OK] `format_health_guidance_for_user_reply(guidance_summary)` - Strip AI-prompt framing and return user-facing wellness text.
- [OK] `health_wellness_snippet_from_context(context)` - Return user-facing wellness text from envelope context or live health signals.

#### `core/health_signals.py`
**Functions:**
- [MISSING] `_parse_signal_date(date_value)` - No description
- [MISSING] `get_google_health_feature_state(user_id)` - No description
- [OK] `get_latest_usable_signal(user_id)` - Return the newest non-low-confidence signal from the cutoff through today.
- [MISSING] `get_message_guidance(user_id)` - No description
- [MISSING] `get_today_signal(user_id)` - No description
- [OK] `health_personalization_allowed(user_id)` - Read fresh per-surface permission without overriding the account flag.
- [MISSING] `is_personalization_active(user_id)` - No description
- [OK] `resolve_active_health_signal(user_id)` - Today's signal when synced; otherwise the latest usable recent signal.
- [MISSING] `should_avoid_productivity_pressure(user_id)` - No description

#### `core/ids.py`
**Functions:**
- [OK] `_stable_uuid(value)` - Return value as a UUID, deriving a deterministic UUID when not UUID-shaped.
- [OK] `display_short_id()` - Prefer persisted ``short_id``; otherwise generate from ``record_id`` + ``kind``.
- [OK] `format_short_id(entry_id, kind)` - Format an ID into a short ID with kind prefix (default length 6).

Accepts ``UUID`` or UUID-shaped / arbitrary strings (non-UUID strings use
the same stable mapping as ``generate_short_id``). Returns ``None`` for
unknown kinds that are not notebook/task/message/etc. and empty kind.
- [OK] `generate_short_id(record_id, kind, length)` - Generate a mobile-friendly no-dash short ID from a UUID-like value.
- [OK] `is_dashed_short_id(ref)` - True for obsolete prefix + hyphen + hex forms (6-8 hex digits after the hyphen).
- [OK] `is_known_prefix(prefix)` - True when *prefix* is a registered short-ID letter (t/n/l/j/m/d/c).
- [OK] `is_notebook_prefix(prefix)` - True when *prefix* is a notebook entry prefix (n/l/j).
- [OK] `looks_like_short_id(ref)` - True when *ref* looks like a prefixed or bare hex short ID (any known prefix).
- [OK] `looks_like_uuid(ref)` - True when *ref* is a full UUID string.
- [OK] `parse_short_id(ref)` - Parse a short ID into ``(prefix, fragment)``.

Prefix is ``None`` for bare hex fragments (6-8 chars).
Accepts all known prefixes including task ``t``.

#### `core/launch_env.py`
**Functions:**
- [OK] `prepare_launch_environment(script_dir)` - Create an environment dict that prefers the project's virtualenv.

Sets up PATH and PYTHONPATH so the venv is used and project imports work.
- [OK] `resolve_python_interpreter(script_dir)` - Return the preferred Python executable for the given project directory.

Checks for virtual environment Python first, then falls back to system Python.

#### `core/logger.py`
**Functions:**
- [OK] `__init__(self, component_name, log_file_path, level)` - Initialize a component-specific logger.

Sets up a dedicated logger for a specific component with file-based logging,
rotation, and error handling. The logger writes to a dedicated log file
and optionally to a consolidated errors.log file.

Args:
    component_name: Name of the component (e.g., 'discord', 'ai', 'scheduler')
    log_file_path: Path to the component's dedicated log file
    level: Logging level (default: logging.INFO)
- [OK] `__init__(self, filename, backup_dir, maxBytes, backupCount, encoding, delay, when, interval)` - Initialize a rotating file handler that moves rotated files to a backup directory.

Args:
    filename: Path to the log file
    backup_dir: Directory where rotated log files will be moved
    maxBytes: Maximum file size before rotation (0 = disabled)
    backupCount: Number of backup files to keep (0 = unlimited)
    encoding: File encoding (default: None, uses system default)
    delay: If True, delay file opening until first write
    when: Time-based rotation interval ('midnight', 'H', 'D', etc.)
    interval: Number of intervals between rotations
- [OK] `__init__(self)` - Initialize the heartbeat warning filter.

Sets up counters and timers for tracking Discord heartbeat warnings
to prevent log spam while maintaining visibility of the issue.
- [OK] `__init__(self)` - Initialize the Discord reconnect/DNS noise filter.
- [OK] `__init__(self, excluded_prefixes)` - Initialize filter with list of logger name prefixes to exclude.

Args:
    excluded_prefixes: List of logger name prefixes to filter out
        (e.g., ['discord', 'aiohttp'] to exclude all Discord and aiohttp logs)
- [OK] `__init__(self, name)` - Initialize a dummy logger for test mode.

Args:
    name: Logger name (unused, kept for interface compatibility)
- [OK] `__init__(self, name)` - Initialize a dummy component logger for test mode.

Provides a no-op logger interface that discards all log messages
to keep test output clean when verbose logging is disabled.

Args:
    name: Component name (e.g., 'discord', 'ai')
- [OK] `_attach_shared_errors_handler(logger, log_paths)` - Attach the shared errors.log handler and drop stale closed copies.
- [OK] `_build_errors_file_handler(errors_path, backup_dir)` - Build one size-limited errors.log handler for a resolved path.
- [OK] `_combined_message(self, record)` - Return logger message plus exception text for noise matching.
- [OK] `_copy_locked_log_to_backup(self, backup_path, min_file_size)` - Fallback path for locked files: copy to backup and truncate original if safe.
- [OK] `_create_errors_file_handler(log_paths)` - Build a rotating ERROR-level handler targeting errors.log.
- [OK] `_ensure_cached_component_errors_handler(component_logger)` - Replace a closed shared errors handler on an already-built component logger.
- [OK] `_errors_handler_is_open(handler)` - Return True when the handler still has an open stream.
- [OK] `_finalize_rollover_stream(self, current_time, backup_path, dfn)` - Reopen the active stream and restore files when post-rotation verification fails.
- [OK] `_get_log_paths_for_environment()` - Get appropriate log paths based on the current environment.
- [OK] `_get_shared_errors_file_handler(log_paths)` - Return the process-wide errors.log handler for this path.
- [OK] `_is_dev_tools_run()` - True when entry point or env indicates development tools (audit, scripts, etc.).
- [OK] `_is_errors_log_handler(handler)` - Return True when a handler writes to a file named errors.log.
- [OK] `_is_testing_environment()` - Check if we're running in a testing environment.
- [OK] `_log(self, level, message)` - Internal logging method with structured data support.
- [OK] `_logger_has_errors_file_handler(logger)` - Return True when logger already writes to an open errors.log handler.
- [OK] `_lookup_open_shared_errors_handler(log_paths)` - Return the open shared errors.log handler for this path, if one exists.
- [OK] `_resolve_errors_log_target(log_paths)` - Return the errors.log path and backup directory for this process.
- [OK] `_restore_rotated_file_if_needed(self, dfn)` - Restore rotated temp file back to the active log path when backup move fails.
- [OK] `_rotate_base_file_to_backup(self, dfn, backup_path, min_file_size)` - Move or copy current log file into backup storage.
- [OK] `_skip_rollover_for_small_or_recent_file(self, current_time, min_file_size, min_file_age_seconds)` - Return True when rollover should be skipped due to size/age checks.
- [OK] `apply_test_context_formatter_to_all_loggers()` - Apply PytestContextLogFormatter to all existing loggers when in test mode.
- [OK] `cleanup_old_archives(max_days)` - Remove archived log files older than specified days.

Args:
    max_days (int): Maximum age in days for archived files (default 30)

Returns:
    int: Number of files removed
- [OK] `cleanup_old_logs(max_total_size_mb)` - Clean up old log files if total size exceeds the limit.

Args:
    max_total_size_mb (int): Maximum total size in MB before cleanup (default 50MB)

Returns:
    bool: True if cleanup was performed, False otherwise
- [OK] `clear_log_file_locks()` - Clear any file locks that might be preventing log rotation.

This function attempts to handle Windows file locking issues by:
1. Temporarily disabling log rotation
2. Closing all log file handlers
3. Reopening them with fresh file handles

Returns:
    bool: True if locks were cleared successfully, False otherwise
- [OK] `compress_old_logs()` - Compress log files older than 7 days and move them to archive directory.

Returns:
    int: Number of files compressed and archived
- [OK] `critical(self, message)` - Log critical message with optional structured data.
- [OK] `critical(self, message)` - No-op critical logging for test mode.
- [OK] `debug(self, message)` - Log debug message with optional structured data.
- [OK] `debug(self, message)` - No-op debug logging for test mode.
- [OK] `disable_module_logging(module_name)` - Disable debug logging for a specific module.

Args:
    module_name: Name of the module to disable debug logging for
- [OK] `doRollover(self)` - Do a rollover, as described in __init__().
- [OK] `ensure_logs_directory()` - Ensure the logs directory structure exists.
- [OK] `error(self, message)` - Log error message with optional structured data.
- [OK] `error(self, message)` - No-op error logging for test mode.
- [OK] `exception(self, message)` - Log the active traceback, optionally replacing its exception message.
- [OK] `exception(self, message)` - No-op exception logging for test mode.
- [OK] `filter(self, record)` - Filter Discord heartbeat warnings to prevent log spam.

Args:
    record: logging.LogRecord to filter

Returns:
    bool: True if record should be logged, False to suppress
- [OK] `filter(self, record)` - Return False for discord.py reconnect/DNS ERROR spam.
- [OK] `filter(self, record)` - Filter log records based on excluded prefixes.

Args:
    record: logging.LogRecord to filter

Returns:
    bool: True if record should be logged, False if it matches excluded prefixes
- [OK] `force_restart_logging()` - Force restart the logging system by clearing all handlers and reinitializing.

Useful when logging configuration becomes corrupted or needs to be reset.

Returns:
    bool: True if restart was successful, False otherwise
- [OK] `format(self, record)` - Format log record with test context prepended when in test mode.

Automatically prepends the current test name to log messages during pytest runs
to help identify which test generated each log entry. Skips component loggers
(those starting with "mhm.") to avoid duplication.

Args:
    record: logging.LogRecord to format

Returns:
    str: Formatted log message with optional test context
- [OK] `get_component_logger(component_name)` - Get or create a component-specific logger.

Args:
    component_name: Name of the component (e.g., 'discord', 'ai', 'user_activity')

Returns:
    ComponentLogger: Logger for the specified component
- [OK] `get_log_file_info()` - Get information about current log files and their sizes.

Returns:
    dict: Information about log files including total size and file count
- [OK] `get_log_level_from_env()` - Get log level from environment variable, default to WARNING for quiet mode.

Returns:
    int: Logging level constant (e.g., logging.WARNING, logging.DEBUG)
- [OK] `get_logger(name)` - Get a logger with the specified name.

Args:
    name: Logger name (usually __name__)

Returns:
    logging.Logger: Configured logger
- [OK] `get_verbose_mode()` - Get current verbose mode status.

Returns:
    bool: True if verbose mode is enabled
- [OK] `info(self, message)` - Log info message with optional structured data.
- [OK] `info(self, message)` - No-op info logging for test mode.
- [OK] `set_console_log_level(level)` - Set the console logging level while keeping file logging at DEBUG.

Args:
    level: logging level (e.g., logging.DEBUG, logging.INFO, logging.WARNING)
- [OK] `set_verbose_mode(enabled)` - Explicitly set verbose mode.

Args:
    enabled (bool): True to enable verbose mode, False for quiet mode
- [OK] `setup_error_handler_logging()` - Dual-write bootstrap / safe mhm.* ERROR/CRITICAL to errors.log.

Covers:
- ``mhm.error_handler`` (``@handle_errors``): keep stderr, ``propagate=False``
- ``mhm.network_probe``, ``mhm.time_utilities``, ``mhm.config``: attach
  errors sink and keep ``propagate=True`` so INFO/DEBUG still reach app.log
- [OK] `setup_logging()` - Set up logging with file and console handlers. Ensure it is called only once.

Creates a dual-handler logging system:
- File handler: Always logs at DEBUG level with rotation
- Console handler: Respects verbosity settings (WARNING by default)

Automatically suppresses noisy third-party library logging.
- [OK] `setup_third_party_error_logging()` - Set up dedicated error logging for third-party libraries.

Routes ERROR and CRITICAL messages from asyncio, discord, and aiohttp
to the errors.log file instead of app.log.
- [OK] `shouldRollover(self, record)` - Determine if rollover should occur based on both time and size.
Size limits remain authoritative even for newly created files. Time-based
rollover still ignores files that are too small or too recent.
- [OK] `suppress_noisy_logging()` - Suppress excessive logging from third-party libraries.

Sets logging level to WARNING for common noisy libraries to reduce log spam
while keeping important warnings and errors visible.
- [OK] `toggle_verbose_logging()` - Toggle between verbose (DEBUG/INFO) and quiet (WARNING+) logging for console output.
File logging always remains at DEBUG level.

Returns:
    bool: True if verbose mode is now enabled, False if quiet mode
- [OK] `warning(self, message)` - Log warning message with optional structured data.
- [OK] `warning(self, message)` - No-op warning logging for test mode.
**Classes:**
- [OK] `BackupDirectoryRotatingFileHandler` - Custom rotating file handler that moves rotated files to a backup directory.
Supports both time-based and size-based rotation.
  - [OK] `BackupDirectoryRotatingFileHandler.__init__(self, filename, backup_dir, maxBytes, backupCount, encoding, delay, when, interval)` - Initialize a rotating file handler that moves rotated files to a backup directory.

Args:
    filename: Path to the log file
    backup_dir: Directory where rotated log files will be moved
    maxBytes: Maximum file size before rotation (0 = disabled)
    backupCount: Number of backup files to keep (0 = unlimited)
    encoding: File encoding (default: None, uses system default)
    delay: If True, delay file opening until first write
    when: Time-based rotation interval ('midnight', 'H', 'D', etc.)
    interval: Number of intervals between rotations
  - [OK] `BackupDirectoryRotatingFileHandler._copy_locked_log_to_backup(self, backup_path, min_file_size)` - Fallback path for locked files: copy to backup and truncate original if safe.
  - [OK] `BackupDirectoryRotatingFileHandler._finalize_rollover_stream(self, current_time, backup_path, dfn)` - Reopen the active stream and restore files when post-rotation verification fails.
  - [OK] `BackupDirectoryRotatingFileHandler._restore_rotated_file_if_needed(self, dfn)` - Restore rotated temp file back to the active log path when backup move fails.
  - [OK] `BackupDirectoryRotatingFileHandler._rotate_base_file_to_backup(self, dfn, backup_path, min_file_size)` - Move or copy current log file into backup storage.
  - [OK] `BackupDirectoryRotatingFileHandler._skip_rollover_for_small_or_recent_file(self, current_time, min_file_size, min_file_age_seconds)` - Return True when rollover should be skipped due to size/age checks.
  - [OK] `BackupDirectoryRotatingFileHandler.doRollover(self)` - Do a rollover, as described in __init__().
  - [OK] `BackupDirectoryRotatingFileHandler.shouldRollover(self, record)` - Determine if rollover should occur based on both time and size.
Size limits remain authoritative even for newly created files. Time-based
rollover still ignores files that are too small or too recent.
- [OK] `ComponentLogger` - Component-specific logger that writes to dedicated log files.

Each component gets its own log file with appropriate rotation and formatting.
  - [OK] `ComponentLogger.__init__(self, component_name, log_file_path, level)` - Initialize a component-specific logger.

Sets up a dedicated logger for a specific component with file-based logging,
rotation, and error handling. The logger writes to a dedicated log file
and optionally to a consolidated errors.log file.

Args:
    component_name: Name of the component (e.g., 'discord', 'ai', 'scheduler')
    log_file_path: Path to the component's dedicated log file
    level: Logging level (default: logging.INFO)
  - [OK] `ComponentLogger._log(self, level, message)` - Internal logging method with structured data support.
  - [OK] `ComponentLogger.critical(self, message)` - Log critical message with optional structured data.
  - [OK] `ComponentLogger.debug(self, message)` - Log debug message with optional structured data.
  - [OK] `ComponentLogger.error(self, message)` - Log error message with optional structured data.
  - [OK] `ComponentLogger.exception(self, message)` - Log the active traceback, optionally replacing its exception message.
  - [OK] `ComponentLogger.info(self, message)` - Log info message with optional structured data.
  - [OK] `ComponentLogger.warning(self, message)` - Log warning message with optional structured data.
- [OK] `DiscordReconnectNoiseFilter` - Keep transient discord.py reconnect/DNS failures out of errors.log.

discord.py logs ``Attempting a reconnect`` at ERROR with a full aiohttp
traceback for brief Wi-Fi/DNS blips. MHM already records disconnect and
reconnect in ``discord.log``; failed message sends still ERROR via the
communication manager.
  - [OK] `DiscordReconnectNoiseFilter.__init__(self)` - Initialize the Discord reconnect/DNS noise filter.
  - [OK] `DiscordReconnectNoiseFilter._combined_message(self, record)` - Return logger message plus exception text for noise matching.
  - [OK] `DiscordReconnectNoiseFilter.filter(self, record)` - Return False for discord.py reconnect/DNS ERROR spam.
- [MISSING] `DummyComponentLogger` - No description
  - [OK] `DummyComponentLogger.__init__(self, name)` - Initialize a dummy component logger for test mode.

Provides a no-op logger interface that discards all log messages
to keep test output clean when verbose logging is disabled.

Args:
    name: Component name (e.g., 'discord', 'ai')
  - [OK] `DummyComponentLogger.critical(self, message)` - No-op critical logging for test mode.
  - [OK] `DummyComponentLogger.debug(self, message)` - No-op debug logging for test mode.
  - [OK] `DummyComponentLogger.error(self, message)` - No-op error logging for test mode.
  - [OK] `DummyComponentLogger.exception(self, message)` - No-op exception logging for test mode.
  - [OK] `DummyComponentLogger.info(self, message)` - No-op info logging for test mode.
  - [OK] `DummyComponentLogger.warning(self, message)` - No-op warning logging for test mode.
- [OK] `ExcludeLoggerNamesFilter` - Filter to exclude records for specific logger name prefixes.
Example use: prevent Discord-related logs from going to app.log.
  - [OK] `ExcludeLoggerNamesFilter.__init__(self, excluded_prefixes)` - Initialize filter with list of logger name prefixes to exclude.

Args:
    excluded_prefixes: List of logger name prefixes to filter out
        (e.g., ['discord', 'aiohttp'] to exclude all Discord and aiohttp logs)
  - [OK] `ExcludeLoggerNamesFilter.filter(self, record)` - Filter log records based on excluded prefixes.

Args:
    record: logging.LogRecord to filter

Returns:
    bool: True if record should be logged, False if it matches excluded prefixes
- [OK] `HeartbeatWarningFilter` - Filter to suppress excessive Discord heartbeat warnings while keeping track of them.

- Allows first 3 heartbeat warnings to pass through
- Suppresses subsequent warnings for 10 minutes
- Logs a summary every hour with total count
  - [OK] `HeartbeatWarningFilter.__init__(self)` - Initialize the heartbeat warning filter.

Sets up counters and timers for tracking Discord heartbeat warnings
to prevent log spam while maintaining visibility of the issue.
  - [OK] `HeartbeatWarningFilter.filter(self, record)` - Filter Discord heartbeat warnings to prevent log spam.

Args:
    record: logging.LogRecord to filter

Returns:
    bool: True if record should be logged, False to suppress
- [OK] `PytestContextLogFormatter` - Custom formatter that automatically prepends test names to log messages.
  - [OK] `PytestContextLogFormatter.format(self, record)` - Format log record with test context prepended when in test mode.

Automatically prepends the current test name to log messages during pytest runs
to help identify which test generated each log entry. Skips component loggers
(those starting with "mhm.") to avoid duplication.

Args:
    record: logging.LogRecord to format

Returns:
    str: Formatted log message with optional test context
- [MISSING] `_DummyLogger` - No description
  - [OK] `_DummyLogger.__init__(self, name)` - Initialize a dummy logger for test mode.

Args:
    name: Logger name (unused, kept for interface compatibility)

#### `core/message_pressure.py`
**Functions:**
- [OK] `energy_is_low(energy, settings)` - Apply the user's explicit one-to-five energy rule.
- [OK] `explanation(self)` - Explain only rules that actually softened this decision.
- [OK] `load_message_pressure_settings(user_id)` - Read one user's saved deterministic pressure controls.
- [OK] `message_pressure_settings_from_preferences(preferences)` - Normalize saved controls without guessing from free-form user text.
- [OK] `quiet_mode_is_active(settings)` - Return whether the saved quiet-mode expiry is still in the future.
- [OK] `resolve_message_pressure(user_id)` - Resolve saved controls and today's reliable signals without an LLM.
- [OK] `scheduled_message_pressure_prefix(user_id)` - Return private prompt guidance shared by all scheduled message categories.
- [OK] `task_reminder_allowed_during_quiet_mode(task)` - Allow only due, overdue, urgent, or critical task reminders while quiet.
- [OK] `user_quiet_mode_is_active(user_id)` - Check the manual quiet control without loading health or check-in signals.
**Classes:**
- [OK] `MessagePressurePolicy` - Reliable user signals reduced to channel-agnostic pressure guidance.
  - [OK] `MessagePressurePolicy.explanation(self)` - Explain only rules that actually softened this decision.
- [OK] `MessagePressureSettings` - Saved user controls for deterministic message-pressure decisions.

#### `core/natural_language_defaults.py`
**Functions:**
- [OK] `_build_nl_defaults_patch(field, value)` - Validate one field update and return a patch dict for natural_language_defaults.
- [OK] `_coerce_time_setting(value, fallback)` - Parse a preference time string, falling back when empty or invalid.
- [OK] `_defaults_dict_to_dataclass(data)` - Construct NaturalLanguageDefaults from a normalized defaults dict.
- [OK] `_get_cached_builtin_defaults()` - Return cached built-in defaults loaded from resources.
- [OK] `_load_builtin_defaults_dict()` - Load shipped defaults from resources/default_natural_language_defaults.json.
- [OK] `_merge_nl_defaults_patch(existing, patch)` - Deep-merge one NL defaults patch onto stored natural_language_defaults.
- [OK] `_parse_preference_time(value)` - Parse a single preference time string when present and valid.
- [OK] `_read_stored_nl_dict(preferences)` - Read per-user NL defaults from preferences.natural_language_defaults.
- [OK] `_time_of_day_cutoff(now_dt, parsed_time)` - Build a datetime cutoff from HH:MM on the same calendar day as *now_dt*.
- [OK] `apply_natural_language_defaults_update(user_id, nl_field, nl_value)` - Apply one natural-language defaults change and persist under preferences.
- [OK] `build_builtin_natural_language_defaults()` - Construct built-in defaults from resources/default_natural_language_defaults.json.
- [OK] `builtin(cls)` - Return built-in defaults when user preferences are unset or invalid.
- [OK] `format_natural_language_defaults_message(defaults)` - Build channel-neutral help text for current phrase-to-time mappings.
- [OK] `from_preferences(cls, data)` - Merge stored preference payload onto built-in defaults.
- [OK] `get_natural_language_defaults(user_id)` - Load natural-language defaults for a user (built-ins when unset).
- [OK] `is_past_time_of_day(now_dt, time_setting)` - Return True when *now_dt* is at or after the configured time-of-day.
- [OK] `merge_natural_language_preferences(data)` - Apply user preference overrides onto built-in natural-language defaults.
- [OK] `natural_language_defaults_to_preferences_dict(defaults)` - Serialize resolved defaults for persistence under preferences.natural_language_defaults.
- [OK] `normalize_nl_field_key(field)` - Map user-facing field names to stored preference keys.
- [OK] `parse_weekend_this_week_flag(value)` - Parse on/off/coming/current style values for weekend `this week` behavior.
- [OK] `save_natural_language_defaults_preferences(user_id, payload)` - Persist a full natural_language_defaults object under preferences.
**Classes:**
- [OK] `NaturalLanguageDefaults` - Resolved natural-language parsing defaults for one user.
  - [OK] `NaturalLanguageDefaults.builtin(cls)` - Return built-in defaults when user preferences are unset or invalid.
  - [OK] `NaturalLanguageDefaults.from_preferences(cls, data)` - Merge stored preference payload onto built-in defaults.
- [OK] `NaturalLanguageDefaultsUpdateResult` - Outcome of applying one natural-language defaults change.

#### `core/network_probe.py`
**Functions:**
- [OK] `wait_for_network(timeout)` - Wait for the network to be available, retrying every 5 seconds up to a timeout.

#### `core/pagination.py`
**Functions:**
- [OK] `coerce_limit(value, default, maximum)` - Return a bounded positive integer for pagination limits.
- [OK] `coerce_offset(value)` - Return a non-negative integer for pagination offsets.
- [OK] `from_values(cls)` - Build a request from untrusted pagination inputs.
- [OK] `paginate_items(items, request)` - Apply a normalized page request to a sequence.
- [OK] `remaining_count(self)` - Number of items after this page.
**Classes:**
- [OK] `PageRequest` - Normalized pagination request.
  - [OK] `PageRequest.from_values(cls)` - Build a request from untrusted pagination inputs.
- [OK] `PageResult` - Result of applying a page request to a sequence.
  - [OK] `PageResult.remaining_count(self)` - Number of items after this page.

#### `core/profile_v2_io.py`
**Functions:**
- [MISSING] `_build_v2_envelope(document_type, inner)` - No description
- [OK] `_empty_profile_payload(document_type)` - Return the in-memory empty shape for a profile document type after a failed v2 load.
- [OK] `_normalize_context_inner(inner)` - Normalize context fields for in-memory use and v2 envelope build.
- [OK] `_normalize_context_timestamp(value)` - Coerce non-canonical ISO/microsecond timestamps to canonical TIMESTAMP_FULL.
- [OK] `_warn_non_v2_on_disk(document_type, raw)` - Log when on-disk JSON is not a v2 envelope (load path returns empty in-memory data).
- [OK] `account_extra(account, key, default)` - Return a first-class account field or a metadata extra.

Envelope-in-memory keeps unknown account keys under ``metadata`` instead of
flattening them onto the payload. Tests and callers that previously read
pass-through fields such as ``enabled_features`` should use this helper.
- [OK] `ensure_profile_envelope(document_type, payload)` - Return a validated v2 envelope, wrapping an inner payload when needed.
- [OK] `is_profile_v2_envelope(data)` - Return True when ``data`` is a dict with ``schema_version`` equal to v2.
- [OK] `is_schedules_v2_envelope(data)` - Return True when ``data`` is a v2 schedules envelope with a categories map.
- [OK] `prepare_profile_raw_on_load(document_type, raw)` - Prepare a v2 on-disk profile document for registry loaders and tooling.
- [OK] `schedule_categories(data)` - Return the category->periods map from a schedules envelope or flat dict.

Accepts on-disk/in-memory envelopes ``{schema_version, updated_at, categories}``
(with or without extra keys) and unwrapped category maps
``{category: {periods: ...}}``. For envelopes, returns the live ``categories``
map after in-place migration so nested edits persist when the envelope is
saved. Strips reserved envelope keys from polluted caches.
- [OK] `unwrap_profile_document_on_load(document_type, raw)` - Prepare a v2 on-disk document for in-memory use.

Account, preferences, and schedules stay as validated v2 envelopes.
Context, tags, and chat_interactions still unwrap to inner shapes.
- [OK] `wrap_chat_interactions_for_save(interactions)` - Wrap interaction rows in a validated v2 on-disk envelope.
- [OK] `wrap_profile_document_for_save(document_type, inner)` - Build and validate a v2 envelope from inner or already-wrapped profile data.

#### `core/profile_v2_schemas.py`
**Functions:**
- [OK] `_coerce_flag(cls, value)` - Normalize feature flag inputs to enabled/disabled literals.
- [OK] `_coerce_google_health(cls, value)` - Normalize google_health to enabled, disabled, or paused.
- [OK] `_normalize_contact(self)` - Strip contact and drop invalid email contacts.
- [OK] `_normalize_discord_id(cls, value)` - Validate Discord snowflake IDs; invalid values become empty.
- [OK] `_normalize_discord_username(cls, value)` - Trim and bound Discord username length for on-disk storage.
- [OK] `_normalize_email(cls, value)` - Drop invalid email strings to empty for strict account envelopes.
- [OK] `_normalize_oauth_identities(cls, value)` - Persist only supported provider subjects, never OAuth access tokens.
- [OK] `_normalize_password_hash(cls, value)` - Keep only bounded MHM password-hash strings; plaintext is never valid.
- [OK] `_normalize_timezone(cls, value)` - Keep only IANA timezone names known to pytz when available.
- [OK] `_require_updated_at(cls, value)` - Require updated_at on an account envelope to be a full timestamp.
- [OK] `_require_updated_at(cls, value)` - Require updated_at on a context envelope to be a full timestamp.
- [OK] `_strict_conversation_memory_flag(cls, value)` - Accept only an explicit boolean for the saved conversation-memory choice.
- [OK] `_valid_days(cls, value)` - Filter schedule days to the allowed set, defaulting to ALL.
- [OK] `_valid_time(cls, value)` - Normalize schedule period times to HH:MM or 00:00 when invalid.
- [MISSING] `_validate_categories(cls, value)` - No description
- [MISSING] `_validate_created_at(cls, value)` - No description
- [MISSING] `_validate_dob(cls, value)` - No description
- [OK] `_validate_envelope(model_cls, data)` - Validate ``data`` against a profile v2 envelope model and return JSON-safe output.
- [OK] `_validate_full_timestamp(value)` - Require canonical full timestamp strings for v2 envelope metadata fields.
- [OK] `_validate_interaction_id(cls, value)` - Bound the stable identifier used by self-service conversation controls.
- [MISSING] `_validate_optional_billing_timestamp(cls, value)` - No description
- [MISSING] `_validate_optional_timestamps(cls, value)` - No description
- [MISSING] `_validate_tags(cls, value)` - No description
- [MISSING] `_validate_timestamp(cls, value)` - No description
- [MISSING] `_validate_updated_at(cls, value)` - No description
- [MISSING] `_validate_updated_at(cls, value)` - No description
- [MISSING] `_validate_updated_at(cls, value)` - No description
- [MISSING] `_validate_updated_at(cls, value)` - No description
- [OK] `validate_account_v2_document(data)` - Validate a v2 account.json envelope.
- [OK] `validate_chat_interactions_v2_document(data)` - Validate a v2 chat_interactions.json envelope.
- [OK] `validate_context_v2_document(data)` - Validate a v2 user_context.json envelope.
- [OK] `validate_preferences_v2_document(data)` - Validate a v2 preferences file envelope.
- [OK] `validate_schedules_v2_document(data)` - Validate a v2 schedules.json envelope (``categories`` wrapper).
- [OK] `validate_tags_v2_document(data)` - Validate a v2 tags.json envelope.
**Classes:**
- [MISSING] `AccountV2EnvelopeModel` - No description
  - [OK] `AccountV2EnvelopeModel._normalize_discord_id(cls, value)` - Validate Discord snowflake IDs; invalid values become empty.
  - [OK] `AccountV2EnvelopeModel._normalize_discord_username(cls, value)` - Trim and bound Discord username length for on-disk storage.
  - [OK] `AccountV2EnvelopeModel._normalize_email(cls, value)` - Drop invalid email strings to empty for strict account envelopes.
  - [OK] `AccountV2EnvelopeModel._normalize_oauth_identities(cls, value)` - Persist only supported provider subjects, never OAuth access tokens.
  - [OK] `AccountV2EnvelopeModel._normalize_password_hash(cls, value)` - Keep only bounded MHM password-hash strings; plaintext is never valid.
  - [OK] `AccountV2EnvelopeModel._normalize_timezone(cls, value)` - Keep only IANA timezone names known to pytz when available.
  - [OK] `AccountV2EnvelopeModel._require_updated_at(cls, value)` - Require updated_at on an account envelope to be a full timestamp.
  - [MISSING] `AccountV2EnvelopeModel._validate_created_at(cls, value)` - No description
  - [MISSING] `AccountV2EnvelopeModel._validate_optional_billing_timestamp(cls, value)` - No description
- [MISSING] `CategoryScheduleV2Model` - No description
- [MISSING] `ChannelV2Model` - No description
  - [OK] `ChannelV2Model._normalize_contact(self)` - Strip contact and drop invalid email contacts.
- [MISSING] `ChatInteractionV2Model` - No description
  - [OK] `ChatInteractionV2Model._validate_interaction_id(cls, value)` - Bound the stable identifier used by self-service conversation controls.
  - [MISSING] `ChatInteractionV2Model._validate_timestamp(cls, value)` - No description
- [MISSING] `ChatInteractionsV2EnvelopeModel` - No description
  - [MISSING] `ChatInteractionsV2EnvelopeModel._validate_updated_at(cls, value)` - No description
- [MISSING] `ContextV2EnvelopeModel` - No description
  - [OK] `ContextV2EnvelopeModel._require_updated_at(cls, value)` - Require updated_at on a context envelope to be a full timestamp.
  - [MISSING] `ContextV2EnvelopeModel._validate_dob(cls, value)` - No description
  - [MISSING] `ContextV2EnvelopeModel._validate_optional_timestamps(cls, value)` - No description
- [MISSING] `CustomFieldsV2Model` - No description
- [MISSING] `FeaturesV2Model` - No description
  - [OK] `FeaturesV2Model._coerce_flag(cls, value)` - Normalize feature flag inputs to enabled/disabled literals.
  - [OK] `FeaturesV2Model._coerce_google_health(cls, value)` - Normalize google_health to enabled, disabled, or paused.
- [OK] `HealthPersonalizationModel` - Independent opt-outs; the account health feature remains authoritative.
- [MISSING] `PeriodV2Model` - No description
  - [OK] `PeriodV2Model._valid_days(cls, value)` - Filter schedule days to the allowed set, defaulting to ALL.
  - [OK] `PeriodV2Model._valid_time(cls, value)` - Normalize schedule period times to HH:MM or 00:00 when invalid.
- [MISSING] `PreferencesV2EnvelopeModel` - No description
  - [OK] `PreferencesV2EnvelopeModel._strict_conversation_memory_flag(cls, value)` - Accept only an explicit boolean for the saved conversation-memory choice.
  - [MISSING] `PreferencesV2EnvelopeModel._validate_categories(cls, value)` - No description
  - [MISSING] `PreferencesV2EnvelopeModel._validate_updated_at(cls, value)` - No description
- [MISSING] `SchedulesV2EnvelopeModel` - No description
  - [MISSING] `SchedulesV2EnvelopeModel._validate_updated_at(cls, value)` - No description
- [MISSING] `TagsMetadataV2Model` - No description
- [MISSING] `TagsV2EnvelopeModel` - No description
  - [MISSING] `TagsV2EnvelopeModel._validate_tags(cls, value)` - No description
  - [MISSING] `TagsV2EnvelopeModel._validate_updated_at(cls, value)` - No description

#### `core/resource_paths.py`
**Functions:**
- [OK] `shipped_resource_path()` - Return a path below the installed ``resources`` package.
- [OK] `shipped_style_path(filename)` - Return one installed Qt style file.
- [OK] `shipped_website_path()` - Return the root containing the installed browser assets.

#### `core/response_tracking.py`
**Functions:**
- [OK] `_chat_memory_revision(items)` - Hash the full saved conversation to reject stale self-service mutations.
- [OK] `_get_response_log_filename(response_type)` - Get the filename for a response log type.
- [MISSING] `_get_response_timestamp_for_sorting(item)` - No description
- [OK] `_invalidate_chat_context(user_id)` - Remove cached and in-process context derived from the changed conversation.
- [OK] `_replace_chat_interactions(user_id, interactions)` - Persist a complete per-user conversation list through the core storage API.
- [OK] `clear_chat_memory(user_id)` - Erase canonical chat interactions and invalidate their derived AI state.
- [OK] `conversation_memory_enabled(user_id)` - Read the account's persistent conversation-memory choice; old accounts default on.
- [OK] `get_recent_chat_interactions(user_id, limit)` - Get recent chat interactions for a user.
- [OK] `get_recent_responses(user_id, response_type, limit)` - Get recent responses for a user.
- [OK] `get_user_info_for_tracking(user_id)` - Get user information for response tracking.
- [OK] `is_automated_messages_enabled(user_id)` - Check if automated outbound messages are enabled for a user.
- [OK] `list_chat_memory(user_id)` - Return all editable saved turns and a revision for safe concurrent changes.
- [OK] `store_chat_interaction(user_id, user_message, ai_response, context_used)` - Store a chat interaction between user and AI.
- [OK] `store_user_response(user_id, response_data, response_type)` - Store a generic user response, delegating check-ins to the check-in domain.
- [OK] `track_user_response(user_id, category, response_data)` - Track a user's response to a message.
- [OK] `update_chat_memory(user_id, interaction_id)` - Edit or delete one owned conversation turn if its snapshot is still current.

#### `core/schedule_document_defaults.py`
**Functions:**
- [OK] `ensure_all_categories_have_schedules(user_id, suppress_logging)` - Ensure all categories in user preferences have corresponding schedules.
- [OK] `ensure_category_has_default_schedule(user_id, category)` - Ensure a category has default schedule periods if it doesn't exist.

#### `core/schedule_period_normalize.py`
**Functions:**
- [OK] `_normalize_period_fields(period_data)` - Rename start/end keys to start_time/end_time and drop extra period fields.
- [OK] `category_uses_all_day_window(category)` - All-day windows belong to message categories, not tasks or check-ins.
- [OK] `create_default_schedule_periods(category)` - Create default schedule periods for a new category.
- [OK] `migrate_legacy_schedules_structure(schedules_data)` - Normalize category maps to ``{category: {periods: ...}}`` with v2 period fields.

#### `core/schedule_runtime.py`
**Functions:**
- [OK] `_load_schedule_category_map(user_id)` - Return the category->periods map from get_user_data, envelope or flat.
- [MISSING] `add_schedule_period(category, period_name, start_time, end_time, scheduler_manager)` - No description
- [OK] `clear_schedule_periods_cache(user_id, category)` - Clear the schedule periods cache for a specific user/category or all.
- [OK] `delete_schedule_period(category, period_name, scheduler_manager)` - Delete a schedule period from a category.

Args:
    category: The schedule category
    period_name: The name of the period to delete
    scheduler_manager: Optional scheduler manager for rescheduling (default: None)
- [MISSING] `edit_schedule_period(category, period_name, new_start_time, new_end_time, scheduler_manager)` - No description
- [OK] `get_current_day_names()` - Returns the name of the current day plus 'ALL' for universal day messages.
- [OK] `get_current_time_periods_with_validation(user_id, category)` - Returns the current active time periods for a user and category.
If no active period is found, defaults to the first available period.
- [OK] `get_period_data__time_12h_display_to_24h(hour_12, minute, is_pm)` - Convert 12-hour display format to 24-hour time string.

Args:
    hour_12 (int): Hour in 12-hour format (1-12)
    minute (int): Minute (0-59)
    is_pm (bool): True if PM, False if AM

Returns:
    str: Time in 24-hour format (HH:MM)
- [OK] `get_period_data__time_24h_to_12h_display(time_24h)` - Convert 24-hour time string (HH:MM) to 12-hour display format.

Args:
    time_24h (str): Time in 24-hour format (e.g., "14:30")

Returns:
    tuple: (hour_12, minute, is_pm) where:
        - hour_12 (int): Hour in 12-hour format (1-12)
        - minute (int): Minute (0-59)
        - is_pm (bool): True if PM, False if AM
- [OK] `get_period_data__validate_and_format_time(time_str)` - Validate and format a time string to HH:MM format.

Args:
    time_str: Time string to validate and format

Returns:
    str: Formatted time string in HH:MM format

Raises:
    ValueError: If the time format is invalid
- [OK] `get_schedule_days(user_id, category)` - Get the schedule days for a user and category.

Args:
    user_id: The user ID
    category: The schedule category

Returns:
    list: List of days for the schedule, defaults to all days of the week
- [OK] `get_schedule_time_periods(user_id, category)` - Get schedule time periods for a specific user and category (new format).
- [OK] `get_user_info_for_schedule_runtime(user_id)` - Get user info for schedule management operations.
- [OK] `is_schedule_period_active(user_id, category, period_name)` - Check if a schedule period is currently active.

Args:
    user_id: The user ID
    category: The schedule category
    period_name: The name of the period to check

Returns:
    bool: True if the period is active, False otherwise (defaults to True if field is missing)
- [OK] `set_schedule_days(user_id, category, days)` - Set the schedule days for a user and category.

Args:
    user_id: The user ID
    category: The schedule category
    days: List of days to set for the schedule
- [OK] `set_schedule_period_active(user_id, category, period_name, active)` - Set whether a schedule period is active or inactive.

Args:
    user_id: The user ID
    category: The schedule category
    period_name: The name of the period to modify
    active: Whether the period should be active (default: True)

Returns:
    bool: True if the period was found and updated, False otherwise
- [OK] `set_schedule_periods(user_id, category, periods_dict)` - Replace all schedule periods for a category with the given dict (period_name: {active, days, start_time, end_time}).
- [OK] `sort_key(item)` - Generate a sort key for schedule period items.

Args:
    item: Tuple of (period_name, period_data) from schedule periods dict

Returns:
    Tuple of (priority, start_time_obj) where priority determines position
    (ALL periods get highest priority to appear last)

#### `core/schedule_utilities.py`
**Functions:**
- [OK] `get_active_schedules(schedules)` - Get list of currently active schedule periods.

Args:
    schedules: Dictionary containing schedule periods

Returns:
    list: List of active schedule period names
- [OK] `get_current_active_schedules(schedules, current_time)` - Get list of schedule periods that are currently active based on time and day.
- [OK] `is_schedule_active(schedule_data, current_time)` - Check if a schedule period is currently active based on time and day.

Args:
    schedule_data: Dictionary containing schedule period data
    current_time: Current time to check against (defaults to now)

Returns:
    bool: True if the schedule is active, False otherwise

#### `core/service.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the MHM backend service.

Sets up communication manager, scheduler manager, and registers emergency shutdown handler.
- [OK] `_check_and_fix_logging__check_recent_activity_timestamps(self, recent_content)` - Check if there's any recent activity within the last 5 minutes using timestamp patterns.
- [OK] `_check_and_fix_logging__ensure_log_file_exists(self)` - Ensure the log file exists, creating it if necessary.
- [OK] `_check_and_fix_logging__force_restart_logging_system(self)` - Force restart the logging system and update the global logger.
- [OK] `_check_and_fix_logging__read_recent_log_content(self)` - Read the last 1000 characters from the log file to check for recent activity.
- [OK] `_check_and_fix_logging__test_logging_functionality(self, test_message)` - Test if logging functionality works by writing a test message and flushing handlers.
- [OK] `_check_and_fix_logging__verify_test_message_present(self, recent_content, test_message, test_timestamp)` - Check if our test message or recent timestamp patterns are present in log content.
- [OK] `_cleanup_request_file_after_process(self, request_file, filename, request_type_label)` - Remove a processed request file and log. Shared by test message and reschedule request flows.
- [OK] `_cleanup_test_message_requests__get_base_directory(self)` - Get the base directory for test message request files.
- [OK] `_cleanup_test_message_requests__remove_request_file(self, request_file, filename)` - Remove a single test message request file with proper error handling.
- [OK] `_collect_service_status_metrics(self, loop_minutes)` - Collect coarse health metrics for periodic service logs.
- [OK] `_emergency_shutdown_from_atexit()` - Backup shutdown registered once per process; targets the most recently constructed service.
- [OK] `_get_checkin_first_question(self, user_id)` - Get the first question that will be asked in the check-in.
- [OK] `_get_service_request_base_directory(self)` - Project root directory used for request-file flows (flags, responses).
- [OK] `_has_any_request_files(self, base_dir)` - Quick check if any request files exist (optimization to avoid full scan when not needed).
- [OK] `_log_discord_connectivity_health(self)` - Log connectivity diagnostics for Discord channel health.
- [OK] `_log_hourly_service_status(self, loop_minutes)` - Log periodic service metrics and channel-health diagnostics.
- [OK] `_request_shutdown(self)` - Mark the service loop for shutdown after a request-file signal.
- [OK] `_service_request_context_for_base(self, base_dir)` - Build a request context rooted at a specific request-file directory.
- [OK] `_start_file_auditor_optional()` - Start developer file-auditor tooling; failures are non-fatal for the service.
- [OK] `_write_checkin_response(self, user_id, first_question)` - Write the first check-in question to a response file for the UI to read.
- [OK] `check_and_fix_logging(self)` - Check if logging is working and restart if needed
- [OK] `check_checkin_prompt_requests(self)` - Check for and process check-in prompt request files from admin panel
- [OK] `check_reschedule_requests(self)` - Check for and process reschedule request files from UI
- [OK] `check_task_reminder_requests(self)` - Check for and process task reminder request files from admin panel
- [OK] `check_test_message_requests(self)` - Check for and process test message request files from admin panel
- [OK] `cleanup_reschedule_requests(self)` - Clean up any remaining reschedule request files
- [OK] `cleanup_test_message_requests(self)` - Clean up any remaining test message request files
- [OK] `emergency_shutdown(self)` - Emergency shutdown invoked via signal handling or the process-wide atexit hook.
- [OK] `get_scheduler_manager()` - Return the process SchedulerManager via the scheduler runtime handle.

Prefer ``scheduler.runtime_access.get_scheduler_manager`` for new call sites.
- [OK] `init_service_runtime()` - Configure logging, component loggers, and optional developer tooling once per process.

Call from service entry points (``MHMService`` construction / ``start()``) instead of running
``setup_logging()`` at ``core.service`` import time.
- [OK] `initialize_paths(self)` - Initialize and verify required file paths for the service.

Includes log files, user data directories, and on-disk message library
files. Source-specific personalized categories are AI-generated and have
no library file, so they are skipped.

Returns:
    List[str]: List of all initialized file paths
- [OK] `main()` - Main entry point for the MHM backend service.

Creates and starts the service, handling initialization errors and graceful shutdown.
- [OK] `run_service_loop(self)` - Keep the service running until shutdown is requested
- [OK] `shutdown(self)` - Gracefully shutdown the service
- [OK] `signal_handler(self, signum, _frame)` - Handle shutdown signals for graceful service termination.

Args:
    signum: Signal number
    _frame: Current stack frame (unused; required by signal handler protocol)
- [OK] `start(self)` - Start the MHM backend service.

Initializes communication channels, scheduler, and begins the main service loop.
Sets up signal handlers for graceful shutdown.
- [OK] `start_web_gateway(self)` - Start the account website alongside the existing background service.
- [OK] `to_service_request_context(self)` - Build the request-file context used by service request helpers.
- [OK] `validate_configuration(self)` - Validate all configuration settings before starting the service.
**Classes:**
- [MISSING] `MHMService` - No description
  - [OK] `MHMService.__init__(self)` - Initialize the MHM backend service.

Sets up communication manager, scheduler manager, and registers emergency shutdown handler.
  - [OK] `MHMService._check_and_fix_logging__check_recent_activity_timestamps(self, recent_content)` - Check if there's any recent activity within the last 5 minutes using timestamp patterns.
  - [OK] `MHMService._check_and_fix_logging__ensure_log_file_exists(self)` - Ensure the log file exists, creating it if necessary.
  - [OK] `MHMService._check_and_fix_logging__force_restart_logging_system(self)` - Force restart the logging system and update the global logger.
  - [OK] `MHMService._check_and_fix_logging__read_recent_log_content(self)` - Read the last 1000 characters from the log file to check for recent activity.
  - [OK] `MHMService._check_and_fix_logging__test_logging_functionality(self, test_message)` - Test if logging functionality works by writing a test message and flushing handlers.
  - [OK] `MHMService._check_and_fix_logging__verify_test_message_present(self, recent_content, test_message, test_timestamp)` - Check if our test message or recent timestamp patterns are present in log content.
  - [OK] `MHMService._cleanup_request_file_after_process(self, request_file, filename, request_type_label)` - Remove a processed request file and log. Shared by test message and reschedule request flows.
  - [OK] `MHMService._cleanup_test_message_requests__get_base_directory(self)` - Get the base directory for test message request files.
  - [OK] `MHMService._cleanup_test_message_requests__remove_request_file(self, request_file, filename)` - Remove a single test message request file with proper error handling.
  - [OK] `MHMService._collect_service_status_metrics(self, loop_minutes)` - Collect coarse health metrics for periodic service logs.
  - [OK] `MHMService._get_checkin_first_question(self, user_id)` - Get the first question that will be asked in the check-in.
  - [OK] `MHMService._get_service_request_base_directory(self)` - Project root directory used for request-file flows (flags, responses).
  - [OK] `MHMService._has_any_request_files(self, base_dir)` - Quick check if any request files exist (optimization to avoid full scan when not needed).
  - [OK] `MHMService._log_discord_connectivity_health(self)` - Log connectivity diagnostics for Discord channel health.
  - [OK] `MHMService._log_hourly_service_status(self, loop_minutes)` - Log periodic service metrics and channel-health diagnostics.
  - [OK] `MHMService._request_shutdown(self)` - Mark the service loop for shutdown after a request-file signal.
  - [OK] `MHMService._service_request_context_for_base(self, base_dir)` - Build a request context rooted at a specific request-file directory.
  - [OK] `MHMService._write_checkin_response(self, user_id, first_question)` - Write the first check-in question to a response file for the UI to read.
  - [OK] `MHMService.check_and_fix_logging(self)` - Check if logging is working and restart if needed
  - [OK] `MHMService.check_checkin_prompt_requests(self)` - Check for and process check-in prompt request files from admin panel
  - [OK] `MHMService.check_reschedule_requests(self)` - Check for and process reschedule request files from UI
  - [OK] `MHMService.check_task_reminder_requests(self)` - Check for and process task reminder request files from admin panel
  - [OK] `MHMService.check_test_message_requests(self)` - Check for and process test message request files from admin panel
  - [OK] `MHMService.cleanup_reschedule_requests(self)` - Clean up any remaining reschedule request files
  - [OK] `MHMService.cleanup_test_message_requests(self)` - Clean up any remaining test message request files
  - [OK] `MHMService.emergency_shutdown(self)` - Emergency shutdown invoked via signal handling or the process-wide atexit hook.
  - [OK] `MHMService.initialize_paths(self)` - Initialize and verify required file paths for the service.

Includes log files, user data directories, and on-disk message library
files. Source-specific personalized categories are AI-generated and have
no library file, so they are skipped.

Returns:
    List[str]: List of all initialized file paths
  - [OK] `MHMService.run_service_loop(self)` - Keep the service running until shutdown is requested
  - [OK] `MHMService.shutdown(self)` - Gracefully shutdown the service
  - [OK] `MHMService.signal_handler(self, signum, _frame)` - Handle shutdown signals for graceful service termination.

Args:
    signum: Signal number
    _frame: Current stack frame (unused; required by signal handler protocol)
  - [OK] `MHMService.start(self)` - Start the MHM backend service.

Initializes communication channels, scheduler, and begins the main service loop.
Sets up signal handlers for graceful shutdown.
  - [OK] `MHMService.start_web_gateway(self)` - Start the account website alongside the existing background service.
  - [OK] `MHMService.to_service_request_context(self)` - Build the request-file context used by service request helpers.
  - [OK] `MHMService.validate_configuration(self)` - Validate all configuration settings before starting the service.

#### `core/service_requests.py`
**Functions:**
- [OK] `_as_context(context_or_service)` - Normalize explicit contexts and context-capable service wrappers to one shape.
- [OK] `_cleanup_matching_request_files(base_path, predicate, label)` - Remove request files matching a predicate while continuing after per-file failures.
- [OK] `_discover_flag_request_files(base_dir, name_prefix)` - List `.flag` request files under base_dir whose names start with name_prefix.
- [OK] `_get_recipient_for_service(delivery, user_id, messaging_service, preferences)` - Resolve a recipient through the public delivery port.
- [OK] `_write_response_file(response_file, response_data)` - Write a service response flag file as indented JSON.
- [MISSING] `check_checkin_prompt_requests(context)` - No description
- [MISSING] `check_reschedule_requests(context)` - No description
- [MISSING] `check_task_reminder_requests(context)` - No description
- [OK] `check_test_message_requests(context)` - TEST: Check Message Requests
- [MISSING] `cleanup_request_file_after_process(request_file, filename, request_type_label)` - No description
- [MISSING] `cleanup_reschedule_requests(context)` - No description
- [OK] `cleanup_test_message_requests(context)` - TEST: Cleanup Message Requests
- [OK] `create_reschedule_request(user_id, category, source)` - Create a reschedule request flag that the running service will process.

Args:
    user_id: User whose schedule should be recalculated.
    category: Message category to reschedule.
    source: Diagnostic source metadata for the request.

Returns:
    True when the request file was written. False when the service is not
    currently running or the write fails.
- [MISSING] `discover_reschedule_request_files(base_dir)` - No description
- [OK] `discover_test_message_request_files(base_dir)` - TEST: Discover Message Request Files
- [MISSING] `get_checkin_first_question(user_id)` - No description
- [OK] `get_repo_base_directory()` - Project root (parent of ``core/``).
- [MISSING] `handle_reschedule_request_processing_error(request_file, filename, error)` - No description
- [OK] `handle_test_message_request_processing_error(request_file, filename, error)` - TEST: Handle Message Request Processing Error
- [MISSING] `has_any_request_files(base_dir)` - No description
- [OK] `is_test_message_request_filename(filename)` - TEST: Is Message Request Filename
- [MISSING] `parse_reschedule_request_file(request_file)` - No description
- [OK] `parse_test_message_request_file(request_file)` - TEST: Parse Message Request File
- [OK] `process_all_requests(context)` - Process pending UI/headless request flags (non-shutdown).
- [OK] `process_pending_file_requests(context)` - Process request-flag files when any ``.flag`` exists under the repo root.
- [OK] `process_shutdown_request(context, shutdown_file)` - Return True when shutdown was requested and the main loop should stop.
- [MISSING] `process_valid_reschedule_request(context, request_data)` - No description
- [OK] `process_valid_test_message_request(context, request_data)` - TEST: Process Valid Message Request
- [OK] `remove_single_test_message_request_file(request_file, filename)` - TEST: Remove Single Message Request File
- [MISSING] `validate_reschedule_request_data(context, request_data, filename)` - No description
- [OK] `validate_test_message_request_data(request_data, filename)` - TEST: Validate Message Request Data
- [MISSING] `write_checkin_response(user_id, first_question)` - No description
- [MISSING] `write_request_failure_response(base_dir, request_filename, request_type, error)` - No description
- [OK] `write_test_message_response(user_id, category, message)` - TEST: Write Message Response
**Classes:**
- [MISSING] `ServiceRequestContext` - No description

#### `core/service_utilities.py`
**Functions:**
- [OK] `__init__(self, interval)` - Initialize the throttler with a specified interval.

Args:
    interval: Time interval in seconds between allowed operations
- [OK] `_is_service_process_type_running(process_flag)` - Return True when any known service process has the requested flag.
- [OK] `get_flags_dir()` - Get the directory for service flag files.
- [OK] `get_service_processes()` - Get detailed information about all MHM service processes
- [OK] `is_headless_service_running()` - Check if a headless MHM service is currently running
- [OK] `is_service_running()` - Check if the MHM service is currently running
- [OK] `is_ui_service_running()` - Check if a UI-managed MHM service is currently running
- [OK] `should_run(self)` - Check if enough time has passed since the last run to allow another execution.

IMPORTANT:
- Uses monotonic time (safe for measuring intervals).
- Does NOT update last_run when returning False.
**Classes:**
- [OK] `Throttler` - A utility class for throttling operations based on time intervals.

Prevents operations from running too frequently by tracking the last execution time.
  - [OK] `Throttler.__init__(self, interval)` - Initialize the throttler with a specified interval.

Args:
    interval: Time interval in seconds between allowed operations
  - [OK] `Throttler.should_run(self)` - Check if enough time has passed since the last run to allow another execution.

IMPORTANT:
- Uses monotonic time (safe for measuring intervals).
- Does NOT update last_run when returning False.

#### `core/sms_enrollment.py`
**Functions:**
- [OK] `begin_sms_enrollment(phone, consent, owner)` - Prepare a code the owner must text from the requested number.
- [OK] `connect_sms(user_id, phone, token, consent, owner)` - Save a verified phone and consent without changing the preferred channel.
- [OK] `sms_available()` - Report whether the operator configured live SMS.
- [OK] `sms_user_for_phone(phone, require_paid)` - Recheck account state and saved phone on every outbound or inbound operation.

#### `core/tags.py`
**Functions:**
- [OK] `_load_default_tags_from_resources()` - Load default tags from resources/default_tags.json.

Returns:
    List of default tag strings, empty list if file not found or invalid
- [OK] `_modify_user_tag_list(user_id, tag)` - Add or remove a tag in the user's tag list. Shared helper for add/remove.

Validates and normalizes tag, loads tags, applies add/remove, saves.
Returns True on success or when no change was needed (already present/absent).
- [OK] `_persist_tags_to_disk(user_id, tags_data)` - Write tags through the profile v2 wrap path (shared by lazy init and save).
- [OK] `add_user_tag(user_id, tag)` - Add a tag to user's tag list (lazy initialization).

Args:
    user_id: User ID
    tag: Tag to add

Returns:
    True if successful, False otherwise
- [OK] `ensure_tags_initialized(user_id)` - Ensure tags.json is initialized for a user (lazy creation).
This is called when tasks are enabled or when the first notebook entry is created,
whichever happens first. Safe to call multiple times.

Args:
    user_id: User ID
- [OK] `ensure_user_dir_for_tags(user_id)` - Ensure user directory exists for tags (lazy creation).
Tags are stored as tags.json in the root user directory, like checkins.json and schedules.json.

Args:
    user_id: User ID

Returns:
    Path to user directory, or None if failed
- [OK] `get_default_tags()` - Return the normalized default tags used for new accounts.
- [OK] `get_user_tags(user_id)` - Get list of user's tags (lazy initialization).

Args:
    user_id: User ID

Returns:
    List of normalized tag strings
- [OK] `load_user_tags(user_id)` - Load user tags data from tags.json (lazy initialization).
Creates directory and file with default tags if they don't exist.

Args:
    user_id: User ID

Returns:
    Dictionary with tags data: {'tags': [...], 'metadata': {...}}
- [OK] `normalize_tag(tag)` - Normalizes a single tag by stripping whitespace, lowercasing, and optionally removing a leading '#'.
- [OK] `normalize_tags(tags)` - Normalizes a list of tags and removes duplicates.
- [OK] `parse_tags_from_text(text)` - Extracts tags (e.g., #tag, key:value) from a text string and returns the cleaned text and normalized tags.
- [OK] `remove_user_tag(user_id, tag)` - Remove a tag from user's tag list.

Args:
    user_id: User ID
    tag: Tag to remove

Returns:
    True if successful, False otherwise
- [OK] `save_user_tags(user_id, tags_data)` - Save user tags data to tags.json (lazy initialization).
Tags are now registered in USER_DATA_LOADERS, so this function can be called
directly or through save_user_data().

Args:
    user_id: User ID
    tags_data: Dictionary with tags data

Returns:
    True if successful, False otherwise
- [OK] `validate_tag(tag)` - Validates a single normalized tag for length and allowed characters.
Raises ValidationError if invalid.

#### `core/time_format_constants.py`

#### `core/time_utilities.py`
**Functions:**
- [OK] `_guard(operation, default_return)` - Log failures and return default_return (mirrors handle_errors defaults for time ops).
- [OK] `decorator(func)` - Wrap ``func`` so failures are logged and ``default_return`` is used.
- [OK] `format_datetime_for_ai_prompt(dt)` - Format a datetime for product-AI context (weekday, date, and time).
- [OK] `format_time_compact_hour_minute(dt)` - Format a datetime as HHMM for compact identifiers.
- [OK] `format_time_tuple(time_tuple, fmt)` - Format a time tuple using a provided format string.
- [OK] `format_timestamp(dt, fmt)` - Format a datetime using a provided format string. Returns "" for None.
- [OK] `load_and_localize_datetime(datetime_str, timezone_str)` - Parse a canonical minute or second timestamp and localize it to a timezone.

This helper is scheduler-facing: callers pass the persisted
``TIMESTAMP_MINUTE`` or ``TIMESTAMP_FULL`` shape and receive an aware datetime, or None
when the timestamp/timezone is invalid.
- [OK] `now_datetime_full()` - Current local-naive datetime with second precision matching TIMESTAMP_FULL.

This is the canonical replacement for datetime.now() in places that need a
datetime object (arithmetic/comparisons) rather than a formatted string.
- [OK] `now_datetime_utc()` - Current timezone-aware UTC datetime with second precision.
- [OK] `now_timestamp_filename()` - Current local timestamp formatted with TIMESTAMP_FILENAME.
- [OK] `now_timestamp_full()` - Current local timestamp formatted with TIMESTAMP_FULL.
- [OK] `now_timestamp_minute()` - Current local timestamp formatted with TIMESTAMP_MINUTE.
- [OK] `now_timestamp_utc_iso()` - Current timezone-aware UTC timestamp in ISO 8601 form.
- [OK] `parse_date_and_time_minute(date_str, time_str)` - Parse a DATE_ONLY + TIME_ONLY_MINUTE combination into a datetime.
Returns None on invalid input.
- [OK] `parse_date_only(value)` - Parse DATE_ONLY (date at 00:00). Returns None on invalid input.
- [OK] `parse_flexible_date_only(value)` - Parse common user-entered date variants into YYYY-MM-DD.

Accepts YYYY-MM-DD, YYYY/MM/DD, and YYYY MM DD (month/day may be 1-2 digits).
Returns None when the input is not a recognizable date.
- [OK] `parse_time_only_minute(value)` - Parse TIME_ONLY_MINUTE.
Note: datetime.strptime() will produce a datetime with a default date (1900-01-01).
Returns None on invalid input.
- [OK] `parse_timestamp(value)` - Parse a timestamp string using an allowed set of formats.
Returns None if no allowed format matches.

Use this only when multiple inputs are expected.
Prefer parse_timestamp_full / parse_timestamp_minute for critical state.
- [OK] `parse_timestamp_full(value)` - Parse TIMESTAMP_FULL. Returns None on invalid input.
- [OK] `parse_timestamp_minute(value)` - Parse TIMESTAMP_MINUTE. Returns None on invalid input.
- [OK] `timestamp_sort_key_from_dict(item, field)` - Return a float sort key from a dict timestamp field (parse_timestamp_full).

Used by check-ins, messages, and response-tracking list sorts.
- [OK] `wrapper()` - Run the wrapped time helper; log and return the guard default on failure.
**Classes:**
- [OK] `InvalidTimeFormatError` - Exception raised when a scheduler timestamp or timezone cannot be parsed.

#### `core/ui_management.py`
**Functions:**
- [OK] `_number_after_prefix(name, prefix)` - Extract integer after prefix in name, or None.
- [OK] `_number_from_regex(name, pattern)` - Extract first capture group as int from name using regex, or None.
- [OK] `find_lowest_available_period_number(period_items, number_from_item)` - Return the smallest integer >= 2 not used in period names.

Args:
    period_items: List of period-like objects.
    number_from_item: Callable that takes an item and returns the
        number extracted from its name if it matches the pattern, else None.

Returns:
    Lowest available number (>= 2).
- [OK] `period_name_for_display(period_name, category)` - Convert period name to display format using existing logic.

Args:
    period_name: The period name to convert
    category: The category (tasks, checkin, or schedule category)

Returns:
    Display-formatted period name
- [OK] `period_name_for_storage(display_name, category)` - Convert display period name to storage format.

Args:
    display_name: The display-formatted period name
    category: The category (tasks, checkin, or schedule category)

Returns:
    Storage-formatted period name (preserve original case)

#### `core/user_identity.py`
**Functions:**
- [OK] `account_contact_label(account)` - Return the first useful contact label from an account document.
- [OK] `user_display_label(user_id, account, context)` - Return preferred name, contact label, or the canonical UUID for display.

#### `core/user_lifecycle.py`
**Functions:**
- [OK] `__enter__(self)` - Acquire the selected user's lock before lifecycle-sensitive work.
- [OK] `__exit__(self, _exc_type, _exc_value, _traceback)` - Release the lock and allow exceptions from the protected operation through.
- [OK] `__init__(self, user_id)` - Special Python method
- [OK] `is_user_deleted(user_id)` - Report whether this process has completed deletion for the account ID.
- [OK] `mark_user_created(user_id)` - Clear the process-local deletion guard after a new account is created.
- [OK] `mark_user_deleted(user_id)` - Block stale in-process work from recreating the deleted account's conversation files.
- [OK] `user_lifecycle_lock(user_id)` - Return a context manager for one account's lifecycle lock.
**Classes:**
- [OK] `_UserLifecycleContext` - Acquire and release one account's reentrant lifecycle lock.
  - [OK] `_UserLifecycleContext.__enter__(self)` - Acquire the selected user's lock before lifecycle-sensitive work.
  - [OK] `_UserLifecycleContext.__exit__(self, _exc_type, _exc_value, _traceback)` - Release the lock and allow exceptions from the protected operation through.
  - [OK] `_UserLifecycleContext.__init__(self, user_id)` - Special Python method

#### `core/user_lookup.py`
**Functions:**
- [MISSING] `_get_user_id_by_identifier__by_chat_id(chat_id)` - No description
- [OK] `_scan_user_accounts_for_field(field_name, value, label)` - Fallback directory scan for account fields not found in user_index.json.
- [OK] `get_user_id_by_identifier(identifier)` - Get user ID by canonical UUID or an email, Discord ID, or phone number.

#### `core/user_management.py`
**Functions:**
- [OK] `_users_dir_for_listing()` - Resolve the directory that contains per-user folders (each with account.json).

- Behavior tests patch ``core.config.USER_INFO_DIR_PATH`` to a custom tree; we must
  honor that (users live directly under that path).
- Under pytest-xdist, ``core`` may be imported before ``MHM_TESTING=1`` is visible,
  so ``USER_INFO_DIR_PATH`` can still match the import-time default while the real
  test data lives under ``TEST_DATA_DIR/users``. When the configured path still
  equals ``Path(BASE_DATA_DIR) / "users"`` from that import, prefer the runtime
  default under testing.

Returns None if path resolution fails (caller treats as no users dir).
- [OK] `create_new_user(user_data)` - Create a new user with the new data structure.
- [OK] `get_all_user_ids()` - Get all user IDs from the system.
- [OK] `get_user_categories(user_id)` - Get user's message categories using centralized data access.

#### `core/web_account_service.py`
**Functions:**
- [OK] `__init__(self, accounts, test_mailer, mailer, origin, proxy_secret, clock, local, challenges, sessions, limits, verification_lock, settings_lock, health_lock, discord_link_lock, oauth_link_lock, billing_lock, discord_states, oauth_states, health_connecting, discord_identity, oauth_identity, billing)` - Remember the account store and in-memory session state for this process.
- [OK] `_account_features(account)` - Return the feature-flag map from an account envelope or nested document.
- [OK] `_apply_billing_event(self, event_type, event_id, payload, subscription_id)` - Apply one current snapshot without reviving an obsolete subscription.
- [OK] `_billing_subscription_id(self, event_type, payload)` - Return the Subscription identifier carried by a supported snapshot event.
- [OK] `_billing_target(self, event_type, payload, subscription)` - Resolve a signed Stripe event to exactly one canonical MHM account.
- [OK] `_feature_enabled(features, key)` - True when a support feature is stored as enabled.
- [OK] `_fetch_discord_identity(code)` - Exchange a Discord OAuth code and return the verified user identity.
- [OK] `_fetch_oauth_identity(provider, code)` - Exchange an authorization code and read a verified provider identity.
- [OK] `_oauth_create_account(self, provider, identity, pending)` - Recheck identity ownership and create an account while the caller holds the link lock.
- [OK] `_oauth_email_verified(provider, identity)` - Return whether this provider identity includes an email MHM can trust.
- [OK] `_oauth_link_session(self, pending)` - Resolve a still-active browser session before connecting an identity.
- [OK] `_password_hash(password)` - Hash a password with scrypt and a per-password random salt.
- [OK] `_password_matches(password, encoded)` - Verify an MHM scrypt hash without exposing parsing failures.
- [OK] `_reconciled_billing_update(self, current, subscription)` - Map Stripe's current Subscription object to one idempotent local patch.
- [OK] `_setup_completed(account)` - True after the website first-run has been finished.
- [OK] `_setup_flags(account)` - Return website first-run flags from one account document.
- [OK] `_signed_in_path(account)` - Return Home, setup, or Account after a successful website sign-in.
- [OK] `_valid_account_email(email)` - Return whether an address can be stored as an MHM account email.
- [OK] `account(self, request)` - Return the signed-in account summary used by website pages.
- [OK] `account_connections(self, request)` - Disconnect one optional sign-in or communication provider.
- [OK] `account_delete(self, request)` - Permanently delete the signed-in account after an explicit confirmation.
- [OK] `account_export(self, request)` - Download a JSON copy of the signed-in user's stored MHM data.
- [OK] `all(self)` - Return account documents paired with their canonical user IDs.
- [OK] `authenticated_account(self, request)` - Resolve an active account from the request session cookie.
- [OK] `billing_checkout(self, request)` - Create a Stripe-hosted monthly subscription Checkout Session.
- [OK] `billing_portal(self, request)` - Open Stripe's hosted subscription-management portal.
- [OK] `billing_webhook(self, request)` - Apply authenticated Stripe subscription lifecycle events.
- [OK] `body(self, request)` - Parse a request body as a JSON object or return a safe HTTP error.
- [OK] `by_billing_reference(self, customer_id, subscription_id)` - Return the unique account matching a Stripe object identifier.
- [OK] `by_email(self, email)` - Return the unique account matching an email address, if one exists.
- [OK] `by_oauth(self, provider, subject)` - Return the unique account linked to one provider subject.
- [OK] `clear_open_checkin()` - Drop an in-progress check-in so the next login starts fresh.
- [OK] `create(self, email, preferred_name, timezone, password_hash)` - Create an MHM account after website email verification succeeds.
- [OK] `create_web_app()` - Construct an injectable gateway; tests use isolated account and email adapters.
- [OK] `discord_available(self)` - Return whether the Discord OAuth credentials are configured.
- [OK] `discord_callback(self, request)` - Validate the Discord callback and link the identity to the active account.
- [OK] `discord_redirect_uri(self)` - Return the configured Discord callback URI or the website default.
- [OK] `discord_start(self, request)` - Create a short-lived Discord OAuth state and authorization URL.
- [OK] `documents(self, uid)` - Load the account documents exposed through self-service settings.
- [OK] `email_exists(self, email)` - Return whether any account already uses an email address.
- [OK] `get(self, uid)` - Load one account document by canonical user ID.
- [OK] `guard(self, request, handler)` - Enforce proxy, origin, JSON, security-header, and safe-error policies.
- [OK] `link_discord(self, uid, discord_user_id, discord_username)` - Link a unique Discord identity to an existing MHM account.
- [OK] `link_oauth(self, uid, provider, subject)` - Link a provider subject once, without storing provider tokens.
- [OK] `logout(self, request)` - Revoke the current session cookie and clear it from the browser.
- [OK] `mark_setup_complete(self, uid)` - Remember that this account has finished website first-run setup.
- [OK] `oauth_callback(self, request)` - Validate a social callback, link its identity, and start a session.
- [OK] `oauth_provider_config(self, provider)` - Return provider credentials and callback settings from configuration.
- [OK] `oauth_providers(self, request)` - Report which optional social sign-in providers are configured.
- [OK] `oauth_start(self, request)` - Create one-time state and return a provider authorization URL.
- [OK] `password_login(self, request)` - Authenticate an active account with its saved password.
- [OK] `password_setup(self, request)` - Set or replace the password for the signed-in account.
- [OK] `prune(self)` - Remove expired challenges, sessions, rate limits, and OAuth states.
- [OK] `remove_secrets(value)` - Remove authentication secrets from an otherwise complete export.
- [OK] `request_action(self, request)` - Queue an authenticated one-off delivery request for the MHM service.
- [OK] `request_code(self, request)` - Validate a login or signup request and send an eligible email code.
- [OK] `save_settings(self, uid, updates)` - Persist validated self-service settings updates for one account.
- [OK] `send_code(email, code)` - Use MHM's configured SMTP account, with TLS and no code logging.
- [OK] `set_password(self, uid, password_hash)` - Store a password hash in the canonical account document.
- [OK] `settings_options(self, uid)` - Load the allowed settings choices for one account.
- [OK] `setup_complete(self, request)` - Record that website first-run setup is finished, even with no features on.
- [OK] `start_session(self, uid, email, response)` - Attach a new opaque browser session to a response.
- [OK] `throttle(self, key, maximum, window)` - Count a rate-limit key and reject requests beyond its active window.
- [OK] `unlink_discord(self, uid)` - Remove Discord without opting the user into another delivery channel.
- [OK] `unlink_oauth(self, uid, provider)` - Remove one social sign-in identity from an account.
- [OK] `update_billing(self, uid, updates)` - Persist only the allow-listed Stripe subscription fields.
- [OK] `valid_password(self, value)` - Accept long passphrases without brittle composition requirements.
- [OK] `verify(self, request)` - Verify a one-time code, create accounts when requested, and start a session.
- [OK] `website_redirect(self, path)` - Build a same-origin website redirect with encoded query parameters.
**Classes:**
- [MISSING] `Challenge` - No description
- [OK] `MHMAccounts` - Use product persistence; never maintain a separate website account database.
  - [OK] `MHMAccounts.all(self)` - Return account documents paired with their canonical user IDs.
  - [OK] `MHMAccounts.by_billing_reference(self, customer_id, subscription_id)` - Return the unique account matching a Stripe object identifier.
  - [OK] `MHMAccounts.by_email(self, email)` - Return the unique account matching an email address, if one exists.
  - [OK] `MHMAccounts.by_oauth(self, provider, subject)` - Return the unique account linked to one provider subject.
  - [OK] `MHMAccounts.create(self, email, preferred_name, timezone, password_hash)` - Create an MHM account after website email verification succeeds.
  - [OK] `MHMAccounts.documents(self, uid)` - Load the account documents exposed through self-service settings.
  - [OK] `MHMAccounts.email_exists(self, email)` - Return whether any account already uses an email address.
  - [OK] `MHMAccounts.get(self, uid)` - Load one account document by canonical user ID.
  - [OK] `MHMAccounts.link_discord(self, uid, discord_user_id, discord_username)` - Link a unique Discord identity to an existing MHM account.
  - [OK] `MHMAccounts.link_oauth(self, uid, provider, subject)` - Link a provider subject once, without storing provider tokens.
  - [OK] `MHMAccounts.mark_setup_complete(self, uid)` - Remember that this account has finished website first-run setup.
  - [OK] `MHMAccounts.save_settings(self, uid, updates)` - Persist validated self-service settings updates for one account.
  - [OK] `MHMAccounts.set_password(self, uid, password_hash)` - Store a password hash in the canonical account document.
  - [OK] `MHMAccounts.settings_options(self, uid)` - Load the allowed settings choices for one account.
  - [OK] `MHMAccounts.unlink_discord(self, uid)` - Remove Discord without opting the user into another delivery channel.
  - [OK] `MHMAccounts.unlink_oauth(self, uid, provider)` - Remove one social sign-in identity from an account.
  - [OK] `MHMAccounts.update_billing(self, uid, updates)` - Persist only the allow-listed Stripe subscription fields.
- [OK] `OAuthIdentity` - Minimal verified identity returned by an external sign-in provider.
- [OK] `WebGateway` - Website routes for one gateway process.

Session, challenge, and rate-limit state live here and are discarded when
the process stops. ``create_web_app`` builds this object and registers
its methods as routes.
  - [OK] `WebGateway.__init__(self, accounts, test_mailer, mailer, origin, proxy_secret, clock, local, challenges, sessions, limits, verification_lock, settings_lock, health_lock, discord_link_lock, oauth_link_lock, billing_lock, discord_states, oauth_states, health_connecting, discord_identity, oauth_identity, billing)` - Remember the account store and in-memory session state for this process.
  - [OK] `WebGateway._apply_billing_event(self, event_type, event_id, payload, subscription_id)` - Apply one current snapshot without reviving an obsolete subscription.
  - [OK] `WebGateway._billing_subscription_id(self, event_type, payload)` - Return the Subscription identifier carried by a supported snapshot event.
  - [OK] `WebGateway._billing_target(self, event_type, payload, subscription)` - Resolve a signed Stripe event to exactly one canonical MHM account.
  - [OK] `WebGateway._oauth_create_account(self, provider, identity, pending)` - Recheck identity ownership and create an account while the caller holds the link lock.
  - [OK] `WebGateway._oauth_link_session(self, pending)` - Resolve a still-active browser session before connecting an identity.
  - [OK] `WebGateway._reconciled_billing_update(self, current, subscription)` - Map Stripe's current Subscription object to one idempotent local patch.
  - [OK] `WebGateway.account(self, request)` - Return the signed-in account summary used by website pages.
  - [OK] `WebGateway.account_connections(self, request)` - Disconnect one optional sign-in or communication provider.
  - [OK] `WebGateway.account_delete(self, request)` - Permanently delete the signed-in account after an explicit confirmation.
  - [OK] `WebGateway.account_export(self, request)` - Download a JSON copy of the signed-in user's stored MHM data.
  - [OK] `WebGateway.authenticated_account(self, request)` - Resolve an active account from the request session cookie.
  - [OK] `WebGateway.billing_checkout(self, request)` - Create a Stripe-hosted monthly subscription Checkout Session.
  - [OK] `WebGateway.billing_portal(self, request)` - Open Stripe's hosted subscription-management portal.
  - [OK] `WebGateway.billing_webhook(self, request)` - Apply authenticated Stripe subscription lifecycle events.
  - [OK] `WebGateway.body(self, request)` - Parse a request body as a JSON object or return a safe HTTP error.
  - [OK] `WebGateway.discord_available(self)` - Return whether the Discord OAuth credentials are configured.
  - [OK] `WebGateway.discord_callback(self, request)` - Validate the Discord callback and link the identity to the active account.
  - [OK] `WebGateway.discord_redirect_uri(self)` - Return the configured Discord callback URI or the website default.
  - [OK] `WebGateway.discord_start(self, request)` - Create a short-lived Discord OAuth state and authorization URL.
  - [OK] `WebGateway.guard(self, request, handler)` - Enforce proxy, origin, JSON, security-header, and safe-error policies.
  - [OK] `WebGateway.logout(self, request)` - Revoke the current session cookie and clear it from the browser.
  - [OK] `WebGateway.oauth_callback(self, request)` - Validate a social callback, link its identity, and start a session.
  - [OK] `WebGateway.oauth_provider_config(self, provider)` - Return provider credentials and callback settings from configuration.
  - [OK] `WebGateway.oauth_providers(self, request)` - Report which optional social sign-in providers are configured.
  - [OK] `WebGateway.oauth_start(self, request)` - Create one-time state and return a provider authorization URL.
  - [OK] `WebGateway.password_login(self, request)` - Authenticate an active account with its saved password.
  - [OK] `WebGateway.password_setup(self, request)` - Set or replace the password for the signed-in account.
  - [OK] `WebGateway.prune(self)` - Remove expired challenges, sessions, rate limits, and OAuth states.
  - [OK] `WebGateway.request_action(self, request)` - Queue an authenticated one-off delivery request for the MHM service.
  - [OK] `WebGateway.request_code(self, request)` - Validate a login or signup request and send an eligible email code.
  - [OK] `WebGateway.setup_complete(self, request)` - Record that website first-run setup is finished, even with no features on.
  - [OK] `WebGateway.start_session(self, uid, email, response)` - Attach a new opaque browser session to a response.
  - [OK] `WebGateway.throttle(self, key, maximum, window)` - Count a rate-limit key and reject requests beyond its active window.
  - [OK] `WebGateway.valid_password(self, value)` - Accept long passphrases without brittle composition requirements.
  - [OK] `WebGateway.verify(self, request)` - Verify a one-time code, create accounts when requested, and start a session.
  - [OK] `WebGateway.website_redirect(self, path)` - Build a same-origin website redirect with encoded query parameters.

#### `core/web_assets.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Keep the shared gateway root used by public asset endpoints.
- [OK] `asset(self, request)` - Serve one explicitly allowlisted website asset from the local gateway.
- [OK] `font_asset(self, request)` - Serve one self-hosted typeface file.
- [OK] `register_asset_routes(app, gateway)` - Register public website asset endpoints on a gateway application.
**Classes:**
- [OK] `WebAssetRoutes` - Serve public website files using the gateway's configured root.
  - [OK] `WebAssetRoutes.__init__(self, gateway)` - Keep the shared gateway root used by public asset endpoints.
  - [OK] `WebAssetRoutes.asset(self, request)` - Serve one explicitly allowlisted website asset from the local gateway.
  - [OK] `WebAssetRoutes.font_asset(self, request)` - Serve one self-hosted typeface file.

#### `core/web_chat.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Special Python method
- [OK] `chat_api(self, request)` - Send one signed-in message through the website conversation channel.
- [OK] `chat_inbox(self, request)` - Return outbound messages stored for the always-on website channel.
- [OK] `chat_payload(response)` - Return the plain reply and suggestion buttons a browser can render.
- [OK] `chat_reaction(self, request)` - Apply More like this or Not for me to one scheduled chat message.
- [OK] `register_chat_routes(app, gateway)` - Register all website chat endpoints on a gateway application.
- [OK] `website_chat_reply(user_id, message)` - Send one website message through the same path as Discord and email.
**Classes:**
- [OK] `WebChatRoutes` - Handle the website chat route family using shared gateway infrastructure.
  - [OK] `WebChatRoutes.__init__(self, gateway)` - Special Python method
  - [OK] `WebChatRoutes.chat_api(self, request)` - Send one signed-in message through the website conversation channel.
  - [OK] `WebChatRoutes.chat_inbox(self, request)` - Return outbound messages stored for the always-on website channel.
  - [OK] `WebChatRoutes.chat_reaction(self, request)` - Apply More like this or Not for me to one scheduled chat message.

#### `core/web_checkins.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Special Python method
- [OK] `checkin_form_api(self, request)` - Read or submit the signed-in user's full check-in form.
- [OK] `checkins_api(self, request)` - Start or answer the signed-in user's check-in in the browser.
- [OK] `register_checkin_routes(app, gateway)` - Register all check-in endpoints on a website gateway application.
- [OK] `view(message)` - Return the browser check-in state.
**Classes:**
- [OK] `WebCheckinRoutes` - Handle the check-in route family using shared gateway infrastructure.
  - [OK] `WebCheckinRoutes.__init__(self, gateway)` - Special Python method
  - [OK] `WebCheckinRoutes.checkin_form_api(self, request)` - Read or submit the signed-in user's full check-in form.
  - [OK] `WebCheckinRoutes.checkins_api(self, request)` - Start or answer the signed-in user's check-in in the browser.

#### `core/web_gateway_runtime.py`
**Functions:**
- [OK] `__init__(self)` - Configure a gateway runtime without starting its background thread.
- [OK] `_run(self)` - Run the async gateway and report startup failures to ``start``.
- [OK] `_serve(self)` - Bind aiohttp, signal readiness, and serve until shutdown is requested.
- [OK] `start(self)` - Report bind failures without disrupting other MHM services or servers.
- [OK] `stop(self)` - Stop only the gateway this runtime owns and let aiohttp drain requests.
**Classes:**
- [OK] `WebGatewayRuntime` - Own the local web gateway loop and its background thread lifecycle.
  - [OK] `WebGatewayRuntime.__init__(self)` - Configure a gateway runtime without starting its background thread.
  - [OK] `WebGatewayRuntime._run(self)` - Run the async gateway and report startup failures to ``start``.
  - [OK] `WebGatewayRuntime._serve(self)` - Bind aiohttp, signal readiness, and serve until shutdown is requested.
  - [OK] `WebGatewayRuntime.start(self)` - Report bind failures without disrupting other MHM services or servers.
  - [OK] `WebGatewayRuntime.stop(self)` - Stop only the gateway this runtime owns and let aiohttp drain requests.

#### `core/web_health.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Keep the shared gateway services used by health endpoints.
- [OK] `finished(_success, _error)` - Release the single in-progress connect slot for this user.
- [OK] `health_settings(self, request)` - Read or change the signed-in user's Google Health integration.
- [OK] `register_health_routes(app, gateway)` - Register Google Health endpoints on a gateway application.
- [OK] `snapshot()` - Return the browser-safe Google Health state.
**Classes:**
- [OK] `WebHealthRoutes` - Manage Google Health integration state using gateway infrastructure.
  - [OK] `WebHealthRoutes.__init__(self, gateway)` - Keep the shared gateway services used by health endpoints.
  - [OK] `WebHealthRoutes.health_settings(self, request)` - Read or change the signed-in user's Google Health integration.

#### `core/web_messages.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Special Python method
- [OK] `clean(data)` - Validate an editable message template payload.
- [OK] `messages_api(self, request)` - Manage the signed-in user's reusable message templates.
- [OK] `register_message_routes(app, gateway)` - Register all message-template endpoints on a gateway application.
- [OK] `view(message)` - Return one browser-safe message template.
**Classes:**
- [OK] `WebMessageRoutes` - Handle the message-template route family using gateway infrastructure.
  - [OK] `WebMessageRoutes.__init__(self, gateway)` - Special Python method
  - [OK] `WebMessageRoutes.messages_api(self, request)` - Manage the signed-in user's reusable message templates.

#### `core/web_notes.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Special Python method
- [OK] `clean_list_items(value)` - Validate and normalize list item edits from the browser.
- [OK] `find(entries, identifier, include_archived)` - Resolve a notebook entry identifier or raise a not-found response.
- [OK] `note_view(entry)` - Return the stable, browser-safe representation of a notebook entry.
- [OK] `notes_api(self, request)` - Handle authenticated website note routes through the notebook service.
- [OK] `notes_bulk(self, request)` - Apply an organization action to selected notebook entries.
- [OK] `register_notes_routes(app, gateway)` - Register all notebook endpoints on a website gateway application.
**Classes:**
- [OK] `WebNotesRoutes` - Handle the notebook route family using shared gateway infrastructure.
  - [OK] `WebNotesRoutes.__init__(self, gateway)` - Special Python method
  - [OK] `WebNotesRoutes.notes_api(self, request)` - Handle authenticated website note routes through the notebook service.
  - [OK] `WebNotesRoutes.notes_bulk(self, request)` - Apply an organization action to selected notebook entries.

#### `core/web_privacy.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Special Python method
- [OK] `_clear_account_conversation(user_id)` - Clear canonical chat history and its website transcript copy.
- [OK] `_page(self, user_id, offset, limit)` - Return one bounded page while hashing the complete saved history.
- [OK] `_under_user_lock(user_id, operation)` - Run one synchronous privacy transaction without blocking the gateway loop.
- [OK] `clear()` - Clear only if the user's current history matches the page revision.
- [OK] `edit()` - Apply a revision-checked edit or deletion under the account lock.
- [OK] `memory(self, request)` - Read or mutate one account's persistent conversational memory.
- [OK] `register_privacy_routes(app, gateway)` - Register the authenticated conversation-memory endpoint.
- [OK] `save_setting()` - Save the choice and, when disabling, erase old conversation text.
**Classes:**
- [OK] `WebPrivacyRoutes` - Expose only the signed-in account's saved conversation and controls.
  - [OK] `WebPrivacyRoutes.__init__(self, gateway)` - Special Python method
  - [OK] `WebPrivacyRoutes._page(self, user_id, offset, limit)` - Return one bounded page while hashing the complete saved history.
  - [OK] `WebPrivacyRoutes.memory(self, request)` - Read or mutate one account's persistent conversational memory.

#### `core/web_settings.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Keep the shared gateway services used by settings endpoints.
- [OK] `build_insights()` - Build one JSON-safe analytics snapshot off the event loop.
- [OK] `insights(self, request)` - Return authenticated wellness, habit, and check-in analytics.
- [OK] `register_settings_routes(app, gateway)` - Register settings and insights endpoints on a gateway application.
- [OK] `settings(self, request)` - Read or atomically save one allowlisted self-service settings section.
**Classes:**
- [OK] `WebSettingsRoutes` - Handle self-service settings and insights using gateway infrastructure.
  - [OK] `WebSettingsRoutes.__init__(self, gateway)` - Keep the shared gateway services used by settings endpoints.
  - [OK] `WebSettingsRoutes.insights(self, request)` - Return authenticated wellness, habit, and check-in analytics.
  - [OK] `WebSettingsRoutes.settings(self, request)` - Read or atomically save one allowlisted self-service settings section.

#### `core/web_sms.py`
**Functions:**
- [OK] `enrollment(request)` - Create a connection proof or consume it after signed phone verification.
- [OK] `register_sms_routes(app, gateway)` - Keep connection proofs scoped to the authenticated account.

#### `core/web_tasks.py`
**Functions:**
- [OK] `__init__(self, gateway)` - Keep the shared gateway services used by task endpoints.
- [OK] `_add_task_subtasks(self, request, uid, task_id)` - Add one to five smaller steps onto a task.
- [OK] `_clean_completion(self, value)` - Validate optional completion date, time, and notes.
- [OK] `_clean_quick_reminders(self, value)` - Validate the canonical relative reminder choices.
- [OK] `_clean_reminder_periods(self, value)` - Validate and normalize scheduled reminder periods from the browser.
- [OK] `_complete_task(self, request, uid, task_id)` - Complete one active task from optional completion details.
- [OK] `_create_task(self, request, uid)` - Create one task from a validated website payload.
- [OK] `_delete_task(self, _request, uid, task_id)` - Delete one task belonging to the signed-in user.
- [OK] `_detach_task_step(self, request, uid, task_id)` - Turn one smaller step into its own task.
- [OK] `_list_tasks(self, request, uid)` - Return the signed-in user's active, completed, or combined task list.
- [OK] `_require_task(self, uid, identifier)` - Resolve a task identifier or raise the route's not-found response.
- [OK] `_restore_task(self, request, uid, task_id)` - Restore one completed task, optionally with its smaller steps.
- [OK] `_simplify_task(self, request, uid, task_id)` - Replace a task title with a smaller next step.
- [OK] `_skip_task_occurrence(self, request, uid, task_id)` - Skip the current occurrence of a repeating task.
- [OK] `_snooze_task(self, request, uid, task_id)` - Snooze one task reminder to a supported time.
- [OK] `_suggest_task_breakdown(self, request, uid, task_id)` - Suggest smaller steps for one task.
- [OK] `_task_response(self, uid, task_id, action_message)` - Return the browser task view, plus an action message when one exists.
- [OK] `_update_task(self, request, uid, task_id)` - Apply a partial update to one active task.
- [OK] `apply_actions()` - Return the requested task identifiers successfully changed in bulk.
- [OK] `family_rank(task_id)` - Restore parents first; otherwise mutate steps before parents.
- [OK] `register_task_routes(app, gateway)` - Register all task endpoints on a gateway application.
- [OK] `task_effort_api(self, request)` - Estimate how many minutes each active task is likely to take.
- [OK] `task_focus_api(self, request)` - Return the same deterministic focus decision used by chat and reminders.
- [OK] `task_templates(self, request)` - Return safe built-in and account-owned templates for quick creation.
- [OK] `task_view(task)` - Return the stable, browser-safe task shape used by the website.
- [OK] `task_view(task)` - Return the stable, browser-safe task shape used by the website.
- [OK] `tasks_api(self, request)` - Handle authenticated website task routes through the task service.
- [OK] `tasks_bulk(self, request)` - Apply one task action to an explicit set of the signed-in user's tasks.
**Classes:**
- [OK] `WebTaskRoutes` - Handle the task route family using gateway infrastructure.
  - [OK] `WebTaskRoutes.__init__(self, gateway)` - Keep the shared gateway services used by task endpoints.
  - [OK] `WebTaskRoutes._add_task_subtasks(self, request, uid, task_id)` - Add one to five smaller steps onto a task.
  - [OK] `WebTaskRoutes._clean_completion(self, value)` - Validate optional completion date, time, and notes.
  - [OK] `WebTaskRoutes._clean_quick_reminders(self, value)` - Validate the canonical relative reminder choices.
  - [OK] `WebTaskRoutes._clean_reminder_periods(self, value)` - Validate and normalize scheduled reminder periods from the browser.
  - [OK] `WebTaskRoutes._complete_task(self, request, uid, task_id)` - Complete one active task from optional completion details.
  - [OK] `WebTaskRoutes._create_task(self, request, uid)` - Create one task from a validated website payload.
  - [OK] `WebTaskRoutes._delete_task(self, _request, uid, task_id)` - Delete one task belonging to the signed-in user.
  - [OK] `WebTaskRoutes._detach_task_step(self, request, uid, task_id)` - Turn one smaller step into its own task.
  - [OK] `WebTaskRoutes._list_tasks(self, request, uid)` - Return the signed-in user's active, completed, or combined task list.
  - [OK] `WebTaskRoutes._require_task(self, uid, identifier)` - Resolve a task identifier or raise the route's not-found response.
  - [OK] `WebTaskRoutes._restore_task(self, request, uid, task_id)` - Restore one completed task, optionally with its smaller steps.
  - [OK] `WebTaskRoutes._simplify_task(self, request, uid, task_id)` - Replace a task title with a smaller next step.
  - [OK] `WebTaskRoutes._skip_task_occurrence(self, request, uid, task_id)` - Skip the current occurrence of a repeating task.
  - [OK] `WebTaskRoutes._snooze_task(self, request, uid, task_id)` - Snooze one task reminder to a supported time.
  - [OK] `WebTaskRoutes._suggest_task_breakdown(self, request, uid, task_id)` - Suggest smaller steps for one task.
  - [OK] `WebTaskRoutes._task_response(self, uid, task_id, action_message)` - Return the browser task view, plus an action message when one exists.
  - [OK] `WebTaskRoutes._update_task(self, request, uid, task_id)` - Apply a partial update to one active task.
  - [OK] `WebTaskRoutes.task_effort_api(self, request)` - Estimate how many minutes each active task is likely to take.
  - [OK] `WebTaskRoutes.task_focus_api(self, request)` - Return the same deterministic focus decision used by chat and reminders.
  - [OK] `WebTaskRoutes.task_templates(self, request)` - Return safe built-in and account-owned templates for quick creation.
  - [OK] `WebTaskRoutes.task_view(task)` - Return the stable, browser-safe task shape used by the website.
  - [OK] `WebTaskRoutes.tasks_api(self, request)` - Handle authenticated website task routes through the task service.
  - [OK] `WebTaskRoutes.tasks_bulk(self, request)` - Apply one task action to an explicit set of the signed-in user's tasks.

#### `core/web_user_settings.py`
**Functions:**
- [OK] `__bool__(self)` - Special Python method
- [OK] `_available_message_categories(options, features)` - Return categories supported by the user's currently enabled data sources.
- [OK] `_custom_task_templates_for_settings(value)` - Return canonical browser-editable custom task-template definitions.
- [OK] `_editable_custom_questions(checkin_settings)` - Return browser-editable custom question definitions from saved preferences.
- [OK] `_legal_question_counts(always, sometimes, total_enabled, minimum, maximum)` - Return question counts that include every Always question and can vary.
- [OK] `_schedule_categories_to_reschedule(user_id, updates)` - Return schedule categories whose saved windows differ from disk.
- [OK] `_validated_reminder_schedule(category, periods, enabled, previous)` - Validate one category and preserve its saved metadata and reserved window.
- [OK] `build_settings_updates(documents, options, section, values)` - Validate all input before producing updates; preserve unrelated saved fields.
- [OK] `flag(key)` - Apply a validated website feature flag to the account document.
- [OK] `periods(category)` - Return editable named periods for one schedule category.
- [OK] `remember_setup_complete(account)` - Mark one in-memory account document as finished with first-run setup.
- [OK] `save_periods(category, periods)` - Stage a validated schedule without changing the original documents.
- [OK] `save_settings(user_id, updates)` - Persist validated settings and refresh dependent caches and defaults.
- [OK] `settings_options(user_id)` - Return the time zones, message categories, and check-in choices for a user.
- [OK] `settings_snapshot(documents, options)` - Build browser-safe settings sections and optimistic-lock revisions.
**Classes:**
- [MISSING] `SettingsSaveResult` - No description
  - [OK] `SettingsSaveResult.__bool__(self)` - Special Python method

#### `core/web_whatsapp.py`
**Functions:**
- [OK] `enrollment(request)` - Create a connection proof or consume it after signed phone verification.
- [OK] `register_whatsapp_routes(app, gateway)` - Keep connection proofs scoped to the authenticated account.

#### `core/whatsapp_enrollment.py`
**Functions:**
- [MISSING] `begin_whatsapp_enrollment(phone, consent, owner)` - No description
- [MISSING] `connect_whatsapp(user_id, phone, token, consent, owner)` - No description
- [OK] `disconnect_whatsapp(user_id)` - Revoke consent while preserving a different preferred channel.
- [MISSING] `whatsapp_available()` - No description
- [MISSING] `whatsapp_user_for_phone(phone, require_paid)` - No description

### `integrations/` - Unknown Directory

#### `integrations/__init__.py`

#### `integrations/google_health/__init__.py`

#### `integrations/google_health/auth.py`
**Functions:**
- [OK] `_expires_at_from_token_response(token_data)` - Convert OAuth expires_in seconds to a local expiry timestamp string.
- [OK] `_is_dead_refresh_token_failure(status_code, oauth_error)` - Return True when Google rejected the refresh token (reconnect, not retry).
- [OK] `_oauth_error_fields(response)` - Return OAuth error and error_description from a token response (never tokens).
- [OK] `_respond(self, status, message)` - Send a minimal HTML response to the browser after OAuth redirect.
- [OK] `_token_needs_refresh(auth)` - Return True when the access token is missing, unparseable, or near expiry.
- [OK] `build_authorization_url(state)` - Build OAuth authorization URL (never include include_granted_scopes).
- [OK] `do_GET(self)` - Parse authorization code or error from the OAuth redirect query string.
- [OK] `ensure_valid_access_token(user_id)` - Return a valid access token, refreshing automatically when needed.

Updates google_health_auth.json on refresh. When ``force_refresh`` is True,
always refresh even if stored ``expires_at`` still looks valid (API 401).
- [OK] `exchange_code_for_tokens(code)` - Exchange OAuth authorization code for access + refresh tokens.
- [OK] `log_message(self, format)` - Route HTTP server log lines to the google_health component logger.
- [OK] `refresh_access_token(refresh_token)` - Refresh an access token using a stored refresh token.
- [OK] `run_oauth_connect_flow(user_id)` - Start local callback server, return authorization URL, wait for code, exchange tokens.

Blocks until callback or timeout. Intended for one-time connect.
- [OK] `save_tokens_for_user(user_id, token_data)` - Store token response after initial connect.
**Classes:**
- [OK] `_OAuthCallbackHandler` - Single-use OAuth callback handler.
  - [OK] `_OAuthCallbackHandler._respond(self, status, message)` - Send a minimal HTML response to the browser after OAuth redirect.
  - [OK] `_OAuthCallbackHandler.do_GET(self)` - Parse authorization code or error from the OAuth redirect query string.
  - [OK] `_OAuthCallbackHandler.log_message(self, format)` - Route HTTP server log lines to the google_health component logger.

#### `integrations/google_health/client.py`
**Functions:**
- [OK] `_append_completeness(summary, tag)` - Track which metric groups were populated for a daily summary.
- [OK] `_append_record_id(summary, point)` - Record Google Health data point resource name for traceability.
- [OK] `_build_civil_range(start_date, end_date)` - Civil date range for dailyRollUp (per Google Health API examples).
- [OK] `_build_filter(filter_prefix, filter_mode)` - Build an AIP-160 filter for list dataPoints (type-specific fields).
- [OK] `_civil_datetime(day)` - Build Google Health civil date-time starting at midnight UTC.
- [OK] `_civil_end_of_day(day)` - Build Google Health civil date-time ending at 23:59:59 UTC.
- [OK] `_clamp_rollup_page_size(window_size_days, page_size)` - Keep window_size_days * page_size within Google's dailyRollUp limit.
- [OK] `_coerce_float(value)` - Safely coerce API numeric values to float.
- [OK] `_coerce_int(value)` - Safely coerce API numeric values to int.
- [OK] `_date_from_civil_datetime(civil)` - Extract YYYY-MM-DD from a Google Health civil datetime object.
- [OK] `_date_from_data_point(point)` - Extract calendar date from any supported Google Health data point shape.
- [OK] `_date_from_interval(interval)` - Extract calendar date from a Google Health interval payload.
- [MISSING] `_fetch_points_for_type(access_token, fetcher)` - No description
- [OK] `_health_api_error(endpoint, status_code)` - Build a CommunicationError for a non-200 Google Health HTTP response.
- [OK] `_interval_duration_minutes(interval)` - Compute minutes between interval start and end timestamps.
- [OK] `_list_daily_rollups_single(access_token, endpoint)` - Single dailyRollUp request for an inclusive civil date range (max ~14 days).
- [OK] `_list_data_points_chunked(access_token, data_type)` - List interval data in smaller windows to avoid Google server errors on wide queries.
- [OK] `_merge_active_minutes(summary, point)` - Merge active zone minutes into a daily summary dict.
- [OK] `_merge_hrv(summary, point)` - Merge heart rate variability into a daily summary dict.
- [OK] `_merge_resting_hr(summary, point)` - Merge resting heart rate into a daily summary dict.
- [OK] `_merge_sleep_into_summary(summary, point)` - Merge sleep duration, efficiency, and stages into a daily summary dict.
- [OK] `_merge_steps_into_summary(summary, point)` - Merge step counts into a daily summary dict.
- [OK] `_parse_api_date(value)` - Normalize API date values to YYYY-MM-DD strings.
- [OK] `_parse_duration_minutes(value)` - Parse Google Health duration fields into whole minutes.
- [OK] `_parse_iso_datetime(raw)` - Parse ISO-8601 timestamps from Google Health API responses.
- [OK] `_record_request(endpoint)` - Count a page attempt without recording tokens, records, or identities.
- [OK] `_resolve_data_type_spec(data_type)` - Resolve endpoint slug and filter prefix for a data type key.
- [OK] `_sleep_payload(point)` - Return nested sleep object or the point itself when sleep is top-level.
- [OK] `fetch_daily_summaries(access_token)` - Fetch and normalize daily summaries for the lookback window.
- [OK] `get_verified_health_user_id(access_token)` - Accept only healthUserId from the authenticated users/me/identity response.
- [OK] `is_unauthenticated_health_error(error)` - Return True when a Google Health API call failed with HTTP 401.
- [OK] `list_daily_rollups(access_token, data_type)` - Fetch daily rollup totals in <=14-day civil chunks (Google API limit).
- [OK] `list_data_points(access_token, data_type)` - List data points for a data type (users/me).
- [OK] `track_request_counts()` - Collect endpoint page counts for one sync without sharing users' state.
**Classes:**
- [MISSING] `_Fetcher` - No description

#### `integrations/google_health/data_handlers.py`
**Functions:**
- [OK] `_load_or_default(user_id, filename, default_factory, model_cls)` - Load a health JSON file, returning schema-validated data or empty defaults.
- [OK] `_now()` - Return current timestamp for health document updates.
- [OK] `_validate_health_document(raw, model_cls)` - Validate raw JSON against a health Pydantic model.
- [OK] `delete_user_health_data(user_id)` - Remove entire health/ subdir for a user.
- [MISSING] `ensure_health_directory(user_id)` - No description
- [MISSING] `has_valid_auth(user_id)` - No description
- [MISSING] `load_auth(user_id)` - No description
- [MISSING] `load_daily_summaries(user_id)` - No description
- [MISSING] `load_health_signals(user_id)` - No description
- [MISSING] `load_sync_state(user_id)` - No description
- [MISSING] `save_auth(user_id, data)` - No description
- [MISSING] `save_daily_summaries(user_id, data)` - No description
- [MISSING] `save_health_signals(user_id, data)` - No description
- [MISSING] `save_sync_state(user_id, data)` - No description

#### `integrations/google_health/notifications.py`
**Functions:**
- [OK] `is_auth_sync_failure(error)` - Return True when a sync error indicates OAuth/token refresh failure.
- [OK] `maybe_send_reconnect_notice(user_id, sync_state, error)` - Deliver independently to the website and primary channel once per auth failure.

Persist the returned state so incomplete delivery survives service restarts.
- [OK] `send_reconnect_notice(user_id)` - Attempt primary delivery; persisted health state owns notification retries.

#### `integrations/google_health/personalization_rules.py`
**Functions:**
- [OK] `_add_guidance(tokens)` - Append unique message_guidance tokens without duplicates.
- [OK] `activity_effort_band(signal)` - Return 'low', 'high', or 'other' from activity_level + active_intensity.

High intensity overrides low steps (workout days can be high effort with
fewer steps). Shared by personalization rules and streak phrasing.
- [OK] `apply_personalization_rules(signal)` - Map derived signal fields to message_guidance tokens.

Returns empty list when confidence is low or data insufficient.
- [OK] `build_scheduled_message_context_prefix(guidance)` - Optional prefix hints for scheduled AI messages (no raw metrics).

#### `integrations/google_health/schemas.py`
**Functions:**
- [OK] `empty_auth_document(updated_at)` - Return an empty google_health_auth.json document.
- [OK] `empty_daily_summaries_document(updated_at)` - Return an empty daily_summaries.json document.
- [OK] `empty_health_signals_document(updated_at)` - Return an empty health_signals.json document.
- [OK] `empty_sync_state_document(updated_at)` - Return an empty sync_state.json document.
**Classes:**
- [MISSING] `DailySummariesCollectionModel` - No description
- [OK] `DailySummaryModel` - Normalized raw metrics for one calendar day (not for AI prompts).
- [OK] `GoogleHealthAuthModel` - Per-user OAuth token document (sensitive — never log token values).
- [OK] `HealthSignalModel` - Derived wellness signals for one day.
- [MISSING] `HealthSignalsCollectionModel` - No description
- [MISSING] `SleepStagesSummaryModel` - No description
- [MISSING] `SyncStateModel` - No description

#### `integrations/google_health/signal_builder.py`
**Functions:**
- [OK] `_band_vs_median_ratio(value, median)` - Map a value to low/normal/high by ratio against a median baseline.
- [OK] `_confidence_from_baseline_days(days_used)` - Map baseline history length to signal confidence tier.
- [OK] `_derive_active_intensity(active_minutes, baselines, days_used)` - Band active zone minutes as low/normal/high via baseline or absolute thresholds.
- [OK] `_derive_efficiency_band(efficiency_pct, baselines, days_used)` - Band sleep efficiency as low/normal/high via baseline or absolute thresholds.
- [OK] `_derive_restorative_band(sleep_duration_minutes, stages, baselines, days_used)` - Band deep+REM sleep share as low/normal/high via baseline or absolute thresholds.
- [OK] `_derive_sleep_quality(today, baselines, days_used)` - Combine efficiency and restorative-stage share; take the more cautious band.
- [OK] `_median(values)` - Return the statistical median or None when values is empty.
- [OK] `_more_cautious_band(left, right)` - Return the lower of two low/normal/high bands; unknown yields to the other.
- [OK] `_restorative_minutes(stages)` - Sum deep + REM minutes when at least one stage value is present.
- [OK] `_restorative_share(sleep_duration_minutes, stages)` - Fraction of sleep that is deep + REM.
- [OK] `build_signal_for_date(target_date, summaries)` - Build derived health signal for one calendar date.
- [OK] `compute_baseline_stats(summaries)` - Rolling median baselines from prior daily summaries.
- [OK] `rebuild_signals_for_summaries(summaries)` - Rebuild signals for given dates (or all summary dates).

#### `integrations/google_health/sync_manager.py`
**Functions:**
- [OK] `_google_health_feature_enabled(user_id)` - Return True when account.features.google_health is enabled.
- [OK] `_retry_paused_reconnect_notice(user_id)` - Retry a saved auth warning on each poll without resuming health sync.
- [OK] `main()` - Dev entry: python -m integrations.google_health.sync_manager --user-id ID
- [MISSING] `merge_health_signals(existing, rebuilt)` - No description
- [OK] `merge_summary_records(existing, incoming)` - Merge one daily summary, keeping existing values when incoming omits them.
- [MISSING] `pause_google_health_feature(user_id)` - No description
- [OK] `refresh_health_for_message(user_id)` - Refresh before reading message context, respecting permissions and guards.

Reuse successful pulls for five minutes. Recent failures also defer retries
for five minutes so repeated messages do not rapidly pause the integration.
Failure leaves saved data available to the normal context/fallback builders.
- [OK] `sync_all_enabled_users()` - Synchronously sync enabled accounts regardless of schedule; count successes.

Global disable/testing mode returns zero. Per-user guards and failure recovery
are those of sync_user_health_data; a failure does not stop later accounts.
- [OK] `sync_user_health_data(user_id)` - Fetch and persist one internal user's daily summaries, signals, and status.

Returns False for skipped or failed work, True after the save sequence runs
(including an empty fetch). ``force`` bypasses global/testing guards only;
the account feature and saved-auth guards still apply. A successful scheduled
call records ``scheduled_slot_key``; failures leave the slot available to retry.

A data-read 401 triggers one forced token refresh and retry. Failures record
error/count state; reaching the threshold pauses the feature and may send a
reconnect notice. Summary, signal, and status writes are separate operations,
not a transaction; False does not guarantee rollback, and write helpers may
handle their own errors. Provider calls are blocking: UI callers need a worker.
- [OK] `sync_users_due_for_schedule()` - Sync due local-time slots and return the number of successful users.

Disabled/testing installations return zero. Paused users may retry pending
reconnect notices without resuming data sync. Slot keys advance only after
successful sync so a failed slot can retry on a later scheduler poll.
- [MISSING] `upsert_daily_summaries(existing, incoming)` - No description

#### `integrations/google_health/testing.py`
**Functions:**
- [OK] `is_google_health_testing_mode()` - Return True when MHM_TESTING skips live Google Health OAuth and API calls.

#### `integrations/google_health/token_crypto.py`
**Functions:**
- [OK] `_clear_token_fields(data)` - Return a copy of auth data with sensitive token fields cleared.
- [OK] `_copy_auth_payload(data)` - Return a defensive auth payload copy, or None for invalid input.
- [OK] `_encryption_key()` - Return configured Fernet key from environment (avoids importing core.config).
- [MISSING] `_fernet()` - No description
- [OK] `decrypt_token_value(ciphertext)` - Decrypt a stored token value; return None on failure.
- [OK] `encrypt_token_value(plaintext)` - Encrypt a token for storage; return plaintext unchanged when encryption is off.
- [OK] `is_token_encryption_enabled()` - Return True when a Fernet key is configured.
- [OK] `is_valid_fernet_key(key)` - Return True when ``key`` is a valid Fernet key string.
- [OK] `prepare_auth_for_storage(data)` - Encrypt sensitive token fields before persisting to disk.
- [OK] `prepare_auth_for_use(data)` - Decrypt token fields after loading from disk for runtime use.

#### `integrations/google_health/user_settings.py`
**Functions:**
- [OK] `_run()` - Background thread target: complete OAuth connect and first sync.
- [MISSING] `delete_health_integration(user_id)` - No description
- [MISSING] `enable_health_integration(user_id)` - No description
- [OK] `format_status_text(status)` - Plain-text status block for UI or chat.
- [OK] `get_connect_authorization_url(user_id)` - Return the browser OAuth URL for a one-time connect.
- [OK] `get_connect_readiness()` - Return whether the server can start an OAuth connect flow.
- [MISSING] `get_health_integration_status(user_id)` - No description
- [MISSING] `pause_health_integration(user_id)` - No description
- [OK] `run_connect_flow(user_id)` - Run OAuth callback, first sync, and enable google_health (blocking).

Returns (success, error_message).
- [OK] `run_connect_flow_async(user_id, on_finished)` - Run connect flow in a background thread.
- [MISSING] `sync_health_integration(user_id)` - No description
**Classes:**
- [OK] `HealthIntegrationStatus` - Read-only snapshot for status displays.

### `messages/` - Unknown Directory

#### `messages/__init__.py`

#### `messages/message_analytics.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the MessageAnalytics instance.

This class provides analytics and insights from sent message data.
- [OK] `get_delivery_success_rate(self, user_id, days)` - Analyze message delivery success rates.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)

Returns:
    Dict containing delivery statistics
- [OK] `get_message_frequency(self, user_id, days, category)` - Analyze message send frequency by category and time period.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)
    category: Optional category filter (None = all categories)

Returns:
    Dict containing frequency statistics
- [OK] `get_message_summary(self, user_id, days)` - Get a comprehensive summary of message activity.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)

Returns:
    Dict containing summary statistics
**Classes:**
- [MISSING] `MessageAnalytics` - No description
  - [OK] `MessageAnalytics.__init__(self)` - Initialize the MessageAnalytics instance.

This class provides analytics and insights from sent message data.
  - [OK] `MessageAnalytics.get_delivery_success_rate(self, user_id, days)` - Analyze message delivery success rates.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)

Returns:
    Dict containing delivery statistics
  - [OK] `MessageAnalytics.get_message_frequency(self, user_id, days, category)` - Analyze message send frequency by category and time period.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)
    category: Optional category filter (None = all categories)

Returns:
    Dict containing frequency statistics
  - [OK] `MessageAnalytics.get_message_summary(self, user_id, days)` - Get a comprehensive summary of message activity.

Args:
    user_id: The user ID to analyze
    days: Number of days to analyze (default: 30)

Returns:
    Dict containing summary statistics

#### `messages/message_data_manager.py`
**Functions:**
- [OK] `_canonical_message_timestamp(value)` - Return a valid full timestamp string or current time when invalid.
- [OK] `_delivery_to_runtime_message(delivery)` - Return runtime dict for a v2 delivery record.
- [OK] `_ensure_v2_message_template_file(data, category)` - Normalize a message template file payload to canonical v2 wrapper shape.
- [OK] `_message_template_default_to_v2(message, category)` - Build a canonical v2 message template from v2-shaped runtime or on-disk data.
- [OK] `_message_template_to_runtime(message, category)` - Return runtime dict for message selection (canonical v2 template fields).
- [OK] `_normalize_message_update_payload(updated_data)` - Return a shallow copy; callers must supply v2 template fields (text, schedule, id, etc.).
- [OK] `_parse_message_timestamp(timestamp_str)` - Parse timestamp string to datetime object.

Args:
    timestamp_str: Timestamp string to parse

Returns:
    datetime: Parsed datetime object (UTC) or sentinel minimum
- [OK] `add_delivery(current)` - Add the new delivery to the latest on-disk document.
- [OK] `add_message(user_id, category, message_data, index)` - Add a new message to a user's category.

Args:
    user_id: The user ID
    category: The message category
    message_data: Dictionary containing message data
    index: Optional position to insert the message (None for append)
- [OK] `archive_old_messages(user_id, days_to_keep)` - Archive messages older than specified days.

This function implements file rotation by moving old messages to archive files,
keeping the active sent_messages.json file manageable in size.

Args:
    user_id: The user ID
    days_to_keep: Number of days to keep in active file

Returns:
    bool: True if archiving successful
- [OK] `create_message_file_from_defaults(user_id, category)` - Create a user's message file for a specific category from default messages.
This is the actual worker function that creates the file.

Args:
    user_id: The user ID
    category: The specific category to create a message file for

Returns:
    bool: True if file was created successfully
- [OK] `delete_message(user_id, category, message_id)` - Delete a specific message from a user's category.

Args:
    user_id: The user ID
    category: The message category
    message_id: The ID of the message to delete

Raises:
    ValidationError: If the message ID is not found or the category is invalid
- [OK] `edit_message(user_id, category, message_id, updated_data)` - Edit an existing message in a user's category.

Args:
    user_id: The user ID
    category: The message category
    message_id: The ID of the message to edit
    updated_data: Dictionary containing updated message data

Raises:
    ValidationError: If message ID is not found or category is invalid
- [OK] `ensure_user_message_files(user_id, categories)` - Ensure user has message files for specified categories.
Creates messages directory if missing, checks which files are missing, and creates them.

Args:
    user_id: The user ID
    categories: List of categories to check/create message files for (can be subset of user's categories)

Returns:
    dict: Summary of the operation with keys:
        - success: bool - True if all files were created/validated successfully
        - directory_created: bool - True if messages directory was created
        - files_checked: int - Number of categories checked
        - files_created: int - Number of new files created
        - files_existing: int - Number of files that already existed
- [OK] `get_message_categories()` - Retrieves message categories from the environment variable CATEGORIES.
Allows for either a comma-separated string or a JSON array.

Returns:
    List[str]: List of message categories
- [OK] `get_personalized_message_source(category)` - Return the context source for an AI-generated message category.
- [OK] `get_recent_messages(user_id, category, limit, days_back)` - Get recent messages with flexible filtering.

This function replaces get_last_10_messages() with enhanced functionality
that supports both category-specific and cross-category queries.

Args:
    user_id: The user ID
    category: Optional category filter (None = all categories)
    limit: Maximum number of messages to return, or None for all matches
    days_back: Only include messages from last N days

Returns:
    List[dict]: List of recent messages, sorted by timestamp descending
- [OK] `get_timestamp_for_sorting(item)` - Convert timestamp to float for consistent sorting.

Args:
    item: Dictionary containing a timestamp field or other data type

Returns:
    float: Timestamp as float for sorting, or 0.0 for invalid items
- [OK] `is_ai_generated_message_category(category)` - Return True when category content is generated by AI, not loaded from a library.
- [OK] `is_automated_messages_enabled(user_id)` - Check if automated outbound messages are enabled for a user.
- [OK] `is_personalized_message_category_available(user_id, category)` - Return whether the saved feature state still permits a personalized source.
- [OK] `load_default_messages(category)` - Load default messages for a specific category.
- [OK] `load_user_messages(user_id, category)` - Load user's message templates for a specific category.

Args:
    user_id: The user ID
    category: The message category

Returns:
    List[dict]: List of message templates for the category
- [OK] `merge_metadata(current)` - Merge metadata into the matching delivery in the locked document.
- [OK] `store_sent_message(user_id, category, message_id, message, delivery_status, time_period, metadata, delivery_id)` - Store sent message in chronological order.

This function maintains the chronological structure by inserting new messages
in the correct position based on timestamp.

Args:
    user_id: The user ID
    category: The message category
    message_id: The message ID
    message: The message content
    delivery_status: Delivery status (default: "sent")
    time_period: The time period when the message was sent (e.g., "morning", "evening")
    metadata: Optional delivery metadata, such as the Discord message id

Returns:
    bool: True if message stored successfully
- [OK] `update_message(user_id, category, message_id, new_message_data)` - Update a message by its message_id.

Args:
    user_id: The user ID
    category: The message category
    message_id: The ID of the message to update
    new_message_data: Complete new message data to replace the existing message

Raises:
    ValidationError: If message ID is not found or category is invalid
- [OK] `update_sent_message_metadata(user_id, delivery_id, updates)` - Merge metadata fields onto one stored delivery.

#### `messages/message_reactions.py`
**Functions:**
- [OK] `_add_similar_library_messages(user_id, category, source_text, template_id)` - Create library messages that resemble a thumbs-upped message.
- [OK] `_clean_draft(text)` - Strip quotes and list numbering from one generated draft.
- [OK] `_feedback_path(user_id)` - Return the per-user file that stores reaction feedback.
- [OK] `_find_delivery(user_id, discord_message_id, delivery_id)` - Return the sent message that matches a delivery id or a Discord message id.
- [OK] `_mark_delivery(user_id, delivery_id, updates)` - Store the latest reaction on the sent-message record.
- [OK] `_remember_liked(user_id, category, text)` - Keep a liked message as an example for later generation.
- [OK] `_remove_liked(user_id, category, text)` - Drop a liked example after that same message is thumbs-downed.
- [OK] `_retire_text(user_id, text)` - Remember an exact message text so it is not sent again.
- [OK] `_set_template_active(user_id, category, template_id, active)` - Turn a library template on or off. Personalized messages have no template.
- [OK] `_text_key(text)` - Return a case-insensitive key for comparing message text.
- [OK] `_unretire_text(user_id, text)` - Allow a previously thumbs-downed text after a later thumbs up.
- [OK] `apply_message_reaction(user_id, discord_message_id, kind)` - Apply a thumbs-up or thumbs-down to one scheduled library or personalized message.
- [OK] `exclude_retired_messages(user_id, messages)` - Drop candidate templates whose text was thumbs-downed.
- [OK] `generate_similar_message_texts(user_id, source_text)` - Ask the assistant model for new messages that resemble a liked one.
- [OK] `load_message_feedback(user_id)` - Return liked examples and retired message texts for a user.
- [OK] `parse_similar_messages(raw, source_text, limit)` - Split model output into new messages that are not copies of the source.
- [OK] `personalized_reaction_instructions(user_id, category)` - Return prompt text that steers a personalized category from reactions.
- [OK] `save_message_feedback(user_id, feedback)` - Persist liked examples and retired message texts.
- [OK] `text_is_retired(user_id, text)` - Return True when this exact message text was thumbs-downed.

#### `messages/message_schemas.py`
**Functions:**
- [OK] `validate_deliveries_v2_document(data)` - Validate a v2 message-delivery envelope.
- [OK] `validate_messages_v2_document(data)` - Validate a v2 message-template envelope.
- [MISSING] `validate_sent_at(cls, value)` - No description
- [MISSING] `validate_timestamp(cls, value)` - No description
**Classes:**
- [MISSING] `MessageDeliveryCollectionV2Model` - No description
- [MISSING] `MessageDeliveryV2Model` - No description
  - [MISSING] `MessageDeliveryV2Model.validate_sent_at(cls, value)` - No description
- [MISSING] `MessageTemplateCollectionV2Model` - No description
- [MISSING] `MessageTemplateV2Model` - No description
  - [MISSING] `MessageTemplateV2Model.validate_timestamp(cls, value)` - No description
- [MISSING] `ScheduleModel` - No description

#### `messages/message_service.py`
**Functions:**
- [OK] `get_predefined_message_preview_text(user_id, category)` - Return the text that would be chosen for a predefined-category send (mirrors orchestrator weighting).
- [OK] `message_schedule_matches_current_window(day_names, time_periods, current_days, matching_periods)` - True if template schedule overlaps current day/period (ALL matches any).
- [OK] `message_template_schedule_lists(msg)` - Return day names and time periods from a v2 template ``schedule`` (or ALL defaults).

### `root/` - Root Files

#### `run_headless_service.py`
**Functions:**
- [OK] `_build_parser()` - Build the command-line parser for headless service operations.
- [OK] `_print_service_details(label, services)` - Print process details for a list of detected services.
- [OK] `main(argv)` - Main entry point for headless service launcher.

#### `run_mhm.py`
**Functions:**
- [OK] `main()` - Launch the MHM Manager UI.

Main entry point for the MHM Manager application. Resolves the Python
interpreter, sets up the environment, and launches the UI application.

Returns:
    int: Exit code (0 for success, 1 for failure)

#### `run_tests.py`
**Functions:**
- [OK] `_approximate_test_from_captured_output(captured_lines)` - From pytest captured output, return the last line that looks like a test/progress (for SIGINT logging).
- [OK] `_merge_run_results(agg, run_result)` - Merge a single run_command result into an aggregated results dict (in place).
- [OK] `_persist_captured_output()` - Persist captured pytest output with ANSI stripping to latest and timestamped logs.
- [OK] `_rotate_console_output_files(backups_dir, archive_dir)` - Keep only recent timestamped console outputs in backups and archive older ones.
- [OK] `_with_tools_pytest_isolation(cmd)` - Insert tools pytest.ini / confcutdir flags after ``python -m pytest``.
- [OK] `add_nodeid(candidate)` - Append a deduplicated, canonicalized nodeid to the result list.
- [OK] `apply_artifact_retention(source_dir, backups_dir, archive_dir, pattern, keep_current, keep_backups, keep_archive, archive_retention_days)` - Apply current/7/archive(7,30d) retention for files and directories.
- [OK] `build_failure_rerun_base_cmd(base_cmd, run_id, phase)` - Build minimal pytest command for failed-node reruns only.
- [OK] `build_windows_no_parallel_env()` - Return environment overrides for stable Windows serial UI/no_parallel runs.
- [OK] `canonicalize_nodeid(nodeid)` - Normalize a pytest nodeid to a canonical path::test form; returns original on error.
- [OK] `check_critical_resources(resources)` - Check if resources exceed critical thresholds requiring termination.
- [OK] `check_resource_warnings(resources)` - Check if resources exceed warning thresholds.
- [OK] `classify_failure_outcome(phase, rerun_passes, rerun_failures, combined_failure_text)` - Return classification tag based on rerun outcome and message hints.
- [OK] `cleanup_orphaned_pytest_processes()` - Find and kill any orphaned pytest worker processes on Windows.

Returns:
    int: Number of orphaned processes found and killed
- [OK] `cleanup_post_run_test_artifacts()` - Best-effort cleanup of transient artifacts after a run.

Keeps outputs that are intentionally useful (e.g., tests/logs, tests/coverage_html),
while removing transient tmp/cache files and common per-run JSON/directories in tests/data.
- [OK] `cleanup_stale_test_artifacts()` - Best-effort cleanup for stale pytest/build artifacts that commonly accumulate on Windows.
- [OK] `detect_stuck_process(last_output_time, current_time, threshold)` - Detect if process appears stuck (no output for extended period).
- [OK] `extract_failed_nodeids(output_text, failure_details)` - Extract pytest nodeids from output and failure details.
- [OK] `extract_failures_from_junit_xml(xml_path)` - Extract detailed failure information from JUnit XML.

Returns a list of dicts with 'test', 'message', and 'type' keys.
- [OK] `extract_pytest_session_info(output_text)` - Extract pytest session information from output text.
- [OK] `extract_results_from_output(output_text)` - Extract test results from pytest output text when JUnit XML is unavailable.
- [OK] `format_classification_counts(counts)` - Format non-zero classification counts as a compact comma-separated line.
- [OK] `format_live_output_line(line)` - Insert readability breaks where logger output is glued to progress output.
- [OK] `has_race_hints(text)` - Heuristic detector for race-condition-like failure text.
- [OK] `interrupt_handler(signum, frame)` - Handle interrupt signals (Ctrl+C).

Requires ``_SIGINT_TAPS_TO_STOP`` distinct taps within ``_SIGINT_WINDOW_SECONDS``
(default 5 in 2s). Bursts closer than ``_SIGINT_DEBOUNCE_SECONDS`` count as one tap.
- [OK] `kill_process_tree_windows(pid)` - Kill a process and all its children on Windows.

Returns:
    bool: True if taskkill succeeded, False otherwise
- [OK] `main()` - Main entry point for MHM test runner.

Parses command-line arguments and executes pytest with appropriate configuration
based on the selected test mode (all, fast, unit, integration, behavior, ui, slow, development_tools).

Returns:
    int: Exit code (0 for success, 1 for failure)
- [OK] `monitor_resources()` - Monitor system resource usage and return metrics.
- [OK] `normalize_test_id(value)` - Normalize a test id to a canonical form for deduplication; returns '' on error.
- [OK] `parse_junit_xml(xml_path)` - Parse JUnit XML report to extract test statistics.

Returns a dictionary with: passed, failed, skipped, warnings, errors, total
- [OK] `print_combined_summary(parallel_results, no_parallel_results, description)` - Print a combined summary of test results from both parallel and serial runs.

Args:
    parallel_results: Results dict from parallel test run (or None if not run)
    no_parallel_results: Results dict from serial test run (or None if not run)
    description: Test mode description
- [OK] `print_test_mode_info()` - Print helpful information about test modes.
- [OK] `read_output(pipe, queue_obj)` - Read from pipe and put lines in queue, also write to terminal.
- [OK] `remove_parallel_flags(cmd)` - Return command copy without xdist worker flags.
- [OK] `remove_tree_with_retries(path, retries, delay_seconds)` - Best-effort directory removal with short retries for Windows file-handle lag.
- [OK] `resume_lm_studio_processes(pids)` - Resume previously suspended LM Studio processes.
- [OK] `run_command(cmd, description, progress_interval, capture_output, test_context, env_overrides, process_priority, post_failure_rerun, post_failure_rerun_max, post_failure_rerun_attempts, run_id)` - Run a command and return results with periodic progress logs.

Args:
    cmd: Command to run
    description: Description for progress messages
    progress_interval: Seconds between progress updates
    capture_output: If True, capture results via JUnit XML (always True in practice)
    test_context: Optional dict with test run context (mode, phase, config, etc.)

Returns:
    dict with 'success', 'output', 'results', 'duration', 'warnings', 'failures' keys
- [OK] `run_post_failure_reruns(base_cmd, output_text, failure_details, test_context, run_id, max_failures, rerun_attempts)` - Rerun failing nodeids with detailed flags and classify outcomes.
- [OK] `run_static_logging_check()` - Run the static logging enforcement script before executing tests.
- [OK] `sanitize_nodeid_for_file(nodeid)` - Return filesystem-safe token for a pytest nodeid.
- [OK] `save_partial_results(junit_xml_path, interrupted, output_text, test_context)` - Save partial test results from JUnit XML, falling back to output text parsing.
- [OK] `set_process_priority_for_pid(pid, priority)` - Best-effort process priority setter using psutil.
- [OK] `setup_test_logger()` - Set up logger for test duration logging.

Creates a logger for test run duration logging and ensures the tests/logs
directory exists. Returns a configured logger instance.

Returns:
    logging.Logger: Configured logger instance for test runs
- [OK] `should_suppress_live_line(line, state)` - Suppress redundant pytest session header lines and duplicate logger failure dumps.
- [MISSING] `signal_handler(signum, frame)` - No description
- [OK] `suspend_lm_studio_processes()` - Suspend LM Studio processes and return suspended PIDs.
- [OK] `tests_require_lm_studio(selected_test_paths, full_mode)` - Return True when caller explicitly indicates LM Studio must remain active.

### `scheduler/` - Unknown Directory

#### `scheduler/__init__.py`

#### `scheduler/health_sync_jobs.py`
**Functions:**
- [OK] `register_health_sync_jobs()` - Register periodic poll for per-user timezone-aware health sync.
- [OK] `run_scheduled_health_sync()` - Callback for schedule library — sync users due in their local timezone.

#### `scheduler/health_sync_schedule.py`
**Functions:**
- [OK] `_slot_datetime_local(now_local, time_str)` - Build timezone-aware slot datetime on the same local calendar day as now_local.
- [OK] `_sorted_sync_times(sync_times)` - Sort HH:MM sync times chronologically.
- [OK] `build_sync_slot_key(local_date, time_str)` - Return a stable slot identifier: ``YYYY-MM-DD_HH:MM``.
- [OK] `get_due_sync_slot_key(user_id)` - Return the latest due sync slot key for ``user_id``, or None if not due.

Sync times from ``GOOGLE_HEALTH_SYNC_TIMES`` are interpreted in the user's
account timezone (``account.timezone``).

#### `scheduler/jobs.py`
**Functions:**
- [OK] `register_full_daily_maintenance_jobs(scheduler_manager)` - Register maintenance jobs refreshed during the full daily scheduler run.
- [OK] `register_system_daily_jobs(scheduler_manager)` - Register 02:00 log archival and 01:00 full daily scheduler jobs on the global ``schedule`` queue.

#### `scheduler/maintenance.py`
**Functions:**
- [MISSING] `_is_weekly_backup_entry(backup_entry)` - No description
- [MISSING] `check_and_perform_weekly_backup()` - No description
- [OK] `cleanup_scheduler_wake_tasks()` - Delete stale Windows wake tasks created by scheduler jobs.
- [MISSING] `perform_daily_log_archival()` - No description

#### `scheduler/manager.py`
**Functions:**
- [OK] `__init__(self, delivery)` - Initialize the SchedulerManager with the delivery surface it needs.

Args:
    delivery: Object that can send scheduled messages and task reminders.
- [OK] `_automated_category_allowed(user_id, category)` - Return whether this category may be scheduled and sent.

Check-ins use their own feature switch. Every other scheduled category
waits until automated messages are enabled.
- [OK] `_create_standalone_scheduler_manager()` - Build a scheduler for standalone entry points using the configured delivery port.
- [OK] `_drop_sent_message_job(self, user_id, category, period_name)` - Remove the job that just finished without dropping sibling periods.
- [OK] `_is_user_task_reminder_job(self, job, user_id)` - True when a job is a task reminder for this user.
- [OK] `_message_job_matches_user_category(self, job_func, user_id, category)` - True for a message job registered for this user and category.
- [OK] `_period_already_delivered_today(user_id, category, period_name)` - Use persisted deliveries so restarting cannot repeat a completed period.
- [OK] `_period_window(tz, day, start_time, end_time)` - Return the timezone-aware start and end of a period on one calendar day.

pytz needs ``localize()`` on a naive datetime. Passing ``tzinfo=`` directly
can attach the wrong offset.
- [OK] `_remove_user_message_job(self, user_id, category, period_name)` - Removes user message jobs from the scheduler after execution.
This makes user message jobs effectively one-time jobs.

When ``period_name`` is set, only that period is removed. Other periods
in the same category stay on the schedule.
- [OK] `_schedule_deferred_message_retry(self, user_id, category, delay_minutes, retry_delay, period_name)` - Schedule a one-time retry for deferred scheduled sends.
- [OK] `_schedule_user_jobs(self, user_id)` - Schedule daily categories, check-ins, and task reminders for one user.

Returns how many daily category/check-in jobs were requested.
- [OK] `check_and_perform_weekly_backup(self)` - Check if a weekly backup is needed and perform it if so.
Runs during the daily scheduler job at 01:00 (before log archival at 02:00).
Creates a backup if:
- No weekly backups exist, OR
- Last weekly backup is 7+ days old
Retention is enforced by BackupManager with separate weekly/non-weekly buckets.
- [OK] `cleanup_old_tasks(self, user_id, category)` - Cleans up all tasks (scheduled jobs and system tasks) associated with a given user and category.
- [OK] `cleanup_orphaned_task_reminders(self)` - Periodic cleanup job to remove reminders for tasks that no longer exist.

Scans all scheduled reminder jobs and verifies the associated tasks still exist.
Removes reminders for tasks that have been deleted or completed.
Runs daily at 03:00.
- [OK] `cleanup_task_reminders(self, user_id, task_identifier)` - Clean up all reminders for a specific task.

Finds and removes all APScheduler jobs that call handle_task_reminder for the given task identifier.
Handles both one-time reminders (schedule_task_reminder_at_datetime) and daily reminders (schedule_task_reminder_at_time).

Args:
    user_id: The user's ID
    task_identifier: Canonical task ``id`` (or resolved identifier) to clean up reminders for

Returns:
    bool: True if cleanup succeeded (or no reminders found), False on error
- [OK] `clear_all_accumulated_jobs(self)` - Clears all accumulated scheduler jobs and reschedules only the necessary ones.
- [OK] `clear_all_accumulated_jobs_standalone()` - Standalone function to clear all accumulated scheduler jobs.
This can be called from the admin UI or service to fix job accumulation issues.
- [OK] `get_active_job_count(self)` - Return how many jobs are currently registered with the scheduler.
- [OK] `get_random_time_within_period(self, user_id, category, period, timezone_str)` - Get a random time within a specified period for a given category.
- [OK] `get_random_time_within_task_period(self, start_time, end_time)` - Generate a random time within a task reminder period.
Args:
    start_time: Start time in HH:MM format (e.g., "17:00")
    end_time: End time in HH:MM format (e.g., "18:00")
Returns:
    Random time in HH:MM format
- [OK] `handle_sending_scheduled_message(self, user_id, category, retry_attempts, retry_delay, allow_deferral, period_name)` - Handles the sending of scheduled messages with retries.
This is a one-time job that removes itself after execution.
Other periods in the same category stay scheduled.
- [OK] `handle_task_reminder(self, user_id, task_identifier, retry_attempts, retry_delay)` - Handles sending task reminders with retries.

``task_identifier`` is the task record's canonical ``id`` (or a value that
``get_task_by_id`` resolves). Scheduled jobs must pass ``task_identifier=``.
- [OK] `is_job_for_category(self, job, user_id, category)` - Determines if a job is scheduled for a specific user and category.
- [OK] `is_time_conflict(self, user_id, schedule_datetime)` - Checks if there is a time conflict with any existing scheduled jobs for the user.

NOTE:
The `schedule` library commonly uses naive datetimes for `job.next_run`.
Our schedule_datetime is often tz-aware (pytz). Subtracting naive/aware raises TypeError.
- [OK] `log_scheduled_tasks(self)` - Logs all current and upcoming scheduled tasks in a user-friendly manner.
- [OK] `perform_daily_log_archival(self)` - Perform daily log archival to compress old logs and clean up archives.
This runs automatically at 02:00 daily via the scheduler.
- [OK] `process_billing_notices(self)` - Deliver one-time trial and payment notices through the scheduler port.
- [OK] `process_category_schedule(user_id, category)` - Process schedule for a specific user and category.
- [OK] `process_user_schedules(user_id)` - Process schedules for a specific user.
- [OK] `reset_and_reschedule_daily_messages(self, category, user_id)` - Resets scheduled tasks for a specific category and reschedules daily messages for that category.
- [OK] `run_category_scheduler_standalone(user_id, category)` - Standalone function to run scheduler for a specific user and category.
This can be called from the admin UI without needing a scheduler instance.
- [OK] `run_daily_scheduler(self)` - Starts the daily scheduler in a separate thread that handles all users.
- [OK] `run_full_daily_scheduler(self)` - Runs the full daily scheduler process - same as system startup.
This includes clearing accumulated jobs, scheduling all users, checkins, task reminders, and checking for weekly backups.
- [OK] `run_full_scheduler_standalone()` - Standalone function to run the full scheduler for all users.
This can be called from the admin UI without needing a scheduler instance.
- [OK] `run_user_scheduler_standalone(user_id)` - Standalone function to run scheduler for a specific user.
This can be called from the admin UI without needing a scheduler instance.
- [OK] `schedule_all_task_reminders(user_id)` - Standalone function to schedule all task reminders for a user.
This can be called from the admin UI without needing a scheduler instance.
- [OK] `schedule_all_task_reminders(self, user_id)` - Schedule reminders for all active tasks for a user.
For each reminder period, pick one random task and schedule it at a random time within the period.
- [OK] `schedule_all_users_immediately(self)` - Schedule daily messages immediately for all users
- [OK] `schedule_checkin_at_exact_time(self, user_id, period_name)` - Schedule a check-in at the exact time specified in the period.
- [OK] `schedule_daily_message_job(self, user_id, category)` - Schedules daily messages immediately for the specified user and category.
Schedules one message per active period in the category.

Returns False when automated messages are disabled for a non-check-in
category. Those jobs are removed and nothing new is queued.
- [OK] `schedule_message_at_random_time(self, user_id, category)` - Schedules a message at a random time within the user's preferred time periods.
- [OK] `schedule_message_for_period(self, user_id, category, period_name)` - Schedules a message at a random time within a specific period for a user and category.
- [OK] `schedule_new_user(self, user_id)` - Schedule a newly created user immediately.
This method should be called after a new user is created to add them to the scheduler.

Args:
    user_id: The ID of the newly created user
- [OK] `schedule_task_reminder_at_datetime(self, user_id, task_identifier, date_str, time_str)` - Schedule a reminder for a specific task at a specific date and time.
- [OK] `schedule_task_reminder_at_time(self, user_id, task_identifier, reminder_time)` - Schedule a reminder for a specific task at the specified time (daily).
- [OK] `scheduled_job_user_and_category(job_func)` - Return the user id and category stored on a schedule job callable.

Jobs are registered with keyword arguments, which ``schedule`` keeps on
``keywords``. Positional ``args`` are checked when keywords do not identify
the job.
- [MISSING] `scheduler_loop()` - No description
- [OK] `select_task_for_reminder(self, incomplete_tasks, user_id)` - Select a task for reminder using priority-based and due date proximity weighting.

Args:
    incomplete_tasks: List of incomplete tasks to choose from
    user_id: Optional user whose energy and health guidance should apply

Returns:
    Selected task dictionary
- [OK] `set_scheduler_delivery_factory(factory)` - Configure the delivery factory used by standalone scheduler entry points.
- [OK] `set_wake_timer(self, schedule_time, user_id, category, period, wake_ahead_minutes)` - Set a Windows scheduled task to wake the computer before a scheduled message.

Args:
    schedule_time: The datetime when the message is scheduled
    user_id: The user ID
    category: The message category
    period: The time period name
    wake_ahead_minutes: Minutes before schedule_time to wake the computer (default: 4)
- [OK] `stop_scheduler(self)` - Stops the scheduler thread.
**Classes:**
- [MISSING] `SchedulerManager` - No description
  - [OK] `SchedulerManager.__init__(self, delivery)` - Initialize the SchedulerManager with the delivery surface it needs.

Args:
    delivery: Object that can send scheduled messages and task reminders.
  - [OK] `SchedulerManager._drop_sent_message_job(self, user_id, category, period_name)` - Remove the job that just finished without dropping sibling periods.
  - [OK] `SchedulerManager._is_user_task_reminder_job(self, job, user_id)` - True when a job is a task reminder for this user.
  - [OK] `SchedulerManager._message_job_matches_user_category(self, job_func, user_id, category)` - True for a message job registered for this user and category.
  - [OK] `SchedulerManager._remove_user_message_job(self, user_id, category, period_name)` - Removes user message jobs from the scheduler after execution.
This makes user message jobs effectively one-time jobs.

When ``period_name`` is set, only that period is removed. Other periods
in the same category stay on the schedule.
  - [OK] `SchedulerManager._schedule_deferred_message_retry(self, user_id, category, delay_minutes, retry_delay, period_name)` - Schedule a one-time retry for deferred scheduled sends.
  - [OK] `SchedulerManager._schedule_user_jobs(self, user_id)` - Schedule daily categories, check-ins, and task reminders for one user.

Returns how many daily category/check-in jobs were requested.
  - [OK] `SchedulerManager.check_and_perform_weekly_backup(self)` - Check if a weekly backup is needed and perform it if so.
Runs during the daily scheduler job at 01:00 (before log archival at 02:00).
Creates a backup if:
- No weekly backups exist, OR
- Last weekly backup is 7+ days old
Retention is enforced by BackupManager with separate weekly/non-weekly buckets.
  - [OK] `SchedulerManager.cleanup_old_tasks(self, user_id, category)` - Cleans up all tasks (scheduled jobs and system tasks) associated with a given user and category.
  - [OK] `SchedulerManager.cleanup_orphaned_task_reminders(self)` - Periodic cleanup job to remove reminders for tasks that no longer exist.

Scans all scheduled reminder jobs and verifies the associated tasks still exist.
Removes reminders for tasks that have been deleted or completed.
Runs daily at 03:00.
  - [OK] `SchedulerManager.cleanup_task_reminders(self, user_id, task_identifier)` - Clean up all reminders for a specific task.

Finds and removes all APScheduler jobs that call handle_task_reminder for the given task identifier.
Handles both one-time reminders (schedule_task_reminder_at_datetime) and daily reminders (schedule_task_reminder_at_time).

Args:
    user_id: The user's ID
    task_identifier: Canonical task ``id`` (or resolved identifier) to clean up reminders for

Returns:
    bool: True if cleanup succeeded (or no reminders found), False on error
  - [OK] `SchedulerManager.clear_all_accumulated_jobs(self)` - Clears all accumulated scheduler jobs and reschedules only the necessary ones.
  - [OK] `SchedulerManager.get_active_job_count(self)` - Return how many jobs are currently registered with the scheduler.
  - [OK] `SchedulerManager.get_random_time_within_period(self, user_id, category, period, timezone_str)` - Get a random time within a specified period for a given category.
  - [OK] `SchedulerManager.get_random_time_within_task_period(self, start_time, end_time)` - Generate a random time within a task reminder period.
Args:
    start_time: Start time in HH:MM format (e.g., "17:00")
    end_time: End time in HH:MM format (e.g., "18:00")
Returns:
    Random time in HH:MM format
  - [OK] `SchedulerManager.handle_sending_scheduled_message(self, user_id, category, retry_attempts, retry_delay, allow_deferral, period_name)` - Handles the sending of scheduled messages with retries.
This is a one-time job that removes itself after execution.
Other periods in the same category stay scheduled.
  - [OK] `SchedulerManager.handle_task_reminder(self, user_id, task_identifier, retry_attempts, retry_delay)` - Handles sending task reminders with retries.

``task_identifier`` is the task record's canonical ``id`` (or a value that
``get_task_by_id`` resolves). Scheduled jobs must pass ``task_identifier=``.
  - [OK] `SchedulerManager.is_job_for_category(self, job, user_id, category)` - Determines if a job is scheduled for a specific user and category.
  - [OK] `SchedulerManager.is_time_conflict(self, user_id, schedule_datetime)` - Checks if there is a time conflict with any existing scheduled jobs for the user.

NOTE:
The `schedule` library commonly uses naive datetimes for `job.next_run`.
Our schedule_datetime is often tz-aware (pytz). Subtracting naive/aware raises TypeError.
  - [OK] `SchedulerManager.log_scheduled_tasks(self)` - Logs all current and upcoming scheduled tasks in a user-friendly manner.
  - [OK] `SchedulerManager.perform_daily_log_archival(self)` - Perform daily log archival to compress old logs and clean up archives.
This runs automatically at 02:00 daily via the scheduler.
  - [OK] `SchedulerManager.process_billing_notices(self)` - Deliver one-time trial and payment notices through the scheduler port.
  - [OK] `SchedulerManager.reset_and_reschedule_daily_messages(self, category, user_id)` - Resets scheduled tasks for a specific category and reschedules daily messages for that category.
  - [OK] `SchedulerManager.run_daily_scheduler(self)` - Starts the daily scheduler in a separate thread that handles all users.
  - [OK] `SchedulerManager.run_full_daily_scheduler(self)` - Runs the full daily scheduler process - same as system startup.
This includes clearing accumulated jobs, scheduling all users, checkins, task reminders, and checking for weekly backups.
  - [OK] `SchedulerManager.schedule_all_task_reminders(self, user_id)` - Schedule reminders for all active tasks for a user.
For each reminder period, pick one random task and schedule it at a random time within the period.
  - [OK] `SchedulerManager.schedule_all_users_immediately(self)` - Schedule daily messages immediately for all users
  - [OK] `SchedulerManager.schedule_checkin_at_exact_time(self, user_id, period_name)` - Schedule a check-in at the exact time specified in the period.
  - [OK] `SchedulerManager.schedule_daily_message_job(self, user_id, category)` - Schedules daily messages immediately for the specified user and category.
Schedules one message per active period in the category.

Returns False when automated messages are disabled for a non-check-in
category. Those jobs are removed and nothing new is queued.
  - [OK] `SchedulerManager.schedule_message_at_random_time(self, user_id, category)` - Schedules a message at a random time within the user's preferred time periods.
  - [OK] `SchedulerManager.schedule_message_for_period(self, user_id, category, period_name)` - Schedules a message at a random time within a specific period for a user and category.
  - [OK] `SchedulerManager.schedule_new_user(self, user_id)` - Schedule a newly created user immediately.
This method should be called after a new user is created to add them to the scheduler.

Args:
    user_id: The ID of the newly created user
  - [OK] `SchedulerManager.schedule_task_reminder_at_datetime(self, user_id, task_identifier, date_str, time_str)` - Schedule a reminder for a specific task at a specific date and time.
  - [OK] `SchedulerManager.schedule_task_reminder_at_time(self, user_id, task_identifier, reminder_time)` - Schedule a reminder for a specific task at the specified time (daily).
  - [OK] `SchedulerManager.select_task_for_reminder(self, incomplete_tasks, user_id)` - Select a task for reminder using priority-based and due date proximity weighting.

Args:
    incomplete_tasks: List of incomplete tasks to choose from
    user_id: Optional user whose energy and health guidance should apply

Returns:
    Selected task dictionary
  - [OK] `SchedulerManager.set_wake_timer(self, schedule_time, user_id, category, period, wake_ahead_minutes)` - Set a Windows scheduled task to wake the computer before a scheduled message.

Args:
    schedule_time: The datetime when the message is scheduled
    user_id: The user ID
    category: The message category
    period: The time period name
    wake_ahead_minutes: Minutes before schedule_time to wake the computer (default: 4)
  - [OK] `SchedulerManager.stop_scheduler(self)` - Stops the scheduler thread.

#### `scheduler/runtime_access.py`
**Functions:**
- [OK] `clear_scheduler_manager()` - Clear the registered SchedulerManager handle.
- [OK] `get_scheduler_manager()` - Return the registered SchedulerManager, or None if the service is not up.
- [OK] `set_scheduler_manager(manager)` - Register the live SchedulerManager for this process (or clear with None).

#### `scheduler/task_reminders.py`
**Functions:**
- [OK] `_run_one_time_task_reminder(scheduler_manager, user_id, task_identifier)` - Deliver once and remove the job, including after a delivery failure.
- [OK] `calculate_due_date_weight(task, today)` - Calculate due-date proximity reminder selection weight for a task.
- [OK] `calculate_priority_weight(task)` - Calculate priority-based reminder selection weight for a task.
- [OK] `calculate_task_weights(incomplete_tasks, today)` - Calculate combined priority and due-date weights for reminder candidates.
- [MISSING] `cleanup_orphaned_task_reminders(scheduler_manager)` - No description
- [OK] `cleanup_task_reminders(scheduler_manager, user_id, task_identifier)` - Remove scheduled reminder jobs for a specific task.
- [OK] `get_random_time_within_task_period(start_time, end_time)` - Generate a random HH:MM time within a task reminder period.
- [OK] `handle_task_reminder(scheduler_manager, user_id, task_identifier, retry_attempts, retry_delay)` - Send a task reminder with retries through the scheduler communication manager.

``task_identifier`` is the task record's canonical ``id`` or another value
accepted by ``tasks.get_task_by_id``.
- [OK] `handle_task_selection_edge_cases(incomplete_tasks)` - Handle trivial task-selection cases before weighted selection.
- [OK] `recover_deferred_task_reminders(scheduler_manager)` - Retry saved snoozes and skips while the service is running.
- [OK] `reschedule_snoozed_task_reminders(scheduler_manager, user_id)` - Rebuild missing jobs from saved reminder times without moving those times.
- [OK] `schedule_all_task_reminders(scheduler_manager, user_id)` - Schedule one active task reminder per configured task reminder period.

For each active period, one incomplete task is selected with weighted
priority/due-date logic and scheduled at a random time within that period.
- [OK] `schedule_task_reminder_at_datetime(scheduler_manager, user_id, task_identifier, date_str, time_str)` - Schedule a one-time reminder for one task at a specific date and time.
- [OK] `schedule_task_reminder_at_time(scheduler_manager, user_id, task_identifier, reminder_time)` - Schedule a daily reminder for one task at an HH:MM time.
- [OK] `select_task_by_weight(scheduler_manager, task_weights, incomplete_tasks)` - Select a reminder candidate using weighted random selection.
- [OK] `select_task_for_reminder(scheduler_manager, incomplete_tasks, user_id)` - Select a reminder task, using shared focus signals when a user is known.
- [OK] `task_reminder_already_sent_today(task, user_id)` - True when this task was already handed off on the user's local today.
- [OK] `task_selection_key(task, index)` - Build a stable key for tracking reminder selection state.

#### `scheduler/user_timezone.py`
**Functions:**
- [OK] `localized_now_for_user(user_id)` - Timezone-aware 'now' in the user's account timezone.
- [OK] `resolve_user_timezone_str(user_id)` - Return a valid pytz timezone name for ``user_id`` (account ``timezone`` field).
- [OK] `user_local_date(user_id)` - Calendar date 'today' in the user's account timezone.
- [OK] `user_local_now_naive(user_id)` - Naive wall-clock 'now' in the user's account timezone.

### `storage/` - Unknown Directory

#### `storage/__init__.py`

#### `storage/phone_state_lifecycle.py`
**Functions:**
- [OK] `existing_phone_states()` - Open existing stores without creating disabled channels' databases.

#### `storage/pilot_activity.py`
**Functions:**
- [OK] `_account_counts(root, start, middle, end)` - Read existing feature records without invoking first-use initialization.
- [OK] `_read_object(path)` - Treat missing feature history as empty and surface unreadable data.
- [OK] `_timing_bucket(sample, start, end)` - Classify one recorded occurrence by original host-local due time.
- [OK] `pilot_activity(user_ids)` - Count unique accounts across consecutive seven-day windows without exposing IDs.

#### `storage/runtime_state_storage.py`
**Functions:**
- [OK] `_fresh_default(default_data)` - Return an independent default dict for callers that mutate loaded state.
- [OK] `get_runtime_state_path(file_name_or_path, base_dir)` - Resolve a runtime-state JSON path.

Plain filenames are placed under BASE_DATA_DIR. Explicit paths are accepted
for tests and callers that isolate a specific file.
- [OK] `load_runtime_state_json(file_name_or_path)` - Load a runtime-state JSON dict through the centralized JSON helper.
- [OK] `save_runtime_state_json(file_name_or_path, data)` - Save a runtime-state JSON dict through the centralized JSON helper.

#### `storage/service_flag_storage.py`
**Functions:**
- [OK] `read_service_flag_json(flag_file, default_data)` - Read a JSON service flag file and return a dict payload.
- [OK] `write_service_flag_json(flag_file, data)` - Write a JSON service flag file and optionally record file-auditor metadata.

#### `storage/sms_state.py`
**Functions:**
- [OK] `__init__(self, path)` - Open the SMS state database and create its receipt tables.
- [OK] `_write_stopped(db, phone, stopped)` - Update the phone and its suppression key in the caller's transaction.
- [OK] `add_context(self, phone, kind, task_id)` - Remember a possible task or check-in target before submitting its prompt.
- [OK] `begin_delivery_attempt(self, user_id)` - Persist uncertainty before the provider call, including across restart.
- [OK] `begin_enrollment(self, phone, owner)` - Issue a short-lived random connection secret without sending an SMS.
- [OK] `bind_enrollment(self, user_id, phone, token, owner)` - Atomically consume a proof and bind one phone to one consenting account.
- [OK] `change_sms_pause(confirm)` - Ask for authorization without a write lock and reject stale resume decisions.
- [OK] `claim(self, sid, user_id)` - Claim an ID once, committing any STOP/START change with its receipt.
- [OK] `cleanup_retention(self)` - Expire terminal delivery details while retaining IDs that prevent replay.
- [OK] `clear_context(self, phone, kind, task_id)` - Remove only the prompt context whose completion was confirmed.
- [OK] `connection(self)` - Commit a successful transaction, roll back failures, and always close the connection.
- [OK] `contexts(self, phone)` - Read the possible prompt targets; never treat read failures as an empty list.
- [OK] `delete_user(self, user_id)` - Remove attributed data; retain unlinked receipt IDs and opt-out suppression.
- [OK] `delivery_health(self, user_id)` - Return account-scoped review counts and safe references, never message content.
- [OK] `disconnect_enrollment(self, user_id)` - Revoke account enrollment while retaining phone opt-out and receipt history.
- [OK] `enrolled_user(self, phone)` - Return the consenting account bound to a verified number.
- [OK] `enrollment_verified(self, phone, token, owner)` - Check a phone-bound proof without consuming it.
- [OK] `export_user(self, user_id)` - Export only attributed records, never another account's receipts or challenges.
- [OK] `finish(self, sid, state)` - Record the final handling outcome without allowing a command replay.
- [OK] `finish_delivery_attempt(self, identifier, state, provider_id)` - Record submission outcome; this never authorizes a resend.
- [OK] `outbound_pause_status(self)` - Return the pause timestamp and unresolved counts without exposing accounts.
- [OK] `record_outbound(self, sid, status, error, user_id)` - Record provider acceptance without overwriting an earlier status callback.
- [OK] `set_outbound_paused(self, paused)` - Block new submissions in this channel database without touching consent.
- [OK] `set_stopped(self, phone, stopped)` - Persist the recipient opt-out state before further messages are allowed.
- [OK] `sms_daily_activity(path)` - Summarize the previous 14 complete local days without persisting analytics.
- [OK] `sms_delivery_review(path)` - Pair retained attempts and receipts without modifying state or exposing SIDs.
- [OK] `sms_operator_snapshot(path)` - Read retained totals without initializing, migrating or pruning SMS state.
- [OK] `sms_recovery_snapshot()` - Build a paused, consent-free database in memory from one committed read.
- [OK] `stopped(self, phone)` - Return the durable opt-out flag; propagate storage failures to block sending.
- [OK] `update_status(self, sid, status, error)` - Apply a known delivery state without regressing a terminal status.
- [OK] `valid_sms_recovery_snapshot(payload)` - Reject corrupt snapshots and any image capable of restoring active consent.
- [OK] `verify_enrollment(self, phone, token)` - Accept proof only from a signature-validated incoming phone number.
**Classes:**
- [OK] `SmsState` - Durable claim-before-mutation receipts; a crash never replays a command.
  - [OK] `SmsState.__init__(self, path)` - Open the SMS state database and create its receipt tables.
  - [OK] `SmsState._write_stopped(db, phone, stopped)` - Update the phone and its suppression key in the caller's transaction.
  - [OK] `SmsState.add_context(self, phone, kind, task_id)` - Remember a possible task or check-in target before submitting its prompt.
  - [OK] `SmsState.begin_delivery_attempt(self, user_id)` - Persist uncertainty before the provider call, including across restart.
  - [OK] `SmsState.begin_enrollment(self, phone, owner)` - Issue a short-lived random connection secret without sending an SMS.
  - [OK] `SmsState.bind_enrollment(self, user_id, phone, token, owner)` - Atomically consume a proof and bind one phone to one consenting account.
  - [OK] `SmsState.claim(self, sid, user_id)` - Claim an ID once, committing any STOP/START change with its receipt.
  - [OK] `SmsState.cleanup_retention(self)` - Expire terminal delivery details while retaining IDs that prevent replay.
  - [OK] `SmsState.clear_context(self, phone, kind, task_id)` - Remove only the prompt context whose completion was confirmed.
  - [OK] `SmsState.connection(self)` - Commit a successful transaction, roll back failures, and always close the connection.
  - [OK] `SmsState.contexts(self, phone)` - Read the possible prompt targets; never treat read failures as an empty list.
  - [OK] `SmsState.delete_user(self, user_id)` - Remove attributed data; retain unlinked receipt IDs and opt-out suppression.
  - [OK] `SmsState.delivery_health(self, user_id)` - Return account-scoped review counts and safe references, never message content.
  - [OK] `SmsState.disconnect_enrollment(self, user_id)` - Revoke account enrollment while retaining phone opt-out and receipt history.
  - [OK] `SmsState.enrolled_user(self, phone)` - Return the consenting account bound to a verified number.
  - [OK] `SmsState.enrollment_verified(self, phone, token, owner)` - Check a phone-bound proof without consuming it.
  - [OK] `SmsState.export_user(self, user_id)` - Export only attributed records, never another account's receipts or challenges.
  - [OK] `SmsState.finish(self, sid, state)` - Record the final handling outcome without allowing a command replay.
  - [OK] `SmsState.finish_delivery_attempt(self, identifier, state, provider_id)` - Record submission outcome; this never authorizes a resend.
  - [OK] `SmsState.outbound_pause_status(self)` - Return the pause timestamp and unresolved counts without exposing accounts.
  - [OK] `SmsState.record_outbound(self, sid, status, error, user_id)` - Record provider acceptance without overwriting an earlier status callback.
  - [OK] `SmsState.set_outbound_paused(self, paused)` - Block new submissions in this channel database without touching consent.
  - [OK] `SmsState.set_stopped(self, phone, stopped)` - Persist the recipient opt-out state before further messages are allowed.
  - [OK] `SmsState.stopped(self, phone)` - Return the durable opt-out flag; propagate storage failures to block sending.
  - [OK] `SmsState.update_status(self, sid, status, error)` - Apply a known delivery state without regressing a terminal status.
  - [OK] `SmsState.verify_enrollment(self, phone, token)` - Accept proof only from a signature-validated incoming phone number.

#### `storage/user_data_backup.py`
**Functions:**
- [OK] `_backup_dir(backup_dir)` - Return the backup directory path, creating it if needed.
- [OK] `_delete_user_completely_locked(user_id, create_backup, backup_dir, index_file)` - Completely remove all traces of a user from the system with validation.
- [OK] `backup_inventory()` - Count local backup artifacts without creating directories or decrypting data.
- [OK] `backup_user_data(user_id, include_messages, backup_dir)` - Create a complete backup of user's data with validation.

Returns:
    str: Path to backup file, empty string if failed
- [OK] `delete_user_completely(user_id, create_backup, backup_dir, index_file)` - Delete one account after its in-flight cross-channel work has finished.
- [OK] `export_user_data(user_id, export_format)` - Export all user data to a structured format with validation.

#### `storage/user_data_index.py`
**Functions:**
- [OK] `_index_entries_for_account(user_id, account)` - Return canonical and optional account lookup keys for one user.
- [OK] `_index_file_path(index_file)` - Return the user_index.json path, using BASE_DATA_DIR when none is given.
- [OK] `build_user_index()` - Build an index of all users and their message data.
- [OK] `rebuild_full_index(index_file)` - Rebuild the complete user index from scratch.
- [OK] `rebuild_user_index()` - Rebuild the complete user index.
- [OK] `remove_from_index(user_id, index_file)` - Remove all identifier mappings for a user from the index.
- [OK] `search_users(query, search_fields)` - Search for users based on query string and specified fields.
- [OK] `update_user_index(user_id, index_file)` - Update the user index with current information for a specific user.

Creates flat lookup mappings for fast O(1) user lookups. The UUID is always
indexed; contact identifiers are optional keys.

#### `storage/user_data_operations.py`
**Functions:**
- [OK] `__init__(self)` - Set backup directory and index file path for the current BASE_DATA_DIR.
- [MISSING] `_get_last_interaction(self, user_id)` - No description
- [MISSING] `backup_user_data(self, user_id, include_messages)` - No description
- [MISSING] `delete_user_completely(self, user_id, create_backup)` - No description
- [MISSING] `export_user_data(self, user_id, export_format)` - No description
- [MISSING] `get_user_data_summary(self, user_id)` - No description
- [MISSING] `get_user_message_files(self, user_id)` - No description
- [MISSING] `rebuild_full_index(self)` - No description
- [MISSING] `remove_from_index(self, user_id)` - No description
- [MISSING] `search_users(self, query, search_fields)` - No description
- [MISSING] `update_message_references(self, user_id)` - No description
- [MISSING] `update_user_index(self, user_id)` - No description
**Classes:**
- [OK] `UserDataManager` - Ops/admin facade for backup, export, index, and summaries.
  - [OK] `UserDataManager.__init__(self)` - Set backup directory and index file path for the current BASE_DATA_DIR.
  - [MISSING] `UserDataManager._get_last_interaction(self, user_id)` - No description
  - [MISSING] `UserDataManager.backup_user_data(self, user_id, include_messages)` - No description
  - [MISSING] `UserDataManager.delete_user_completely(self, user_id, create_backup)` - No description
  - [MISSING] `UserDataManager.export_user_data(self, user_id, export_format)` - No description
  - [MISSING] `UserDataManager.get_user_data_summary(self, user_id)` - No description
  - [MISSING] `UserDataManager.get_user_message_files(self, user_id)` - No description
  - [MISSING] `UserDataManager.rebuild_full_index(self)` - No description
  - [MISSING] `UserDataManager.remove_from_index(self, user_id)` - No description
  - [MISSING] `UserDataManager.search_users(self, query, search_fields)` - No description
  - [MISSING] `UserDataManager.update_message_references(self, user_id)` - No description
  - [MISSING] `UserDataManager.update_user_index(self, user_id)` - No description

#### `storage/user_data_presets.py`
**Functions:**
- [OK] `_load_presets_json()` - Load presets from resources/presets.json (cached).
- [OK] `get_predefined_options(field)` - Return predefined options for a personalization field.
- [OK] `get_timezone_options()` - Get timezone options.

#### `storage/user_data_read.py`
**Functions:**
- [OK] `_apply_fields_filter(data, data_type, fields)` - Return *data* narrowed to the requested field selection for *data_type*.
- [OK] `_default_loaders_are_missing()` - Return whether any registered data type lacks a callable loader.
- [OK] `_finalize_get_user_data_payload(user_id, data_type, data)` - Apply field filtering, optional validation/normalization, schedules shape, and metadata.
- [OK] `_load_requested_document(user_id, data_type)` - Load one requested document and return it with its registry metadata.
- [OK] `_requested_data_types(data_types)` - Normalize the public ``data_types`` argument to a new list.
- [OK] `_user_read_is_allowed(user_id)` - Return whether the requested read may access or create user documents.

A user directory must already exist for every read. Non-creating reads also
require the canonical account document, matching ``get_all_user_ids``'s
definition of an existing user without importing the user-management layer.
- [OK] `clear_user_caches(user_id)` - Clear user data caches (delegate to registry).
- [OK] `ensure_unique_ids(data)` - Ensure all messages have unique canonical IDs.
- [OK] `get_user_data(user_id, data_types, fields, auto_create, include_metadata, normalize_on_read)` - Get user data with comprehensive validation.

Returns:
    Dict[str, Any]: User data dictionary, empty dict if failed
- [OK] `load_and_ensure_ids(user_id)` - Load messages for all categories and ensure IDs are unique for a user.

#### `storage/user_data_registry.py`
**Functions:**
- [OK] `_account_default_data(user_id)` - Return default account dict for a user (e.g. when auto-creating).
- [OK] `_account_normalize_after_load(data)` - Normalize account dict after load (ensure email, timezone).
- [OK] `_context_default_data(user_id)` - Return default user context dict (e.g. when auto-creating).
- [MISSING] `_ensure_default_loaders_once()` - No description
- [MISSING] `_get_user_data__load_account(user_id, auto_create)` - No description
- [MISSING] `_get_user_data__load_context(user_id, auto_create)` - No description
- [OK] `_get_user_data__load_impl(user_id, auto_create, cache_key_prefix, file_key, cache_dict, default_data_factory, validate_fn, log_name, normalize_after_load)` - Internal: common load flow for user data (cache, file, default, validate).
- [MISSING] `_get_user_data__load_preferences(user_id, auto_create)` - No description
- [MISSING] `_get_user_data__load_schedules(user_id, auto_create)` - No description
- [MISSING] `_get_user_data__load_tags(user_id, auto_create)` - No description
- [OK] `_preferences_default_data(user_id)` - Return default preferences dict for a user (e.g. when auto-creating).
- [OK] `_save_user_data__persist_validated_profile_file(user_id, file_key, document_type, payload, cache_dict, cache_key_prefix, validate_fn, log_name)` - Shared save path for account/preferences profile JSON (validate, v2 wrap, cache, index).
- [MISSING] `_save_user_data__save_account(user_id, account_data)` - No description
- [MISSING] `_save_user_data__save_context(user_id, context_data)` - No description
- [MISSING] `_save_user_data__save_preferences(user_id, preferences_data)` - No description
- [MISSING] `_save_user_data__save_schedules(user_id, schedules_data)` - No description
- [MISSING] `_save_user_data__save_tags(user_id, tags_data)` - No description
- [OK] `_schedules_default_data(user_id)` - Return default schedules dict for a user (e.g. when auto-creating).
- [OK] `clear_user_caches(user_id)` - Clear user data caches.
- [OK] `get_available_data_types()` - Get list of available data types.
- [OK] `get_data_type_info(data_type)` - Get information about a specific data type.
- [OK] `register_data_loader(data_type, loader_func, file_type, default_fields, metadata_fields, description)` - Register a new data loader for the centralized system.
- [OK] `register_default_loaders()` - Ensure required loaders are registered (idempotent).

#### `storage/user_data_summaries.py`
**Functions:**
- [OK] `_empty_file_summary(user_id)` - Return the empty disk-summary skeleton for one user.
- [OK] `_get_last_interaction(user_id)` - Return ISO timestamp of last interaction, or a default if none found.
- [OK] `_get_user_data_summary__add_core_file_info(file_path, file_type, summary)` - Add file info and special details for a single core file.
- [OK] `_get_user_data_summary__add_file_info(file_path, file_type, summary)` - Add basic file information to the summary.
- [OK] `_get_user_data_summary__add_json_file_detail(file_path, summary, file_type, detail_key, extractor, log_label)` - Load JSON and set summary["files"][file_type][detail_key] = extractor(data).
- [OK] `_get_user_data_summary__add_log_file_info(log_file, log_type, summary)` - Add log file information to the summary.
- [OK] `_get_user_data_summary__add_message_file_info(file_path, category, summary, orphaned)` - Add message file information to the summary.
- [OK] `_get_user_data_summary__add_missing_message_file_info(file_path, category, summary, user_id)` - Add information for missing message files.
- [OK] `_get_user_data_summary__add_special_file_details(file_path, file_type, summary)` - Add special details for specific file types (schedules, sent_messages).
- [OK] `_get_user_data_summary__ensure_message_files(user_id, categories)` - Ensure message files exist for all user categories.
- [OK] `_get_user_data_summary__initialize_summary(user_id)` - Initialize the summary structure with default values.
- [OK] `_get_user_data_summary__process_core_files(user_id, summary)` - Process core user data files (profile, preferences, schedules, etc.).
- [OK] `_get_user_data_summary__process_enabled_message_files(user_id, categories, summary)` - Process message files for enabled categories.
- [OK] `_get_user_data_summary__process_file_types_with_adder(user_id, summary, file_types, adder)` - Resolve path per type; if the file exists call adder(path, file_type, summary).
- [OK] `_get_user_data_summary__process_log_files(user_id, summary)` - Process log files (checkins, chat_interactions).
- [OK] `_get_user_data_summary__process_message_files(user_id, summary)` - Process message files for all user categories.
- [OK] `_get_user_data_summary__process_orphaned_message_files(user_id, categories, message_files, summary)` - Process orphaned message files (categories not enabled but files exist).
- [OK] `get_all_user_summaries()` - Get summaries for all users.
- [OK] `get_user_analytics_summary(user_id)` - Get an analytics summary including interaction patterns and data usage.
- [OK] `get_user_data_summary(user_id)` - Get a comprehensive summary of user data including file counts and sizes.
- [OK] `get_user_summary(user_id)` - Get a summary of user data and message statistics.

#### `storage/user_data_user_info.py`
**Functions:**
- [OK] `_get_user_categories(user_id)` - Resolve categories without a static import (breaks user_management cycle in tooling).
- [OK] `get_user_info_for_data_manager(user_id)` - Get user info using the centralized data structure with validation.

Returns:
    Optional[Dict[str, Any]]: User info dict or None if failed
- [OK] `get_user_message_files(user_id)` - Get all existing message file paths for a user.
- [OK] `update_message_references(user_id)` - Add/update message file references for a user (logged; not persisted).

#### `storage/user_data_v2_base.py`
**Functions:**
- [OK] `normalize_string_list(cls, value)` - Coerce tags or linked_item_ids to a list of stripped, non-empty strings.
- [OK] `v2_schema_validation_error(message)` - Build a Pydantic-native validation error without generic exception raises.
- [MISSING] `validate_optional_timestamp_fields(cls, value)` - No description
- [MISSING] `validate_optional_v2_timestamp(value, field_name)` - No description
- [MISSING] `validate_required_timestamp(cls, value)` - No description
**Classes:**
- [OK] `BaseItemModel` - Shared item fields for v2 task, notebook, list, and journal records.
  - [OK] `BaseItemModel.normalize_string_list(cls, value)` - Coerce tags or linked_item_ids to a list of stripped, non-empty strings.
  - [MISSING] `BaseItemModel.validate_optional_timestamp_fields(cls, value)` - No description
  - [MISSING] `BaseItemModel.validate_required_timestamp(cls, value)` - No description
- [OK] `SourceModel` - Best-known origin of a persisted record.

#### `storage/user_data_v2_envelopes.py`
**Functions:**
- [OK] `validate_v2_document(document_type, data)` - Validate a v2 document and return normalized data plus validation errors.

#### `storage/user_data_validation.py`
**Functions:**
- [OK] `_shared__title_case(text)` - Convert text to title case with special handling for technical terms.
- [OK] `is_valid_category_name(name, max_length, field_name, allow_none)` - Validate that a category name is valid.

Category names should be simple identifiers: alphanumeric, spaces, hyphens, underscores.
This is used for message and check-in categories.

Args:
    name: Category name to validate (can be None if allow_none=True)
    max_length: Maximum allowed length (default: 50)
    field_name: Name of the field being validated (for error messages)
    allow_none: Whether None values are allowed (default: True)

Returns:
    True if category name is valid, False otherwise
- [OK] `is_valid_discord_id(discord_id)` - Validate Discord user ID format.

Discord user IDs are snowflakes (numeric IDs) that are 17-19 digits long.
Empty strings are allowed (Discord ID is optional).

Args:
    discord_id: The Discord user ID to validate

Returns:
    bool: True if valid Discord ID format or empty, False otherwise
- [MISSING] `is_valid_email(email)` - No description
- [MISSING] `is_valid_phone(phone)` - No description
- [OK] `is_valid_string_length(text, max_length, field_name, allow_none)` - Validate that a string is within the specified maximum length.

Args:
    text: String to validate (can be None if allow_none=True)
    max_length: Maximum allowed length
    field_name: Name of the field being validated (for error messages)
    allow_none: Whether None values are allowed

Returns:
    True if string length is valid, False otherwise
- [OK] `validate_new_user_data(user_id, data_updates)` - Validate complete dataset required for a brand-new user.
- [OK] `validate_personalization_data(data)` - Validate *context/personalization* structure.

No field is required; we only type-check fields that are present.
This logic previously lived in the legacy user management utilities.
- [OK] `validate_schedule_periods(periods, category)` - Validate schedule periods and return (is_valid, error_messages).

Args:
    periods: Dictionary of period_name -> period_data
    category: Category name for error messages (e.g., "tasks", "check-ins")

Returns:
    Tuple of (is_valid, list_of_error_messages)
- [MISSING] `validate_schedule_periods__validate_time_format(time_str)` - No description
- [OK] `validate_user_update(user_id, data_type, updates)` - Validate partial updates against the caller's current document snapshot.

#### `storage/user_data_write.py`
**Functions:**
- [MISSING] `_save_user_data__check_cross_file_invariants(user_id, merged_data, valid_types)` - No description
- [MISSING] `_save_user_data__create_backup(user_id, valid_types, create_backup)` - No description
- [MISSING] `_save_user_data__merge_all_types(user_id, data_updates, valid_types, auto_create)` - No description
- [MISSING] `_save_user_data__merge_single_type(user_id, dt, updates, auto_create)` - No description
- [MISSING] `_save_user_data__normalize_data(dt, updated)` - No description
- [MISSING] `_save_user_data__preserve_preference_settings(updated, updates, user_id)` - No description
- [MISSING] `_save_user_data__update_index(user_id, result, update_index)` - No description
- [MISSING] `_save_user_data__validate_data(user_id, data_updates, valid_types, validate_data, is_new_user)` - No description
- [MISSING] `_save_user_data__validate_input(user_id, data_updates)` - No description
- [MISSING] `_save_user_data__write_all_types(user_id, merged_data, valid_types)` - No description
- [OK] `_update_user_section(user_id, section_key, data)` - Save a single user-data section and return whether that section was saved.
- [OK] `_validate_user_id_and_dict(user_id, data, dict_name)` - Validate user_id and that data is a dict. Log and return False if invalid.
- [OK] `save_user_data(user_id, data_updates, auto_create, update_index, create_backup, validate_data)` - Save user data with two-phase approach: merge/validate in Phase 1, write in Phase 2.
- [OK] `save_user_data_transaction(user_id, data_updates, auto_create)` - Atomic wrapper for user data updates.
- [MISSING] `update_channel_preferences(user_id, updates)` - No description
- [MISSING] `update_user_account(user_id, updates)` - No description
- [MISSING] `update_user_context(user_id, updates)` - No description
- [MISSING] `update_user_preferences(user_id, updates)` - No description
- [MISSING] `update_user_schedules(user_id, schedules_data)` - No description

#### `storage/user_id.py`
**Functions:**
- [OK] `is_valid_user_id(user_id)` - Return whether *user_id* is safe for use as one filesystem path segment.

#### `storage/user_item_storage.py`
**Functions:**
- [OK] `ensure_user_subdir(user_id, subdir, init_files)` - Ensure the user's subdirectory exists and optionally create default JSON files.

Args:
    user_id: User identifier.
    subdir: Subdirectory name (e.g. 'notebook', 'tasks').
    init_files: Optional mapping of filename -> default JSON-serializable data.
                Files are created only if missing (e.g. {"tasks.json": {"schema_version": 2, "tasks": []}}).

Returns:
    Path to the subdir, or None on failure.
- [OK] `get_user_subdir_path(user_id, subdir)` - Return the path for a user's subdirectory (e.g. notebook, tasks, events).

Args:
    user_id: User identifier.
    subdir: Subdirectory name under the user data dir (e.g. 'notebook', 'tasks').

Returns:
    Path to the subdir, or None if user_id is invalid.
- [OK] `load_user_json_file(user_id, subdir, filename, default_data)` - Load a JSON file from a user's subdirectory.

Args:
    user_id: User identifier.
    subdir: Subdirectory name (e.g. 'notebook', 'tasks').
    filename: JSON filename (e.g. 'entries.json', 'tasks.json').
    default_data: Returned when file is missing or load fails (must match expected type).

Returns:
    Loaded data (dict or list), or default_data on failure. None if path invalid.
- [OK] `save_user_json_file(user_id, subdir, filename, data)` - Save JSON data to a user's subdirectory. Creates subdir if missing.

Args:
    user_id: User identifier.
    subdir: Subdirectory name (e.g. 'notebook', 'tasks').
    filename: JSON filename.
    data: JSON-serializable dict or list.

Returns:
    True if save succeeded, False otherwise.

#### `storage/whatsapp_state.py`
**Functions:**
- [OK] `__init__(self, path)` - Special Python method
- [MISSING] `cleanup_retention(self)` - No description
- [MISSING] `clear_former_pending(self, user_id, phone)` - No description
- [MISSING] `delete_user(self, user_id)` - No description
- [MISSING] `disconnect_enrollment(self, user_id)` - No description
- [MISSING] `export_user(self, user_id)` - No description
- [MISSING] `pending(self, phone, user_id)` - No description
- [MISSING] `record_inbound(self, phone, timestamp)` - No description
- [MISSING] `remove_pending(self, identifier)` - No description
- [MISSING] `save_pending(self, identifier, phone, user_id, body, kind, task_id)` - No description
- [OK] `update_status(self, sid, status, error)` - Advance a WhatsApp receipt without regressing terminal provider states.
- [MISSING] `window_open(self, phone)` - No description
**Classes:**
- [OK] `WhatsAppState` - Reuse transactional phone-channel primitives in a separate database.
  - [OK] `WhatsAppState.__init__(self, path)` - Special Python method
  - [MISSING] `WhatsAppState.cleanup_retention(self)` - No description
  - [MISSING] `WhatsAppState.clear_former_pending(self, user_id, phone)` - No description
  - [MISSING] `WhatsAppState.delete_user(self, user_id)` - No description
  - [MISSING] `WhatsAppState.disconnect_enrollment(self, user_id)` - No description
  - [MISSING] `WhatsAppState.export_user(self, user_id)` - No description
  - [MISSING] `WhatsAppState.pending(self, phone, user_id)` - No description
  - [MISSING] `WhatsAppState.record_inbound(self, phone, timestamp)` - No description
  - [MISSING] `WhatsAppState.remove_pending(self, identifier)` - No description
  - [MISSING] `WhatsAppState.save_pending(self, identifier, phone, user_id, body, kind, task_id)` - No description
  - [OK] `WhatsAppState.update_status(self, sid, status, error)` - Advance a WhatsApp receipt without regressing terminal provider states.
  - [MISSING] `WhatsAppState.window_open(self, phone)` - No description

### `tasks/` - Task Management

#### `tasks/__init__.py`

#### `tasks/task_breakdown.py`
**Functions:**
- [OK] `_open_children(tasks, parent_id)` - Return active tasks saved under this parent.
- [OK] `_parent_id(task)` - Return the parent task id, or an empty string when this task is top-level.
- [OK] `_task_id(task)` - Return the task id, or an empty string when it is missing.
- [OK] `add_task_subtasks(user_id, task_id, titles)` - Persist reviewed titles as active subtasks under this user's parent task.

Filters invalid/duplicate titles and enforces the open-step limit. Children
inherit the parent's due date, priority, and tags; the parent stays intact.
No AI call is required. Returns a result describing saved steps or a normal
validation/storage failure; unexpected errors return None. Each child is
created separately: a failed later write does not roll back earlier saves.
- [OK] `detach_task_step(user_id, task_id)` - Persist removal of parent_id from an active step owned by ``user_id``.

Keeps the step's other fields, updates its timestamp, and returns a result.
Missing, completed, or already independent tasks return validation messages;
a failed save returns an unsuccessful result and unexpected errors return None.
- [OK] `next_open_step(user_id, task)` - Return the oldest open step under this task, if it has one.
- [OK] `next_open_step_id(user_id, task_id)` - Return the id of the oldest open step under this task, or an empty string.
- [OK] `parse_task_step_lines(text)` - Keep short, unique task titles from a model reply.
- [OK] `suggest_breakdown(user_id, task_id)` - Suggest steps for an active top-level task without saving subtasks.

``user_id`` is the internal account ID; ``task_id`` identifies its parent.
Only an explicit user command/button should set ``explicit_request=True``;
manual mode requires it, and global off/feature disables always win.
Validation failures return an unsuccessful result. Policy/provider failures
set ``unavailable=True`` and offer manual entry; unexpected errors return
None. A successful result contains filtered titles for review, not approval
to persist them. Suggestions may use the provider but never save task data.
**Classes:**
- [OK] `TaskBreakdownResult` - Suggested steps, or the subtasks that were saved.

#### `tasks/task_data_handlers.py`
**Functions:**
- [OK] `_canonical_timestamp(value)` - Return a valid full timestamp string or a current-time fallback.
- [MISSING] `_load_v2_tasks(user_id)` - No description
- [OK] `_normalized_priority(value)` - Normalize task priority to a supported lower-case value.
- [OK] `_nullable_timestamp(value)` - Return a valid full timestamp string, otherwise None.
- [OK] `_runtime_reminders_to_v2(task)` - Return canonical v2 reminder records from runtime task dict.
- [OK] `_runtime_task_to_v2(task)` - Convert a runtime task dictionary to a validated canonical v2 task record.
- [MISSING] `_runtime_tasks_to_v2(tasks)` - No description
- [MISSING] `_save_v2_tasks(user_id, tasks)` - No description
- [MISSING] `_task_v2_to_runtime(task)` - No description
- [OK] `add_tags_to_active_tasks(user_id, task_ids, tags)` - Merge tags into selected active tasks in one file update.
- [MISSING] `apply(data)` - No description
- [OK] `apply(data)` - Update the active task only if its saved snooze matches the settled occurrence.
- [OK] `ensure_task_directory(user_id)` - Ensure the task directory and default JSON files exist for a user.

Returns:
    True if successful, False if user_id invalid or creation failed.
- [OK] `load_active_tasks(user_id)` - Load active tasks for a user.

Returns:
    List of task dicts; empty list if user_id invalid or load failed.
- [OK] `load_completed_tasks(user_id)` - Load completed tasks for a user.

Returns:
    List of task dicts; empty list if user_id invalid or load failed.
- [OK] `runtime_task_completed_at(task)` - Completion timestamp from canonical completion block.
- [OK] `runtime_task_due_date(task)` - Canonical due date (YYYY-MM-DD) from runtime task dict.
- [OK] `runtime_task_due_time(task)` - Canonical due time from runtime task dict.
- [OK] `runtime_task_is_completed(task)` - True if task is completed per v2 status or completion block.
- [OK] `runtime_task_quick_reminder_values(task)` - Quick reminder values from canonical reminders list.
- [MISSING] `runtime_task_recurrence_interval(task)` - No description
- [MISSING] `runtime_task_recurrence_pattern(task)` - No description
- [OK] `runtime_task_scheduled_reminder_periods(task)` - Scheduled reminder period dicts from canonical reminders list.
- [OK] `save_active_tasks(user_id, tasks)` - Save active tasks for a user. Returns True on success.
- [OK] `save_completed_tasks(user_id, tasks)` - Save completed tasks for a user. Returns True on success.
- [OK] `save_task_lists(user_id, active_tasks, completed_tasks)` - Replace active and completed tasks in one write. Returns True on success.
- [OK] `settle_task_reminder(user_id, task_id, expected_snooze, sent_fields)` - Settle a delivery without clearing a concurrently saved deferral.

#### `tasks/task_data_manager.py`
**Functions:**
- [OK] `_calculate_next_due_date(completion_date, recurrence_pattern, recurrence_interval, repeat_after_completion)` - Calculate the next due date for a recurring task.
- [OK] `_completion_fields(completion_data)` - Return the completion record stored on a finished task.
- [OK] `_copy_subtasks_to_next_occurrence(user_id, old_parent_id, new_parent_id, due_date, due_time)` - Save the finished occurrence's steps as open steps on the next one.
- [OK] `_create_next_recurring_task_instance(user_id, completed_task)` - Create the next instance of a recurring task when the current one is completed.
- [OK] `_is_task_or_direct_child(task, found, parent_key)` - Return True for the task itself or a step saved directly under it.
- [OK] `_task_due_date(task)` - Return canonical due date.
- [OK] `_task_due_time(task)` - Return canonical due time.
- [OK] `_task_id(task)` - Return canonical task ID.
- [OK] `_task_matches_identifier(task, task_identifier)` - Match incoming identifier against canonical id/short_id values.
- [OK] `_task_previous_occurrence_id(task)` - Return the task ID that generated this recurring occurrence.
- [OK] `_task_recurrence(task)` - Return recurrence data from canonical structure.
- [OK] `_task_reminder_periods(task)` - Return reminder periods from canonical reminders.
- [OK] `_task_short_id(task)` - Return task short ID from canonical runtime payload.
- [OK] `add_user_task_tag(user_id, tag)` - Add a new tag to the user's tag list (shared tag system).
- [OK] `are_tasks_enabled(user_id)` - Check if task management is enabled for a user.
- [OK] `cleanup_task_reminders(user_id, task_identifier)` - Clean up all reminders for a specific task (``task_identifier`` is the record's canonical ``id`` or resolved id).
- [OK] `complete_task(user_id, task_id, completion_data)` - Mark a task as completed, and finish its open steps with it.
- [OK] `create_task(user_id, title, description, due_date, due_time, priority, reminder_periods, tags, quick_reminders, recurrence_pattern, recurrence_interval, repeat_after_completion, category, links, parent_id, source, linked_item_ids, metadata, recurrence_series_id, previous_occurrence_id)` - Create a new task for a user.
- [OK] `delete_task(user_id, task_id)` - Delete a task (permanently remove it from active or completed lists).
- [OK] `get_task_by_id(user_id, task_id)` - Get a specific task by ID.
- [OK] `get_tasks_due_soon(user_id, days_ahead)` - Get tasks due within the specified number of days.
- [OK] `get_user_task_stats(user_id)` - Get task statistics for a user.
- [OK] `remove_user_task_tag(user_id, tag)` - Remove a tag from the user's tag list (shared tag system).
- [OK] `restore_task(user_id, task_id, restore_steps)` - Restore a completed task to active status.

When restore_steps is true, finished steps of a top-level task come back with it.
- [OK] `schedule_task_reminders(user_id, task_id, reminder_periods)` - Schedule reminders for a specific task based on its reminder periods.
- [OK] `setup_default_task_tags(user_id)` - Set up default tags for a user when task management is first enabled.
- [OK] `update_task(user_id, task_id, updates)` - Update an existing task.

#### `tasks/task_effort.py`
**Functions:**
- [OK] `_append_local_estimates(pending, estimates)` - Add a local minute guess for this response without storing it as a model answer.
- [OK] `_cache_key(task)` - Build a cache key from the task title and description.
- [OK] `estimate_task_efforts(tasks)` - Return minute estimates for active tasks.

A local guess fills a gap for this response only. Only a parsed model
answer is cached, so a timeout or an unavailable model can be retried.
- [OK] `local_task_minutes(task)` - Guess minutes from the title so Home can rank tasks without the model.
- [OK] `parse_task_effort_lines(text, allowed_ids)` - Read `id minutes` lines and keep only ids from this request.

#### `tasks/task_focus.py`
**Functions:**
- [OK] `_days_until_due(task, now_dt)` - Return calendar days until the task due date, or None without one.
- [OK] `_focus_reason(ranked)` - Turn ranking evidence into a short, nonjudgmental explanation.
- [OK] `_leaf_candidates(tasks, now_dt)` - Return unsnoozed open leaf tasks, falling back to eligible parents.
- [MISSING] `_rank_task(task, now_dt)` - No description
- [OK] `_time_band(hour)` - Return the broad day period used by task time-of-day tags.
- [OK] `_urgency(priority, days_until_due)` - Put tasks in broad bands so energy never hides genuinely urgent work.
- [OK] `choose_task_focus(tasks)` - Choose one actionable task while preserving urgency guardrails.
- [OK] `choose_task_focus_for_user(user_id, tasks)` - Choose a focus task with the user's reliable energy and health guidance.
- [OK] `explain_task_focus(task)` - Explain a task's own urgency and effort without exposing health details.
- [OK] `task_focus_energy_is_low(user_id, energy)` - Apply the saved energy threshold used by task ranking.
- [OK] `task_focus_signals(user_id)` - Return today's energy and whether reminders should avoid pressure.
**Classes:**
- [OK] `TaskFocusDecision` - A selected task plus the user-facing reason for selecting it.
- [MISSING] `_RankedTask` - No description

#### `tasks/task_link_helpers.py`
**Functions:**
- [OK] `_replace_url_match(match, urls, seen)` - Record a matched URL and replace it with a space in the remaining text.
- [OK] `build_task_link(url, label)` - Return `{url, label}` when the URL is valid.
- [OK] `extract_urls_from_text(text)` - Return `(urls, remainder)` with web links stripped from *text*.
- [OK] `find_task_link_index(links, matcher)` - Return the index of a link matching URL or label text.
- [OK] `format_task_links_display(links)` - Return a user-facing links block, or empty when there are none.
- [OK] `normalize_task_link_label(raw)` - Return a short display label, or empty when none was provided.
- [OK] `normalize_task_url(raw)` - Return a canonical http(s) URL, or None if the value is not a web link.
- [OK] `parse_link_remainder(remainder, label_hint)` - Parse optional label plus URL from add/remove-link remainder text.
- [OK] `restore_url_case(url, original_message)` - Prefer the URL spelling from the original message when matching is case-insensitive.
- [OK] `sanitize_task_links(raw_links)` - Normalize a links payload into unique `{url, label}` records.

#### `tasks/task_occurrence_skip.py`
**Functions:**
- [OK] `_due_datetime(day, due_time, user_id)` - Return *day* at the task due time, or the user's morning default.
- [OK] `_skip_one_off_occurrence(user_id, task_id, task, now_dt)` - Leave a one-off task on the list and stop pinging until tomorrow morning.
- [OK] `_skip_recurrence_base(task, now_dt)` - Use today's or a still-future due date as the skipped occurrence.
- [OK] `_skip_recurring_occurrence(user_id, task_id, task, now_dt)` - Advance the due date to the next occurrence and wait to ping until then.
- [OK] `_with_skip_note(task, skipped_on, next_due)` - Keep existing notes and record that this occurrence was skipped.
- [OK] `skip_task_occurrence(user_id, task_id)` - Skip this occurrence. Recurring tasks roll forward; one-off tasks stay due.
**Classes:**
- [OK] `TaskOccurrenceSkipResult` - Outcome of skipping one task occurrence.

#### `tasks/task_reference.py`
**Functions:**
- [OK] `_is_recently_touched(task)` - Return True when the task was created, updated, or completed recently.
- [OK] `_recent_user_turns(user_id)` - Return recent user chat lines, oldest first.
- [OK] `_task_recency_key(task)` - Return a sort key from completion, updated_at, then created_at.
- [OK] `_tasks_mentioned_in_turns(tasks, recent_turns)` - Return tasks whose titles appear in recent user turns, longest title first.
- [OK] `action_accepts_pronoun_task(action_name)` - Return True when a planned action can fill TASK_IDENTIFIER with 'that'.
- [OK] `is_pronoun_task_identifier(identifier)` - Return True when the identifier is a follow-up pronoun, not a real task name.
- [OK] `message_uses_task_pronoun(text)` - Return True when the message updates/completes a previously mentioned task.
- [OK] `resolve_lookup_identifier(user_id, identifier)` - Return a concrete task id for pronoun identifiers, or the original identifier.
- [OK] `resolve_pronoun_task(user_id)` - Choose the task a follow-up like 'make that due tomorrow' refers to.

Prefers a title mentioned in recent chat, then a uniquely recent active
task. Does not fall back to a leftover task after a more recent
completion. Returns None when the reference is ambiguous.

#### `tasks/task_reminder_deferrals.py`
**Functions:**
- [OK] `append_reminder_deferral(task, action)` - Append one deferral and discard records older than the bounded history.
- [OK] `normalize_reminder_deferrals(value)` - Return at most the five newest valid snooze and skip records.
- [OK] `reminder_deferral_count(task)` - Return the number of retained snooze and skip records for a task.
- [OK] `repeated_deferral_advice(task)` - Change reminder guidance after repeated deferrals instead of repeating copy.

#### `tasks/task_reminder_delivery.py`
**Functions:**
- [OK] `apply(data)` - Claim a new attempt or update the matching attempt already on disk.
- [OK] `record_reminder_attempt(user_id, task_id, kind, occurrence)` - Claim an occurrence or record the outcome of the current attempt.

Keep the latest daily reminder and latest deferral for each task. An
unfinished attempt left by a previous process has an unknown outcome.

#### `tasks/task_reminder_snooze.py`
**Functions:**
- [OK] `_at_clock_time(day, hhmm)` - Return *day* with hour and minute from an HH:MM string.
- [OK] `_morning_clock(defaults)` - Return the user's morning default as HH:MM.
- [OK] `_resolve_in_amount(phrase, now_dt)` - Parse phrases like 'in 20 minutes' or 'in 2 hours'.
- [OK] `_resolve_next_week(now_dt, defaults)` - Snooze until the same weekday next week at morning.
- [OK] `_resolve_one_hour(now_dt)` - Return one hour from *now_dt*.
- [OK] `_resolve_tonight_or_morning(now_dt, defaults)` - Snooze until tonight, or tomorrow morning when evening/night has started.
- [OK] `_strip_time_words(phrase)` - Remove clock and time-of-day words so a date phrase remains.
- [OK] `_time_of_day_from_phrase(phrase, defaults)` - Return HH:MM when the phrase names morning/afternoon/evening/night.
- [OK] `_tomorrow_morning(now_dt, defaults)` - Return tomorrow at the user's morning default.
- [OK] `is_evening_or_night(now_dt, defaults)` - True when now is at or after the user's evening or night start.
- [OK] `normalize_snooze_option(text)` - Map user text to a snooze option key, or None if it is a custom when-phrase.
- [OK] `parse_custom_snooze_when(phrase)` - Parse a free-form when-phrase into a future local datetime.
- [OK] `parse_task_snooze_until(task)` - Parse ``reminder_snooze_until`` from a runtime or v2 task dict.
- [OK] `resolve_snooze_until(option)` - Return the datetime a snoozed reminder should fire.
- [OK] `snooze_task_reminder(user_id, task_id, option)` - Snooze one task's reminder. Does not change the task due date.
- [OK] `task_reminder_is_snoozed(task, now_dt)` - True when a stored snooze timestamp is still in the future.
- [OK] `tonight_snooze_label(user_id, now_dt)` - Return Tonight, or Tomorrow morning when it is already evening/night.
**Classes:**
- [OK] `TaskReminderSnoozeResult` - Outcome of a reminder snooze request.

#### `tasks/task_reminder_state.py`
**Functions:**
- [OK] `reminder_sent_fields(user_id, now_dt)` - Mark a reminder handed off on the user's local calendar date.

``reminder_sent`` stays true after the first handoff. ``reminder_sent_on``
is the date that blocks a second copy. A later day can send again.
- [OK] `schedule_deferred_task_reminder(user_id, task_id, until)` - Schedule the one-time reminder after a snooze or skip has been saved.

#### `tasks/task_schemas.py`
**Functions:**
- [OK] `discard_retired_task_fields(cls, value)` - Keep existing v2 task files readable after removing task blocking.
- [OK] `sanitize_links(cls, value)` - Normalize link payloads before model construction.
- [OK] `sanitize_tags(cls, value)` - Normalize and validate task tags before model construction.
- [OK] `validate_at(cls, value)` - Require the canonical timestamp of the deferral action.
- [MISSING] `validate_completed_at(cls, value)` - No description
- [MISSING] `validate_completion_status(self)` - No description
- [MISSING] `validate_date(cls, value)` - No description
- [OK] `validate_label(cls, value)` - Normalize an optional short display label for a task link.
- [MISSING] `validate_next_due_date(cls, value)` - No description
- [OK] `validate_parent_id(cls, value)` - Keep a parent task id, or clear an empty one.
- [OK] `validate_recurrence_task_id(cls, value)` - Keep a recurrence lineage task ID, or clear an empty value.
- [OK] `validate_reminder_sent_on(cls, value)` - Store the user-local date of the last successful reminder handoff.
- [OK] `validate_reminder_snooze_until(cls, value)` - Require a canonical timestamp when a reminder snooze is stored.
- [MISSING] `validate_time(cls, value)` - No description
- [OK] `validate_until(cls, value)` - Require a canonical timestamp when the next reminder time is known.
- [OK] `validate_url(cls, value)` - Require an http:// or https:// task link URL.
**Classes:**
- [MISSING] `CompletionModel` - No description
  - [MISSING] `CompletionModel.validate_completed_at(cls, value)` - No description
- [MISSING] `DueModel` - No description
  - [MISSING] `DueModel.validate_date(cls, value)` - No description
  - [MISSING] `DueModel.validate_time(cls, value)` - No description
- [MISSING] `RecurrenceModel` - No description
  - [MISSING] `RecurrenceModel.validate_next_due_date(cls, value)` - No description
  - [OK] `RecurrenceModel.validate_recurrence_task_id(cls, value)` - Keep a recurrence lineage task ID, or clear an empty value.
- [OK] `ReminderDeferralModel` - One bounded record of a task reminder being snoozed or skipped.
  - [OK] `ReminderDeferralModel.validate_at(cls, value)` - Require the canonical timestamp of the deferral action.
  - [OK] `ReminderDeferralModel.validate_until(cls, value)` - Require a canonical timestamp when the next reminder time is known.
- [MISSING] `TaskCollectionV2Model` - No description
- [OK] `TaskLinkModel` - A web link attached to a task (URL plus optional short label).
  - [OK] `TaskLinkModel.validate_label(cls, value)` - Normalize an optional short display label for a task link.
  - [OK] `TaskLinkModel.validate_url(cls, value)` - Require an http:// or https:// task link URL.
- [OK] `TaskManagementError` - Custom exception for task management errors.
- [MISSING] `TaskV2Model` - No description
  - [OK] `TaskV2Model.discard_retired_task_fields(cls, value)` - Keep existing v2 task files readable after removing task blocking.
  - [OK] `TaskV2Model.sanitize_links(cls, value)` - Normalize link payloads before model construction.
  - [OK] `TaskV2Model.sanitize_tags(cls, value)` - Normalize and validate task tags before model construction.
  - [MISSING] `TaskV2Model.validate_completion_status(self)` - No description
  - [OK] `TaskV2Model.validate_parent_id(cls, value)` - Keep a parent task id, or clear an empty one.
  - [OK] `TaskV2Model.validate_reminder_sent_on(cls, value)` - Store the user-local date of the last successful reminder handoff.
  - [OK] `TaskV2Model.validate_reminder_snooze_until(cls, value)` - Require a canonical timestamp when a reminder snooze is stored.

#### `tasks/task_service.py`
**Functions:**
- [MISSING] `_tasks()` - No description
- [OK] `add_one_calendar_month(dt)` - Advance *dt* by one calendar month, clamping the day if necessary.
- [OK] `append_task_description(user_id, task_id, text)` - Append text to a task description (notes field), preserving existing content.
- [OK] `append_task_link(user_id, task_id, url, label)` - Append a web link to a task. Returns added, duplicate, invalid, missing, or limit.
- [OK] `build_task_data_from_template(user_id, template_id)` - Merge template defaults with optional overrides into create_task kwargs.
- [OK] `complete_task(user_id, task_id, completion_data)` - Complete a task, optionally recording an explicit date, time, and notes.
- [MISSING] `create_task(user_id)` - No description
- [OK] `create_task_from_template(user_id, template_id)` - Create a task from a built-in template with optional field overrides.
- [OK] `default_due_date_for_recurring_time(due_time, now_dt)` - Return today for future recurring times, otherwise tomorrow.
- [MISSING] `delete_task(user_id, task_id)` - No description
- [OK] `filter_tasks(user_id, tasks, filter_type, priority_filter, tag_filter, now_dt)` - Apply command task-list filters.
- [OK] `find_most_urgent_task(tasks)` - Find the most urgent task based on overdue status, priority, and due date.
- [OK] `find_task_by_identifier(tasks, identifier)` - Find a task by number, name, canonical id, or short_id.
- [OK] `format_due_date_status(due_date, now_dt, due_time)` - Format due-date status for command display.
- [OK] `format_task_detail_display(task, now_dt)` - Format a single task for Discord detail / ephemeral views.
- [OK] `get_builtin_task_template(name_or_id)` - Return a built-in template by canonical id or user-facing name.
- [OK] `get_completed_task_candidates(tasks, identifier)` - Return completed-task candidates matching id, short_id, number, or title.
- [OK] `get_contextual_task_suggestion(tasks, now_dt)` - Return a state-based suggestion for a task list.
- [OK] `get_custom_task_template_records(user_id)` - Return the signed-in user's saved custom task-template records.
- [OK] `get_recurring_task_defaults(user_id)` - Return recurring-task preference defaults for command task creation.
- [OK] `get_task_candidates(tasks, identifier)` - Return candidate tasks matching identifier by id, number, or name.
- [OK] `get_task_template(user_id, name_or_id)` - Return a built-in or account-owned custom task template.
- [OK] `get_task_templates_help_text(user_id)` - Help snippet listing built-in and account-owned custom templates.
- [MISSING] `get_tasks_due_soon(user_id)` - No description
- [MISSING] `get_user_task_stats(user_id)` - No description
- [OK] `list_task_templates(user_id)` - Return built-in templates plus the user's saved templates.
- [MISSING] `load_active_tasks(user_id)` - No description
- [MISSING] `load_completed_tasks(user_id)` - No description
- [OK] `parse_relative_date(date_str, now_dt)` - Convert relative task due-date strings to YYYY-MM-DD where possible.
- [OK] `parse_time_string(time_str)` - Parse user-facing time text into HH:MM format.
- [OK] `prepare_create_task_data(user_id, entities, now_dt)` - Normalize ParsedCommand entities into task creation fields.
- [OK] `remove_task_link(user_id, task_id, matcher)` - Remove a task link by URL or label. Returns removed, missing, or not_found.
- [MISSING] `restore_task(user_id, task_id, restore_steps)` - No description
- [OK] `sort_tasks_by_priority_and_due_date(tasks)` - Sort active tasks by priority, then due date.
- [OK] `task_identifier(task)` - Return canonical task id for matching and mutations.
- [OK] `task_short_identifier(task)` - Return canonical task short_id (``t...``) for matching and display.
- [MISSING] `update_task(user_id, task_id, updates)` - No description
**Classes:**
- [OK] `PreparedTaskCreateData` - Normalized task fields for command-driven task creation.

#### `tasks/task_simplify.py`
**Functions:**
- [OK] `_description_with_previous_title(task, previous_title)` - Remember the larger title in notes when the visible title shrinks.
- [OK] `simplify_task(user_id, task_id, new_title)` - Replace the task title with a smaller version. Due date stays the same.
**Classes:**
- [OK] `TaskSimplifyResult` - Outcome of shrinking a task title.

#### `tasks/task_tag_helpers.py`
**Functions:**
- [OK] `is_valid_normalized_task_tag(tag)` - Return True when tag matches core.tags validation rules.
- [OK] `normalize_task_tag_filter(tag_filter)` - Normalize a tag filter value for list/search comparisons.
- [OK] `sanitize_task_tags(tags)` - Normalize and validate task tags using the shared core.tags helpers.

#### `tasks/task_templates.py`
**Functions:**
- [OK] `_template_reference(value)` - Return the command-friendly form of a template name.
- [OK] `custom_template_reference(template)` - Return the readable command reference for a custom template.
- [OK] `format_templates_for_help()` - Short bullet list for help text.
- [OK] `get_custom_template(value, name_or_id)` - Find a saved custom template by id, display name, or command reference.
- [OK] `get_template(template_id)` - Return a built-in template by canonical id, or None.
- [OK] `list_builtin_templates()` - Return built-in templates in stable display order.
- [OK] `list_custom_templates(value)` - Build runtime templates from saved preference records.
- [OK] `lookup_builtin_template_id(name)` - Match a user-facing template name or synonym to a canonical built-in template_id.
- [OK] `normalize_custom_task_templates(value)` - Return canonical safe custom-template records.

``strict`` is used by settings writes so malformed input is rejected instead
of silently dropped. Runtime reads stay tolerant of manually edited files.
- [OK] `template_form_defaults(template_id)` - Return Discord/modal field defaults for a built-in template.
- [OK] `to_create_kwargs(self)` - Return non-empty template fields suitable for task creation.
**Classes:**
- [OK] `TaskTemplate` - Static defaults for a repeatable task type.
  - [OK] `TaskTemplate.to_create_kwargs(self)` - Return non-empty template fields suitable for task creation.

#### `tasks/task_time_parsing.py`
**Functions:**
- [OK] `parse_time_string(time_str)` - Parse user-facing time text into HH:MM format.

#### `tasks/task_validation.py`
**Functions:**
- [OK] `is_valid_due_date(value)` - Return True if value is None or a parseable date-only string (YYYY-MM-DD).
- [OK] `is_valid_priority(priority)` - Return True if priority is one of VALID_PRIORITIES (case-insensitive).
- [OK] `is_valid_task_title(title)` - Return True if title is a non-empty string after strip.
- [OK] `validate_tasks_v2_document(data)` - Validate a v2 tasks file envelope and return normalized data plus validation errors.
- [OK] `validate_update_field(field, value)` - Validate a single update field/value for update_task.

Returns:
    (True, None) if valid; (False, reason) if invalid.

### `ui/` - User Interface Components

#### `ui/__init__.py`

#### `ui/admin_actions.py`
**Functions:**
- [OK] `_build_all_users_summary(self, user_ids)` - Build the plain-text all-users summary body.
- [OK] `_build_system_health_report(self)` - Build the system health report text.
- [OK] `_configuration_values(self)` - Return display-ready configuration values for the validation dialog.
- [OK] `_control_sms(self, parent, report, service_manager, create_communication_manager)` - Confirm a specific operation and refresh status without clearing pilot inputs.
- [OK] `_discord_health_lines(self, create_communication_manager)` - Return Discord connectivity health lines.
- [OK] `_installation_lines(self)` - Separate local configuration and artifact counts from readiness checks.
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `_sms_health_lines(self)` - Show only aggregate local state, including unattributed inbound work.
- [OK] `confirm(totals)` - Use the current database state to offer only the applicable action.
- [OK] `force_clean_cache(self, parent)` - Force cache cleanup regardless of schedule.
- [OK] `manage_ai_controls(self, parent)` - Open installation-wide AI controls without a selected account.
- [OK] `open_process_watcher(self, parent)` - Open the process watcher dialog.
- [OK] `show_configuration_help(self, parent_window)` - Show help for fixing configuration issues.
- [OK] `system_health_check(self, parent)` - Perform a basic system health check.
- [OK] `toggle_logging_verbosity(self, parent, menu_action)` - Toggle logging verbosity, update the menu action, and notify the user.
- [OK] `validate_configuration(self, parent)` - Show detailed configuration validation report.
- [OK] `view_all_users_summary(self, parent)` - Show a summary of all users in the system.
- [OK] `view_cache_status(self, parent)` - Show cache cleanup status and information.
- [OK] `view_log_file(self)` - Open the main log file in the default text editor.
**Classes:**
- [OK] `AdminActions` - Run admin/system actions that are not core Qt shell responsibilities.
  - [OK] `AdminActions._build_all_users_summary(self, user_ids)` - Build the plain-text all-users summary body.
  - [OK] `AdminActions._build_system_health_report(self)` - Build the system health report text.
  - [OK] `AdminActions._configuration_values(self)` - Return display-ready configuration values for the validation dialog.
  - [OK] `AdminActions._control_sms(self, parent, report, service_manager, create_communication_manager)` - Confirm a specific operation and refresh status without clearing pilot inputs.
  - [OK] `AdminActions._discord_health_lines(self, create_communication_manager)` - Return Discord connectivity health lines.
  - [OK] `AdminActions._installation_lines(self)` - Separate local configuration and artifact counts from readiness checks.
  - [OK] `AdminActions._sms_health_lines(self)` - Show only aggregate local state, including unattributed inbound work.
  - [OK] `AdminActions.force_clean_cache(self, parent)` - Force cache cleanup regardless of schedule.
  - [OK] `AdminActions.manage_ai_controls(self, parent)` - Open installation-wide AI controls without a selected account.
  - [OK] `AdminActions.open_process_watcher(self, parent)` - Open the process watcher dialog.
  - [OK] `AdminActions.show_configuration_help(self, parent_window)` - Show help for fixing configuration issues.
  - [OK] `AdminActions.system_health_check(self, parent)` - Perform a basic system health check.
  - [OK] `AdminActions.toggle_logging_verbosity(self, parent, menu_action)` - Toggle logging verbosity, update the menu action, and notify the user.
  - [OK] `AdminActions.validate_configuration(self, parent)` - Show detailed configuration validation report.
  - [OK] `AdminActions.view_all_users_summary(self, parent)` - Show a summary of all users in the system.
  - [OK] `AdminActions.view_cache_status(self, parent)` - Show cache cleanup status and information.
  - [OK] `AdminActions.view_log_file(self)` - Open the main log file in the default text editor.

#### `ui/dialog_actions.py`
**Functions:**
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `_require_current_user(parent, current_user)` - Return True when a user is selected; otherwise warn and return False.
- [OK] `create_new_user(self, parent)` - Open the account creator dialog.
- [OK] `edit_user_category(self, parent, current_user, category_combo, editor_label)` - Open the message or schedule editor for the selected user/category.
- [OK] `edit_user_messages(self, parent, current_user, category_combo)` - Open the message editor for the selected user/category.
- [OK] `edit_user_schedules(self, parent, current_user, category_combo)` - Open the schedule editor for the selected user/category.
- [OK] `manage_categories(self, parent, current_user)` - Open category management for the selected user.
- [OK] `manage_checkins(self, parent, current_user)` - Open check-in management for the selected user.
- [OK] `manage_communication_settings(self, parent, current_user)` - Open channel management for the selected user.
- [OK] `manage_google_health_settings(self, parent, current_user)` - Open Google Health connect and status panel for the selected user.
- [OK] `manage_personalization(self, parent, current_user)` - Open personalization settings for the selected user.
- [OK] `manage_phrase_settings(self, parent, current_user)` - Open natural-language phrase settings for the selected user.
- [OK] `manage_task_crud(self, parent, current_user)` - Open task CRUD for the selected user.
- [OK] `manage_tasks(self, parent, current_user)` - Open task management for the selected user.
- [OK] `manage_user_analytics(self, parent, current_user)` - Open user analytics for the selected user.
- [MISSING] `on_save(data)` - No description
- [MISSING] `on_schedule_save()` - No description
- [OK] `open_message_editor(self, parent, current_user, parent_dialog, category)` - Open the message editing window for a specific category.
- [OK] `open_schedule_editor(self, parent, current_user, parent_dialog, category)` - Open the schedule editing window for a specific category.
- [OK] `prepare_current_user_category_editor(self, parent, current_user, category_combo, editor_label)` - Validate user/category selection and load user context for an editor.
**Classes:**
- [OK] `DialogActions` - Opens admin dialogs and wires user-changed refresh callbacks.
  - [OK] `DialogActions.create_new_user(self, parent)` - Open the account creator dialog.
  - [OK] `DialogActions.edit_user_category(self, parent, current_user, category_combo, editor_label)` - Open the message or schedule editor for the selected user/category.
  - [OK] `DialogActions.edit_user_messages(self, parent, current_user, category_combo)` - Open the message editor for the selected user/category.
  - [OK] `DialogActions.edit_user_schedules(self, parent, current_user, category_combo)` - Open the schedule editor for the selected user/category.
  - [OK] `DialogActions.manage_categories(self, parent, current_user)` - Open category management for the selected user.
  - [OK] `DialogActions.manage_checkins(self, parent, current_user)` - Open check-in management for the selected user.
  - [OK] `DialogActions.manage_communication_settings(self, parent, current_user)` - Open channel management for the selected user.
  - [OK] `DialogActions.manage_google_health_settings(self, parent, current_user)` - Open Google Health connect and status panel for the selected user.
  - [OK] `DialogActions.manage_personalization(self, parent, current_user)` - Open personalization settings for the selected user.
  - [OK] `DialogActions.manage_phrase_settings(self, parent, current_user)` - Open natural-language phrase settings for the selected user.
  - [OK] `DialogActions.manage_task_crud(self, parent, current_user)` - Open task CRUD for the selected user.
  - [OK] `DialogActions.manage_tasks(self, parent, current_user)` - Open task management for the selected user.
  - [OK] `DialogActions.manage_user_analytics(self, parent, current_user)` - Open user analytics for the selected user.
  - [OK] `DialogActions.open_message_editor(self, parent, current_user, parent_dialog, category)` - Open the message editing window for a specific category.
  - [OK] `DialogActions.open_schedule_editor(self, parent, current_user, parent_dialog, category)` - Open the schedule editing window for a specific category.
  - [OK] `DialogActions.prepare_current_user_category_editor(self, parent, current_user, category_combo, editor_label)` - Validate user/category selection and load user context for an editor.

#### `ui/dialogs/__init__.py`

#### `ui/dialogs/account_creator_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, communication_manager)` - Initialize the account creator dialog.
- [OK] `_validate_and_accept__build_account_data(self, preferred_name, timezone, channel_data, contact_info, categories, task_settings, checkin_settings, messages_enabled, tasks_enabled, checkins_enabled)` - Build the complete account data structure.
- [OK] `_validate_and_accept__collect_basic_user_info(self)` - Collect basic user information from UI fields.
- [OK] `_validate_and_accept__collect_channel_data(self)` - Collect channel and contact information from widgets.
- [OK] `_validate_and_accept__collect_data(self)` - Collect all data from UI and build account data structure.
- [OK] `_validate_and_accept__collect_feature_settings(self)` - Collect feature enablement states from UI.
- [OK] `_validate_and_accept__collect_widget_data(self)` - Collect data from all widgets.
- [OK] `_validate_and_accept__create_account(self, account_data)` - Create the account via the shared provisioning service.
- [OK] `_validate_and_accept__handle_success(self, display_name)` - Handle successful account creation.
- [OK] `_validate_and_accept__input_errors(self)` - Validate input and show error dialog if validation fails.
- [OK] `_validate_and_accept__show_error_dialog(self, title, message)` - Show an error dialog with the given title and message.
- [OK] `_validate_and_accept__show_success_dialog(self, display_name)` - Show a success dialog for account creation.
- [OK] `accept(self)` - Override accept to prevent automatic dialog closing.
- [OK] `center_dialog(self)` - Center the dialog on the parent window.
- [OK] `close_dialog(self)` - Close the dialog properly.
- [OK] `create_account_dialog(parent, communication_manager)` - Create and show the account creation dialog.
- [OK] `get_account_data(self)` - Get the account data from the form.
- [OK] `keyPressEvent(self, event)` - Handle key press events for the dialog.
- [OK] `load_category_widget(self)` - Load the category selection widget.
- [OK] `load_checkin_settings_widget(self)` - Load the check-in settings widget.
- [OK] `load_message_service_widget(self)` - Load the message service selection widget.
- [OK] `load_task_management_widget(self)` - Load the task management widget.
- [OK] `load_widgets(self)` - Load all the widget UI files into the placeholder widgets.
- [OK] `on_feature_toggled(self, checked)` - Handle feature enablement checkbox toggles.
- [MISSING] `on_personalization_save(data)` - No description
- [OK] `on_preferred_name_changed(self, text)` - Handle preferred name change.

Args:
    text: The new text from the textChanged signal (ignored, we read from widget)
- [OK] `open_personalization_dialog(self)` - Open the personalization dialog.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_dialog(self)` - Set up the dialog properties.
- [OK] `setup_feature_group_boxes(self)` - Setup group boxes for task management and check-ins (no longer collapsible in tab structure).
- [OK] `setup_profile_button(self)` - Setup the profile button.
- [OK] `update_profile_button_state(self)` - Update the profile button to show if profile has been configured.
- [OK] `update_tab_visibility(self)` - Update tab visibility based on feature enablement.
- [OK] `validate_account_data(self)` - Validate the account data.
- [OK] `validate_all_fields_static(preferred_name)` - Static method to validate all fields without UI dependencies.
- [OK] `validate_and_accept(self)` - Validate input and accept the dialog.
- [OK] `validate_input(self)` - Validate the input and return (is_valid, error_message).
- [OK] `validate_preferred_name_static(name)` - Static method to validate preferred name without UI dependencies.
**Classes:**
- [OK] `AccountCreatorDialog` - Account creation dialog using existing UI files.
  - [OK] `AccountCreatorDialog.__init__(self, parent, communication_manager)` - Initialize the account creator dialog.
  - [OK] `AccountCreatorDialog._validate_and_accept__build_account_data(self, preferred_name, timezone, channel_data, contact_info, categories, task_settings, checkin_settings, messages_enabled, tasks_enabled, checkins_enabled)` - Build the complete account data structure.
  - [OK] `AccountCreatorDialog._validate_and_accept__collect_basic_user_info(self)` - Collect basic user information from UI fields.
  - [OK] `AccountCreatorDialog._validate_and_accept__collect_channel_data(self)` - Collect channel and contact information from widgets.
  - [OK] `AccountCreatorDialog._validate_and_accept__collect_data(self)` - Collect all data from UI and build account data structure.
  - [OK] `AccountCreatorDialog._validate_and_accept__collect_feature_settings(self)` - Collect feature enablement states from UI.
  - [OK] `AccountCreatorDialog._validate_and_accept__collect_widget_data(self)` - Collect data from all widgets.
  - [OK] `AccountCreatorDialog._validate_and_accept__create_account(self, account_data)` - Create the account via the shared provisioning service.
  - [OK] `AccountCreatorDialog._validate_and_accept__handle_success(self, display_name)` - Handle successful account creation.
  - [OK] `AccountCreatorDialog._validate_and_accept__input_errors(self)` - Validate input and show error dialog if validation fails.
  - [OK] `AccountCreatorDialog._validate_and_accept__show_error_dialog(self, title, message)` - Show an error dialog with the given title and message.
  - [OK] `AccountCreatorDialog._validate_and_accept__show_success_dialog(self, display_name)` - Show a success dialog for account creation.
  - [OK] `AccountCreatorDialog.accept(self)` - Override accept to prevent automatic dialog closing.
  - [OK] `AccountCreatorDialog.center_dialog(self)` - Center the dialog on the parent window.
  - [OK] `AccountCreatorDialog.close_dialog(self)` - Close the dialog properly.
  - [OK] `AccountCreatorDialog.get_account_data(self)` - Get the account data from the form.
  - [OK] `AccountCreatorDialog.keyPressEvent(self, event)` - Handle key press events for the dialog.
  - [OK] `AccountCreatorDialog.load_category_widget(self)` - Load the category selection widget.
  - [OK] `AccountCreatorDialog.load_checkin_settings_widget(self)` - Load the check-in settings widget.
  - [OK] `AccountCreatorDialog.load_message_service_widget(self)` - Load the message service selection widget.
  - [OK] `AccountCreatorDialog.load_task_management_widget(self)` - Load the task management widget.
  - [OK] `AccountCreatorDialog.load_widgets(self)` - Load all the widget UI files into the placeholder widgets.
  - [OK] `AccountCreatorDialog.on_feature_toggled(self, checked)` - Handle feature enablement checkbox toggles.
  - [OK] `AccountCreatorDialog.on_preferred_name_changed(self, text)` - Handle preferred name change.

Args:
    text: The new text from the textChanged signal (ignored, we read from widget)
  - [OK] `AccountCreatorDialog.open_personalization_dialog(self)` - Open the personalization dialog.
  - [OK] `AccountCreatorDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `AccountCreatorDialog.setup_dialog(self)` - Set up the dialog properties.
  - [OK] `AccountCreatorDialog.setup_feature_group_boxes(self)` - Setup group boxes for task management and check-ins (no longer collapsible in tab structure).
  - [OK] `AccountCreatorDialog.setup_profile_button(self)` - Setup the profile button.
  - [OK] `AccountCreatorDialog.update_profile_button_state(self)` - Update the profile button to show if profile has been configured.
  - [OK] `AccountCreatorDialog.update_tab_visibility(self)` - Update tab visibility based on feature enablement.
  - [OK] `AccountCreatorDialog.validate_account_data(self)` - Validate the account data.
  - [OK] `AccountCreatorDialog.validate_all_fields_static(preferred_name)` - Static method to validate all fields without UI dependencies.
  - [OK] `AccountCreatorDialog.validate_and_accept(self)` - Validate input and accept the dialog.
  - [OK] `AccountCreatorDialog.validate_input(self)` - Validate the input and return (is_valid, error_message).
  - [OK] `AccountCreatorDialog.validate_preferred_name_static(name)` - Static method to validate preferred name without UI dependencies.

#### `ui/dialogs/admin_panel.py`
**Functions:**
- [OK] `__init__(self, parent)` - Initialize the AdminPanelDialog.

Args:
    parent: Parent widget for the dialog
- [OK] `get_admin_data(self)` - Get the admin panel data.

Returns:
    dict: Admin panel data (currently returns empty dict as placeholder)
- [OK] `set_admin_data(self, data)` - Set the admin panel data.

Args:
    data: Admin panel data to set (currently not implemented)
- [OK] `setup_ui(self)` - Setup the UI components.
**Classes:**
- [OK] `AdminPanelDialog` - Dialog for admin panel functionality.
  - [OK] `AdminPanelDialog.__init__(self, parent)` - Initialize the AdminPanelDialog.

Args:
    parent: Parent widget for the dialog
  - [OK] `AdminPanelDialog.get_admin_data(self)` - Get the admin panel data.

Returns:
    dict: Admin panel data (currently returns empty dict as placeholder)
  - [OK] `AdminPanelDialog.set_admin_data(self, data)` - Set the admin panel data.

Args:
    data: Admin panel data to set (currently not implemented)
  - [OK] `AdminPanelDialog.setup_ui(self)` - Setup the UI components.

#### `ui/dialogs/ai_controls_dialog.py`
**Functions:**
- [OK] `__init__(self, parent)` - Build the admin controls and load the effective shared settings.
- [OK] `_environment_changed(self, checked)` - Preview environment defaults before the administrator saves them.
- [OK] `_populate_policy(self, settings)` - Display the global switch and preserve feature choices when AI is off.
- [OK] `_sync_controls(self, _checked)` - Disable inactive controls without discarding the feature selections.
- [OK] `save_settings(self)` - Persist valid choices and keep the draft open if storage fails.
**Classes:**
- [OK] `AIControlsDialog` - Edit shared global and feature-level AI controls without selecting a user.
  - [OK] `AIControlsDialog.__init__(self, parent)` - Build the admin controls and load the effective shared settings.
  - [OK] `AIControlsDialog._environment_changed(self, checked)` - Preview environment defaults before the administrator saves them.
  - [OK] `AIControlsDialog._populate_policy(self, settings)` - Display the global switch and preserve feature choices when AI is off.
  - [OK] `AIControlsDialog._sync_controls(self, _checked)` - Disable inactive controls without discarding the feature selections.
  - [OK] `AIControlsDialog.save_settings(self)` - Persist valid choices and keep the draft open if storage fails.

#### `ui/dialogs/category_management_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [MISSING] `get_selected_categories(self)` - No description
- [OK] `load_user_category_data(self)` - Load user's current category settings
- [OK] `on_enable_messages_toggled(self, checked)` - Handle enable automated messages checkbox toggle.
- [OK] `save_category_settings(self)` - Save the selected categories back to user preferences
- [MISSING] `set_selected_categories(self, categories)` - No description
**Classes:**
- [MISSING] `CategoryManagementDialog` - No description
  - [OK] `CategoryManagementDialog.__init__(self, parent, user_id)` - Initialize the object.
  - [MISSING] `CategoryManagementDialog.get_selected_categories(self)` - No description
  - [OK] `CategoryManagementDialog.load_user_category_data(self)` - Load user's current category settings
  - [OK] `CategoryManagementDialog.on_enable_messages_toggled(self, checked)` - Handle enable automated messages checkbox toggle.
  - [OK] `CategoryManagementDialog.save_category_settings(self)` - Save the selected categories back to user preferences
  - [MISSING] `CategoryManagementDialog.set_selected_categories(self, categories)` - No description

#### `ui/dialogs/channel_management_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [OK] `_on_save_clicked(self)` - Wrapper to handle save button click and show error dialog if needed.
- [MISSING] `get_selected_channel(self)` - No description
- [MISSING] `load_user_channel_data()` - No description
- [MISSING] `save_channel_settings(self)` - No description
- [MISSING] `set_selected_channel(self, channel, value)` - No description
**Classes:**
- [MISSING] `ChannelManagementDialog` - No description
  - [OK] `ChannelManagementDialog.__init__(self, parent, user_id)` - Initialize the object.
  - [OK] `ChannelManagementDialog._on_save_clicked(self)` - Wrapper to handle save button click and show error dialog if needed.
  - [MISSING] `ChannelManagementDialog.get_selected_channel(self)` - No description
  - [MISSING] `ChannelManagementDialog.save_channel_settings(self)` - No description
  - [MISSING] `ChannelManagementDialog.set_selected_channel(self, channel, value)` - No description

#### `ui/dialogs/checkin_management_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [OK] `get_checkin_settings(self)` - Get the current check-in settings.
- [OK] `load_user_checkin_data(self)` - Load the user's current check-in settings
- [MISSING] `on_enable_checkins_toggled(self, checked)` - No description
- [OK] `save_checkin_settings(self)` - Save the check-in settings back to user preferences
- [OK] `set_checkin_settings(self, settings)` - Set the check-in settings.
**Classes:**
- [OK] `CheckinManagementDialog` - Dialog for managing check-in settings.
  - [OK] `CheckinManagementDialog.__init__(self, parent, user_id)` - Initialize the object.
  - [OK] `CheckinManagementDialog.get_checkin_settings(self)` - Get the current check-in settings.
  - [OK] `CheckinManagementDialog.load_user_checkin_data(self)` - Load the user's current check-in settings
  - [MISSING] `CheckinManagementDialog.on_enable_checkins_toggled(self, checked)` - No description
  - [OK] `CheckinManagementDialog.save_checkin_settings(self)` - Save the check-in settings back to user preferences
  - [OK] `CheckinManagementDialog.set_checkin_settings(self, settings)` - Set the check-in settings.

#### `ui/dialogs/dialog_helpers.py`
**Functions:**
- [OK] `handle_dialog_escape_enter_keys(dialog, event)` - Handle Escape (confirm then close) and Enter (ignore) for a dialog.

Use from keyPressEvent: if this returns True, the event was handled;
otherwise call super().keyPressEvent(event).

Args:
    dialog: The dialog widget (used as parent for QMessageBox).
    event: The key event.
    cancel_title: Title for the Escape confirmation (e.g. "Cancel Account Creation").
    on_escape_confirm: Callable with no args, invoked when user confirms cancel (e.g. self.reject).

Returns:
    True if the event was handled; False if the dialog should chain to super().

#### `ui/dialogs/google_health_settings_dialog.py`
**Functions:**
- [OK] `__init__(self, user_id)` - Special Python method
- [OK] `__init__(self, user_id)` - Special Python method
- [OK] `__init__(self, parent, user_id)` - Build the connect panel for ``user_id`` (admin UI).
- [MISSING] `_on_connect_finished(self, success, error)` - No description
- [OK] `_on_sync_finished(self)` - Refresh persisted status and explain the next action on failure.
- [OK] `_on_sync_result(self, success)` - Remember the result while retaining worker references until exit.
- [MISSING] `_set_actions_enabled(self, enabled)` - No description
- [OK] `_sync(self)` - Return a safe failure result while the outer worker owns completion.
- [OK] `closeEvent(self, event)` - Do not destroy a running sync thread when the window is closed.
- [MISSING] `delete_data(self)` - No description
- [OK] `done(self, result)` - Keep the dialog alive while its background worker owns a thread.
- [MISSING] `enable_health(self)` - No description
- [MISSING] `pause_health(self)` - No description
- [MISSING] `refresh_status(self)` - No description
- [MISSING] `run(self)` - No description
- [OK] `run(self)` - Always report completion, including unexpected backend failures.
- [OK] `save_personalization(self)` - Save independent opt-outs without enabling the account feature.
- [MISSING] `start_connect(self)` - No description
- [OK] `sync_now(self)` - Start one sync; keep account controls locked until its thread exits.
**Classes:**
- [OK] `GoogleHealthSettingsDialog` - Per-user Google Health connect panel for the admin UI.
  - [OK] `GoogleHealthSettingsDialog.__init__(self, parent, user_id)` - Build the connect panel for ``user_id`` (admin UI).
  - [MISSING] `GoogleHealthSettingsDialog._on_connect_finished(self, success, error)` - No description
  - [OK] `GoogleHealthSettingsDialog._on_sync_finished(self)` - Refresh persisted status and explain the next action on failure.
  - [OK] `GoogleHealthSettingsDialog._on_sync_result(self, success)` - Remember the result while retaining worker references until exit.
  - [MISSING] `GoogleHealthSettingsDialog._set_actions_enabled(self, enabled)` - No description
  - [OK] `GoogleHealthSettingsDialog.closeEvent(self, event)` - Do not destroy a running sync thread when the window is closed.
  - [MISSING] `GoogleHealthSettingsDialog.delete_data(self)` - No description
  - [OK] `GoogleHealthSettingsDialog.done(self, result)` - Keep the dialog alive while its background worker owns a thread.
  - [MISSING] `GoogleHealthSettingsDialog.enable_health(self)` - No description
  - [MISSING] `GoogleHealthSettingsDialog.pause_health(self)` - No description
  - [MISSING] `GoogleHealthSettingsDialog.refresh_status(self)` - No description
  - [OK] `GoogleHealthSettingsDialog.save_personalization(self)` - Save independent opt-outs without enabling the account feature.
  - [MISSING] `GoogleHealthSettingsDialog.start_connect(self)` - No description
  - [OK] `GoogleHealthSettingsDialog.sync_now(self)` - Start one sync; keep account controls locked until its thread exits.
- [OK] `_ConnectFlowWorker` - Background worker that runs the blocking OAuth connect flow.
  - [OK] `_ConnectFlowWorker.__init__(self, user_id)` - Special Python method
  - [MISSING] `_ConnectFlowWorker.run(self)` - No description
- [OK] `_SyncFlowWorker` - Run the shared blocking sync operation outside the UI thread.
  - [OK] `_SyncFlowWorker.__init__(self, user_id)` - Special Python method
  - [OK] `_SyncFlowWorker._sync(self)` - Return a safe failure result while the outer worker owns completion.
  - [OK] `_SyncFlowWorker.run(self)` - Always report completion, including unexpected backend failures.

#### `ui/dialogs/message_editor_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, category, message_data)` - Initialize the message edit dialog.
- [OK] `__init__(self, parent, user_id, category)` - Initialize the message editor dialog.
- [OK] `_message_period_choices(user_id, category, message)` - Return configured and currently selected periods without losing custom names.
- [OK] `_runtime_template_days(message)` - Return day codes from the v2 nested ``schedule`` dict (``days``).
- [OK] `_runtime_template_id(message)` - Return canonical template ``id`` when present.
- [OK] `_runtime_template_periods(message)` - Return period codes from the v2 nested ``schedule`` dict (``periods``).
- [OK] `_runtime_template_text(message)` - Return template body text from the v2 ``text`` field.
- [OK] `add_new_message(self)` - Add a new message.
- [OK] `delete_message_by_row(self, row)` - Delete message at the specified row.
- [OK] `edit_message_by_row(self, row)` - Edit message at the specified row.
- [OK] `edit_selected_message(self, item)` - Edit the selected message.
- [OK] `load_message_data(self)` - Load existing message data if editing.
- [OK] `load_messages(self)` - Load messages for the category.
- [OK] `open_message_editor_dialog(parent, user_id, category)` - Open the message editor dialog.
- [OK] `populate_table(self)` - Populate the table with messages.
- [OK] `save_message(self)` - Save the message data.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_initial_state(self)` - Setup initial dialog state.
- [OK] `setup_ui(self)` - Setup the UI components.
- [OK] `show_no_messages_state(self)` - Show state when no messages are found.
- [OK] `update_message_count(self)` - Update the message count label.
**Classes:**
- [OK] `MessageEditDialog` - Dialog for editing or adding a message.
  - [OK] `MessageEditDialog.__init__(self, parent, user_id, category, message_data)` - Initialize the message edit dialog.
  - [OK] `MessageEditDialog.load_message_data(self)` - Load existing message data if editing.
  - [OK] `MessageEditDialog.save_message(self)` - Save the message data.
  - [OK] `MessageEditDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `MessageEditDialog.setup_ui(self)` - Setup the UI components.
- [OK] `MessageEditorDialog` - Dialog for managing messages in a category.
  - [OK] `MessageEditorDialog.__init__(self, parent, user_id, category)` - Initialize the message editor dialog.
  - [OK] `MessageEditorDialog.add_new_message(self)` - Add a new message.
  - [OK] `MessageEditorDialog.delete_message_by_row(self, row)` - Delete message at the specified row.
  - [OK] `MessageEditorDialog.edit_message_by_row(self, row)` - Edit message at the specified row.
  - [OK] `MessageEditorDialog.edit_selected_message(self, item)` - Edit the selected message.
  - [OK] `MessageEditorDialog.load_messages(self)` - Load messages for the category.
  - [OK] `MessageEditorDialog.populate_table(self)` - Populate the table with messages.
  - [OK] `MessageEditorDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `MessageEditorDialog.setup_initial_state(self)` - Setup initial dialog state.
  - [OK] `MessageEditorDialog.show_no_messages_state(self)` - Show state when no messages are found.
  - [OK] `MessageEditorDialog.update_message_count(self)` - Update the message count label.

#### `ui/dialogs/natural_language_settings_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Special Python method
- [MISSING] `load_settings(self)` - No description
- [MISSING] `save_settings(self)` - No description
**Classes:**
- [OK] `NaturalLanguageSettingsDialog` - Edit preferences.natural_language_defaults for one user.
  - [OK] `NaturalLanguageSettingsDialog.__init__(self, parent, user_id)` - Special Python method
  - [MISSING] `NaturalLanguageSettingsDialog.load_settings(self)` - No description
  - [MISSING] `NaturalLanguageSettingsDialog.save_settings(self)` - No description

#### `ui/dialogs/process_watcher_dialog.py`
**Functions:**
- [OK] `__init__(self, parent)` - Initialize the ProcessWatcherDialog.

Args:
    parent: Parent widget for the dialog
- [OK] `_update_process_details_from_table(self, table, table_label)` - Update the detail pane from the selected row in a process table.
- [OK] `closeEvent(self, event)` - Handle dialog close event.
- [OK] `on_process_selected(self)` - Handle process selection change.
- [OK] `refresh_processes(self)` - Refresh the process information.
- [OK] `setup_all_processes_tab(self)` - Setup the tab showing all Python processes.
- [OK] `setup_mhm_processes_tab(self)` - Setup the tab showing MHM-specific processes.
- [OK] `setup_process_details_tab(self)` - Setup the tab showing detailed process information.
- [OK] `setup_timer(self)` - Setup the auto-refresh timer.
- [OK] `setup_ui(self)` - Setup the UI components.
- [OK] `show_process_details(self, pid)` - Show detailed information about a process.
- [OK] `toggle_auto_refresh(self)` - Toggle auto-refresh functionality.
- [OK] `update_all_processes(self)` - Update the all processes table.
- [OK] `update_mhm_processes(self)` - Update the MHM processes table.
- [OK] `update_process_details_from_all(self)` - Update process details from all processes table.
- [OK] `update_process_details_from_mhm(self)` - Update process details from MHM processes table.
**Classes:**
- [OK] `ProcessWatcherDialog` - Dialog for monitoring Python processes and their associations.
  - [OK] `ProcessWatcherDialog.__init__(self, parent)` - Initialize the ProcessWatcherDialog.

Args:
    parent: Parent widget for the dialog
  - [OK] `ProcessWatcherDialog._update_process_details_from_table(self, table, table_label)` - Update the detail pane from the selected row in a process table.
  - [OK] `ProcessWatcherDialog.closeEvent(self, event)` - Handle dialog close event.
  - [OK] `ProcessWatcherDialog.on_process_selected(self)` - Handle process selection change.
  - [OK] `ProcessWatcherDialog.refresh_processes(self)` - Refresh the process information.
  - [OK] `ProcessWatcherDialog.setup_all_processes_tab(self)` - Setup the tab showing all Python processes.
  - [OK] `ProcessWatcherDialog.setup_mhm_processes_tab(self)` - Setup the tab showing MHM-specific processes.
  - [OK] `ProcessWatcherDialog.setup_process_details_tab(self)` - Setup the tab showing detailed process information.
  - [OK] `ProcessWatcherDialog.setup_timer(self)` - Setup the auto-refresh timer.
  - [OK] `ProcessWatcherDialog.setup_ui(self)` - Setup the UI components.
  - [OK] `ProcessWatcherDialog.show_process_details(self, pid)` - Show detailed information about a process.
  - [OK] `ProcessWatcherDialog.toggle_auto_refresh(self)` - Toggle auto-refresh functionality.
  - [OK] `ProcessWatcherDialog.update_all_processes(self)` - Update the all processes table.
  - [OK] `ProcessWatcherDialog.update_mhm_processes(self)` - Update the MHM processes table.
  - [OK] `ProcessWatcherDialog.update_process_details_from_all(self)` - Update process details from all processes table.
  - [OK] `ProcessWatcherDialog.update_process_details_from_mhm(self)` - Update process details from MHM processes table.

#### `ui/dialogs/schedule_editor_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, category, on_save)` - Initialize the object.
- [OK] `_after_add_period(self, period_widget)` - Set creation order and resort after adding a period (for add_period_row_to_layout).
- [OK] `_trigger_rescheduling(self)` - Ask the running service to rebuild this category's send times.
- [OK] `accept(self)` - Override accept to prevent automatic dialog closing.
- [OK] `add_new_period(self, period_name, period_data)` - Add a new period row using the PeriodRowWidget.
- [OK] `cancel(self)` - Cancel the dialog.
- [OK] `center_dialog(self)` - Center the dialog on the parent window.
- [OK] `close_dialog(self)` - Close the dialog properly after successful save.
- [OK] `collect_period_data(self)` - Collect period data using the new reusable function.
- [OK] `find_lowest_available_period_number(self)` - Find the lowest available number for new period names.
- [OK] `get_schedule_data(self)` - Get the current schedule data.
- [MISSING] `guard(rw)` - No description
- [OK] `handle_save(self)` - Handle save button click - prevents dialog closure on validation errors.
- [OK] `load_existing_data(self)` - Load existing schedule data using the new reusable function.
- [OK] `number_from_widget(w)` - Return the message period number encoded in this widget's name.
- [OK] `open_schedule_editor(parent, user_id, category, on_save)` - Open the schedule editor dialog.
- [OK] `remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
- [OK] `resort_period_widgets(self)` - Re-sort the period widgets to maintain proper order (ALL at bottom).
- [OK] `save_schedule(self)` - Save the schedule data.
- [OK] `set_schedule_data(self, data)` - Set the schedule data.
- [OK] `setup_functionality(self)` - Setup the functionality and connect signals.
- [OK] `sort_key(widget)` - Generate a sort key for period widgets.

Args:
    widget: PeriodRowWidget instance to generate sort key for

Returns:
    Tuple of (priority, sort_value) where priority determines position
    (ALL periods get highest priority to appear last)
- [OK] `undo_last_delete(self)` - Undo the last deletion.
**Classes:**
- [OK] `ScheduleEditorDialog` - Dialog for editing schedules.
  - [OK] `ScheduleEditorDialog.__init__(self, parent, user_id, category, on_save)` - Initialize the object.
  - [OK] `ScheduleEditorDialog._after_add_period(self, period_widget)` - Set creation order and resort after adding a period (for add_period_row_to_layout).
  - [OK] `ScheduleEditorDialog._trigger_rescheduling(self)` - Ask the running service to rebuild this category's send times.
  - [OK] `ScheduleEditorDialog.accept(self)` - Override accept to prevent automatic dialog closing.
  - [OK] `ScheduleEditorDialog.add_new_period(self, period_name, period_data)` - Add a new period row using the PeriodRowWidget.
  - [OK] `ScheduleEditorDialog.cancel(self)` - Cancel the dialog.
  - [OK] `ScheduleEditorDialog.center_dialog(self)` - Center the dialog on the parent window.
  - [OK] `ScheduleEditorDialog.close_dialog(self)` - Close the dialog properly after successful save.
  - [OK] `ScheduleEditorDialog.collect_period_data(self)` - Collect period data using the new reusable function.
  - [OK] `ScheduleEditorDialog.find_lowest_available_period_number(self)` - Find the lowest available number for new period names.
  - [OK] `ScheduleEditorDialog.get_schedule_data(self)` - Get the current schedule data.
  - [OK] `ScheduleEditorDialog.handle_save(self)` - Handle save button click - prevents dialog closure on validation errors.
  - [OK] `ScheduleEditorDialog.load_existing_data(self)` - Load existing schedule data using the new reusable function.
  - [OK] `ScheduleEditorDialog.remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
  - [OK] `ScheduleEditorDialog.resort_period_widgets(self)` - Re-sort the period widgets to maintain proper order (ALL at bottom).
  - [OK] `ScheduleEditorDialog.save_schedule(self)` - Save the schedule data.
  - [OK] `ScheduleEditorDialog.set_schedule_data(self, data)` - Set the schedule data.
  - [OK] `ScheduleEditorDialog.setup_functionality(self)` - Setup the functionality and connect signals.
  - [OK] `ScheduleEditorDialog.undo_last_delete(self)` - Undo the last deletion.

#### `ui/dialogs/task_completion_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, task_title)` - Initialize the task completion dialog.
- [OK] `get_completion_data(self)` - Get all completion data as a dictionary.
- [OK] `get_completion_date(self)` - Get completion date as string.
- [OK] `get_completion_notes(self)` - Get completion notes.
- [OK] `get_completion_time(self)` - Get completion time as 24-hour format string.
- [OK] `setup_completion_time_components(self)` - Setup the completion time input components.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_ui(self)` - Setup the UI components.
**Classes:**
- [OK] `TaskCompletionDialog` - Dialog for specifying task completion details.
  - [OK] `TaskCompletionDialog.__init__(self, parent, task_title)` - Initialize the task completion dialog.
  - [OK] `TaskCompletionDialog.get_completion_data(self)` - Get all completion data as a dictionary.
  - [OK] `TaskCompletionDialog.get_completion_date(self)` - Get completion date as string.
  - [OK] `TaskCompletionDialog.get_completion_notes(self)` - Get completion notes.
  - [OK] `TaskCompletionDialog.get_completion_time(self)` - Get completion time as 24-hour format string.
  - [OK] `TaskCompletionDialog.setup_completion_time_components(self)` - Setup the completion time input components.
  - [OK] `TaskCompletionDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `TaskCompletionDialog.setup_ui(self)` - Setup the UI components.

#### `ui/dialogs/task_crud_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the task CRUD dialog.
- [OK] `_confirm_yes_no(self, title, message)` - Show a Yes/No confirmation dialog. Returns True if the user chose Yes.
- [OK] `_delete_selected_from_table(self, table)` - Delete all selected rows in the given table.
- [OK] `_report_batch_result(self, failed_titles)` - Show success or a list of failed titles after a batch action.
- [OK] `add_new_task(self)` - Open dialog to add a new task.
- [OK] `apply_priority_to_selected_tasks(self)` - Assign the chosen priority to every selected active task.
- [OK] `complete_selected_task(self)` - Mark the selected task(s) as completed.
- [OK] `delete_completed_task(self)` - Permanently delete selected completed task(s).
- [OK] `delete_selected_task(self)` - Delete the selected active task(s).
- [OK] `edit_selected_task(self)` - Edit the selected task.
- [OK] `get_selected_task_ids(self, table)` - Get task IDs for all selected rows in the given table.
- [OK] `get_selected_task_pairs(self, table)` - Return [(task_id, title), ...] for selected rows in the given table.
- [OK] `load_data(self)` - Load all task data and update displays.
- [OK] `refresh_active_tasks(self)` - Refresh the active tasks table.
- [OK] `refresh_completed_tasks(self)` - Refresh the completed tasks table.
- [OK] `restore_selected_task(self)` - Restore selected completed task(s) to active status.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_ui(self)` - Setup the UI components.
- [OK] `update_statistics(self)` - Update the statistics display.
**Classes:**
- [OK] `TaskCrudDialog` - Dialog for full CRUD operations on tasks.
  - [OK] `TaskCrudDialog.__init__(self, parent, user_id)` - Initialize the task CRUD dialog.
  - [OK] `TaskCrudDialog._confirm_yes_no(self, title, message)` - Show a Yes/No confirmation dialog. Returns True if the user chose Yes.
  - [OK] `TaskCrudDialog._delete_selected_from_table(self, table)` - Delete all selected rows in the given table.
  - [OK] `TaskCrudDialog._report_batch_result(self, failed_titles)` - Show success or a list of failed titles after a batch action.
  - [OK] `TaskCrudDialog.add_new_task(self)` - Open dialog to add a new task.
  - [OK] `TaskCrudDialog.apply_priority_to_selected_tasks(self)` - Assign the chosen priority to every selected active task.
  - [OK] `TaskCrudDialog.complete_selected_task(self)` - Mark the selected task(s) as completed.
  - [OK] `TaskCrudDialog.delete_completed_task(self)` - Permanently delete selected completed task(s).
  - [OK] `TaskCrudDialog.delete_selected_task(self)` - Delete the selected active task(s).
  - [OK] `TaskCrudDialog.edit_selected_task(self)` - Edit the selected task.
  - [OK] `TaskCrudDialog.get_selected_task_ids(self, table)` - Get task IDs for all selected rows in the given table.
  - [OK] `TaskCrudDialog.get_selected_task_pairs(self, table)` - Return [(task_id, title), ...] for selected rows in the given table.
  - [OK] `TaskCrudDialog.load_data(self)` - Load all task data and update displays.
  - [OK] `TaskCrudDialog.refresh_active_tasks(self)` - Refresh the active tasks table.
  - [OK] `TaskCrudDialog.refresh_completed_tasks(self)` - Refresh the completed tasks table.
  - [OK] `TaskCrudDialog.restore_selected_task(self)` - Restore selected completed task(s) to active status.
  - [OK] `TaskCrudDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `TaskCrudDialog.setup_ui(self)` - Setup the UI components.
  - [OK] `TaskCrudDialog.update_statistics(self)` - Update the statistics display.

#### `ui/dialogs/task_edit_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, task_data)` - Initialize the task edit dialog.
- [OK] `_add_time_combos_to_layout(layout, hhmm)` - Create hour/minute/AM-PM combos, optionally set from HH:MM, and add them to layout.
- [OK] `_hhmm_from_combos(hour_combo, minute_combo, ampm_combo)` - Return 24-hour HH:MM from hour/minute/AM-PM combos, or empty if incomplete.
- [OK] `_time_combos_from_hhmm(hour_combo, minute_combo, ampm_combo, hhmm)` - Set hour/minute/AM-PM combos from a 24-hour HH:MM string.
- [OK] `add_reminder_period(self)` - Add a new reminder period.
- [OK] `apply_selected_template(self, index)` - Prefill the new-task form from the selected shared template.
- [OK] `collect_quick_reminders(self)` - Collect quick reminder options.
- [OK] `collect_recurring_task_data(self)` - Collect recurring task settings from the form.
- [OK] `collect_reminder_periods(self)` - Collect reminder period data from the UI.
- [OK] `collect_selected_tags(self)` - Collect selected tags from the tag widget.
- [OK] `delete_reminder_period(self, index)` - Delete a reminder period.
- [OK] `get_due_time_as_24h(self)` - Get due time as 24-hour format string.
- [OK] `load_recurring_task_data(self)` - Load recurring task data into the form.
- [OK] `load_task_data(self)` - Load existing task data into the form.
- [OK] `on_hour_changed(self, hour_text)` - Handle hour selection change.
- [OK] `on_minute_changed(self, minute_text)` - Handle minute selection change.
- [OK] `on_no_due_date_toggled(self, checked)` - Handle No Due Date checkbox toggle.
- [OK] `on_recurring_pattern_changed(self, pattern_text)` - Handle recurring pattern selection change.
- [OK] `render_reminder_period_row(self, index, period)` - Render a single reminder period row.
- [OK] `render_reminder_periods(self)` - Render the reminder periods in the UI.
- [OK] `save_task(self)` - Save the task data.
- [OK] `set_due_time_from_24h(self, time)` - Set due time components from 24-hour time.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_due_time_components(self)` - Setup the due time input components.
- [OK] `setup_recurring_task_components(self)` - Setup the recurring task input components.
- [OK] `setup_template_picker(self)` - Add built-in and account-owned templates to the new-task form.
- [OK] `setup_ui(self)` - Setup the UI components.
- [OK] `validate_form(self)` - Validate the form data.
**Classes:**
- [OK] `TaskEditDialog` - Dialog for creating or editing tasks.
  - [OK] `TaskEditDialog.__init__(self, parent, user_id, task_data)` - Initialize the task edit dialog.
  - [OK] `TaskEditDialog.add_reminder_period(self)` - Add a new reminder period.
  - [OK] `TaskEditDialog.apply_selected_template(self, index)` - Prefill the new-task form from the selected shared template.
  - [OK] `TaskEditDialog.collect_quick_reminders(self)` - Collect quick reminder options.
  - [OK] `TaskEditDialog.collect_recurring_task_data(self)` - Collect recurring task settings from the form.
  - [OK] `TaskEditDialog.collect_reminder_periods(self)` - Collect reminder period data from the UI.
  - [OK] `TaskEditDialog.collect_selected_tags(self)` - Collect selected tags from the tag widget.
  - [OK] `TaskEditDialog.delete_reminder_period(self, index)` - Delete a reminder period.
  - [OK] `TaskEditDialog.get_due_time_as_24h(self)` - Get due time as 24-hour format string.
  - [OK] `TaskEditDialog.load_recurring_task_data(self)` - Load recurring task data into the form.
  - [OK] `TaskEditDialog.load_task_data(self)` - Load existing task data into the form.
  - [OK] `TaskEditDialog.on_hour_changed(self, hour_text)` - Handle hour selection change.
  - [OK] `TaskEditDialog.on_minute_changed(self, minute_text)` - Handle minute selection change.
  - [OK] `TaskEditDialog.on_no_due_date_toggled(self, checked)` - Handle No Due Date checkbox toggle.
  - [OK] `TaskEditDialog.on_recurring_pattern_changed(self, pattern_text)` - Handle recurring pattern selection change.
  - [OK] `TaskEditDialog.render_reminder_period_row(self, index, period)` - Render a single reminder period row.
  - [OK] `TaskEditDialog.render_reminder_periods(self)` - Render the reminder periods in the UI.
  - [OK] `TaskEditDialog.save_task(self)` - Save the task data.
  - [OK] `TaskEditDialog.set_due_time_from_24h(self, time)` - Set due time components from 24-hour time.
  - [OK] `TaskEditDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `TaskEditDialog.setup_due_time_components(self)` - Setup the due time input components.
  - [OK] `TaskEditDialog.setup_recurring_task_components(self)` - Setup the recurring task input components.
  - [OK] `TaskEditDialog.setup_template_picker(self)` - Add built-in and account-owned templates to the new-task form.
  - [OK] `TaskEditDialog.setup_ui(self)` - Setup the UI components.
  - [OK] `TaskEditDialog.validate_form(self)` - Validate the form data.

#### `ui/dialogs/task_management_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [MISSING] `get_statistics(self)` - No description
- [MISSING] `on_enable_task_management_toggled(self, checked)` - No description
- [OK] `save_task_settings(self)` - Save the task settings.
**Classes:**
- [MISSING] `TaskManagementDialog` - No description
  - [OK] `TaskManagementDialog.__init__(self, parent, user_id)` - Initialize the object.
  - [MISSING] `TaskManagementDialog.get_statistics(self)` - No description
  - [MISSING] `TaskManagementDialog.on_enable_task_management_toggled(self, checked)` - No description
  - [OK] `TaskManagementDialog.save_task_settings(self)` - Save the task settings.

#### `ui/dialogs/user_analytics_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the user analytics dialog.
- [OK] `configure_tab_visibility(self)` - Configure which tabs are visible based on available data.
- [OK] `detect_available_data_types(self)` - Detect what types of data are available and configure tab visibility.
- [OK] `load_analytics_data(self)` - Load and display analytics data.
- [OK] `load_habits_data(self)` - Load and display habit analytics.
- [OK] `load_mood_data(self)` - Load and display mood analytics.
- [OK] `load_overview_data(self)` - Load and display overview analytics.
- [OK] `load_quantitative_data(self)` - Load and display quantitative analytics.
- [OK] `load_sleep_data(self)` - Load and display sleep analytics.
- [OK] `on_time_period_changed(self, index)` - Handle time period selection change.
- [OK] `open_user_analytics_dialog(parent, user_id)` - Open the user analytics dialog.
- [OK] `refresh_analytics(self)` - Refresh all analytics data.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_initial_state(self)` - Setup initial dialog state.
- [OK] `show_error_state(self, error_message)` - Show error state with message.
- [OK] `show_loading_state(self)` - Show loading state while data is being processed.
**Classes:**
- [OK] `UserAnalyticsDialog` - Dialog for displaying comprehensive user analytics.
  - [OK] `UserAnalyticsDialog.__init__(self, parent, user_id)` - Initialize the user analytics dialog.
  - [OK] `UserAnalyticsDialog.configure_tab_visibility(self)` - Configure which tabs are visible based on available data.
  - [OK] `UserAnalyticsDialog.detect_available_data_types(self)` - Detect what types of data are available and configure tab visibility.
  - [OK] `UserAnalyticsDialog.load_analytics_data(self)` - Load and display analytics data.
  - [OK] `UserAnalyticsDialog.load_habits_data(self)` - Load and display habit analytics.
  - [OK] `UserAnalyticsDialog.load_mood_data(self)` - Load and display mood analytics.
  - [OK] `UserAnalyticsDialog.load_overview_data(self)` - Load and display overview analytics.
  - [OK] `UserAnalyticsDialog.load_quantitative_data(self)` - Load and display quantitative analytics.
  - [OK] `UserAnalyticsDialog.load_sleep_data(self)` - Load and display sleep analytics.
  - [OK] `UserAnalyticsDialog.on_time_period_changed(self, index)` - Handle time period selection change.
  - [OK] `UserAnalyticsDialog.refresh_analytics(self)` - Refresh all analytics data.
  - [OK] `UserAnalyticsDialog.setup_connections(self)` - Setup signal connections.
  - [OK] `UserAnalyticsDialog.setup_initial_state(self)` - Setup initial dialog state.
  - [OK] `UserAnalyticsDialog.show_error_state(self, error_message)` - Show error state with message.
  - [OK] `UserAnalyticsDialog.show_loading_state(self)` - Show loading state while data is being processed.

#### `ui/dialogs/user_profile_dialog.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, on_save, existing_data)` - Initialize the object.
- [OK] `add_custom_field(self, parent_layout, field_type, value, checked)` - Add a custom field row with checkbox, entry, and delete button.
- [OK] `add_loved_one_widget(self, parent_layout, loved_one_data)` - Add a loved one widget to the layout.

Args:
    parent_layout: Parent layout to add the widget to
    loved_one_data: Optional existing loved one data
- [OK] `cancel(self)` - Cancel the personalization dialog.
- [OK] `center_dialog(self)` - Center the dialog on the parent window.
- [OK] `collect_custom_field_data(self, group_box)` - Collect data from custom field checkboxes and entries.

Args:
    group_box: Group box containing custom fields

Returns:
    list: List of selected values from checkboxes and custom entries
- [OK] `collect_loved_ones_data(self)` - Collect data from loved ones widgets.

Returns:
    list: List of loved ones data dictionaries
- [OK] `create_custom_field_list(self, parent_layout, predefined_values, existing_values, label_text)` - Creates a multi-column list with preset items (checkbox + label) and custom fields (checkbox + entry + delete).
- [OK] `create_goals_section(self)` - Create the goals section of the personalization dialog.

Returns:
    QGroupBox: Goals section group box
- [OK] `create_health_section(self)` - Create the health section of the personalization dialog.

Returns:
    QGroupBox: Health section group box
- [OK] `create_interests_section(self)` - Create the interests section of the personalization dialog.

Returns:
    QGroupBox: Interests section group box
- [OK] `create_loved_ones_section(self)` - Create the loved ones section of the personalization dialog.

Returns:
    QGroupBox: Loved ones section group box
- [OK] `create_notes_section(self)` - Create the notes section of the personalization dialog.

Returns:
    QGroupBox: Notes section group box
- [OK] `keyPressEvent(self, event)` - Handle key press events for the dialog.
- [OK] `open_personalization_dialog(parent, user_id, on_save, existing_data)` - Open the personalization dialog.

Args:
    parent: Parent widget
    user_id: User ID for the personalization data
    on_save: Optional callback function to call when saving
    existing_data: Optional existing personalization data

Returns:
    QDialog.DialogCode: Dialog result code
- [OK] `remove_custom_field(self, field_frame)` - Remove a custom field from the layout.
- [OK] `remove_loved_one_widget(self, frame)` - Remove a loved one widget from the layout.

Args:
    frame: Frame widget to remove
- [OK] `save_personalization(self)` - Save the personalization data.
- [OK] `setup_ui(self)` - Setup the user interface.
- [OK] `title_case(s)` - Convert snake_case or lowercase to Title Case.

Args:
    s: String to convert to title case

Returns:
    str: String converted to title case
**Classes:**
- [OK] `UserProfileDialog` - PySide6-based personalization dialog for user account creation and management.
  - [OK] `UserProfileDialog.__init__(self, parent, user_id, on_save, existing_data)` - Initialize the object.
  - [OK] `UserProfileDialog.add_custom_field(self, parent_layout, field_type, value, checked)` - Add a custom field row with checkbox, entry, and delete button.
  - [OK] `UserProfileDialog.add_loved_one_widget(self, parent_layout, loved_one_data)` - Add a loved one widget to the layout.

Args:
    parent_layout: Parent layout to add the widget to
    loved_one_data: Optional existing loved one data
  - [OK] `UserProfileDialog.cancel(self)` - Cancel the personalization dialog.
  - [OK] `UserProfileDialog.center_dialog(self)` - Center the dialog on the parent window.
  - [OK] `UserProfileDialog.collect_custom_field_data(self, group_box)` - Collect data from custom field checkboxes and entries.

Args:
    group_box: Group box containing custom fields

Returns:
    list: List of selected values from checkboxes and custom entries
  - [OK] `UserProfileDialog.collect_loved_ones_data(self)` - Collect data from loved ones widgets.

Returns:
    list: List of loved ones data dictionaries
  - [OK] `UserProfileDialog.create_custom_field_list(self, parent_layout, predefined_values, existing_values, label_text)` - Creates a multi-column list with preset items (checkbox + label) and custom fields (checkbox + entry + delete).
  - [OK] `UserProfileDialog.create_goals_section(self)` - Create the goals section of the personalization dialog.

Returns:
    QGroupBox: Goals section group box
  - [OK] `UserProfileDialog.create_health_section(self)` - Create the health section of the personalization dialog.

Returns:
    QGroupBox: Health section group box
  - [OK] `UserProfileDialog.create_interests_section(self)` - Create the interests section of the personalization dialog.

Returns:
    QGroupBox: Interests section group box
  - [OK] `UserProfileDialog.create_loved_ones_section(self)` - Create the loved ones section of the personalization dialog.

Returns:
    QGroupBox: Loved ones section group box
  - [OK] `UserProfileDialog.create_notes_section(self)` - Create the notes section of the personalization dialog.

Returns:
    QGroupBox: Notes section group box
  - [OK] `UserProfileDialog.keyPressEvent(self, event)` - Handle key press events for the dialog.
  - [OK] `UserProfileDialog.remove_custom_field(self, field_frame)` - Remove a custom field from the layout.
  - [OK] `UserProfileDialog.remove_loved_one_widget(self, frame)` - Remove a loved one widget from the layout.

Args:
    frame: Frame widget to remove
  - [OK] `UserProfileDialog.save_personalization(self)` - Save the personalization data.
  - [OK] `UserProfileDialog.setup_ui(self)` - Setup the user interface.

#### `ui/generate_ui_files.py`
**Functions:**
- [OK] `generate_all_ui_files()` - Generate all UI files in the project.
- [OK] `generate_ui_file(ui_file_path, output_path)` - Generate a UI Python file from a .ui file with proper headers.

Args:
    ui_file_path: Path to the .ui file
    output_path: Path for the generated Python file

Returns:
    bool: True if successful, False otherwise
- [OK] `main()` - Main function.

#### `ui/lazy_dependencies.py`
**Functions:**
- [OK] `Ui_ui_app_mainwindow()` - Lazy wrapper for the generated admin panel UI class.
- [OK] `UserContext()` - Lazy wrapper for user context construction.
- [OK] `get_all_user_ids()` - Lazy wrapper for user id listing.
- [OK] `get_component_logger()` - Lazy wrapper for component logger lookup.
- [OK] `get_flags_dir()` - Lazy wrapper for service flag directory lookup.
- [OK] `get_user_data()` - Lazy wrapper for user data reads.
- [OK] `load_attr(module_name, attr_name)` - Load a project attribute lazily for UI shell delegation.
- [OK] `now_datetime_full()` - Lazy wrapper for timezone-aware current datetime.
- [OK] `now_timestamp_full()` - Lazy wrapper for full timestamp generation.
- [OK] `parse_timestamp_full()` - Lazy wrapper for full timestamp parsing.
- [OK] `prepare_launch_environment()` - Lazy wrapper for launch environment preparation.
- [OK] `resolve_python_interpreter()` - Lazy wrapper for Python interpreter resolution.
- [OK] `save_user_data()` - Lazy wrapper for user data writes.
- [OK] `setup_logging()` - Lazy wrapper for logger setup.
- [OK] `shared_title_case()` - Lazy wrapper for title casing user-facing labels.
- [OK] `validate_all_configuration()` - Lazy wrapper for configuration validation.

#### `ui/period_row_management.py`
**Functions:**
- [OK] `add_period_row_to_layout(layout, period_widgets, period_name, period_data, parent_widget, delete_callback, after_add_callback)` - Create a period row widget, connect delete, add to layout and list.
- [OK] `add_period_widget_to_layout(layout, period_name, period_data, category, parent_widget, widget_list, delete_callback)` - Add a PeriodRowWidget to a layout with display-name normalization.
- [OK] `clear_period_widgets_from_layout(layout, widget_list)` - Clear all period widgets from a layout.
- [OK] `collect_period_data_from_widgets(widget_list, category)` - Collect period data from PeriodRowWidget-like objects.
- [OK] `load_period_widgets_for_category(layout, user_id, category, parent_widget, widget_list, delete_callback)` - Load and display period widgets for a specific category.
- [OK] `remove_period_row_from_layout(row_widget, layout, period_widgets, deleted_periods, guard_fn)` - Remove a period row from layout and list, storing data for undo.

#### `ui/pilot_scorecard.py`
**Functions:**
- [OK] `__init__(self)` - Special Python method
- [OK] `activity_report()` - Present installation-level observations without treating them as launch evidence.
- [OK] `recalculate(self, _value)` - Compare exact counts before rounding the displayed percentage.
- [OK] `sms_activity_view()` - Show daily local activity without collecting a second analytics dataset.
**Classes:**
- [OK] `PilotScorecard` - Compare one observation period with the proposed M3 targets.
  - [OK] `PilotScorecard.__init__(self)` - Special Python method
  - [OK] `PilotScorecard.recalculate(self, _value)` - Compare exact counts before rounding the displayed percentage.

#### `ui/request_actions.py`
**Functions:**
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `_poll_response_file(response_file)` - Wait briefly for a service response flag and return its decoded payload.
- [OK] `_schedule_stale_request_cleanup(request_file)` - Remove unprocessed test-message request files later in normal UI runs.
- [OK] `_test_message_poll_attempts(category)` - AI-generated categories need longer waits than library message picks.
- [OK] `_truncate_for_dialog(value, max_length)` - Truncate long service response text for message boxes.
- [MISSING] `cleanup_old_requests()` - No description
- [OK] `create_checkin_prompt_request(user_id)` - Create a check-in prompt request for the running service.
- [OK] `create_task_reminder_request(user_id)` - Create a task reminder request for the running service.
- [OK] `create_test_message_request(user_id, category)` - Create a test-message request for the running service.
- [OK] `get_selected_category(parent_window, category_combo_box)` - Return selected category data or warn when selection is invalid.
- [OK] `send_checkin_prompt_request(parent_window, user_id, service_manager)` - Validate UI state, create a check-in prompt request, and show the outcome.
- [OK] `send_task_reminder_request(parent_window, user_id, service_manager)` - Validate UI state, create a task reminder request, and show the outcome.
- [OK] `send_test_message_request(parent_window, user_id, service_manager, category_combo_box)` - Validate UI state, create a test-message request, and show the outcome.
- [OK] `show_request_action_outcome(parent_window, outcome)` - Display a UI-neutral request action outcome.
- [OK] `validate_selected_user(parent_window, user_id)` - Validate that a user is selected before a request-file action.
- [OK] `validate_service_running(parent_window, service_manager, action_label)` - Validate that the backend service is running for a request-file action.
**Classes:**
- [OK] `RequestActionOutcome` - UI-neutral result for a request action.

#### `ui/scheduler_actions.py`
**Functions:**
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `run_category_scheduler(user_id, category)` - Run the scheduler for one selected user/category pair.
- [OK] `run_full_scheduler(delivery_factory)` - Run the full scheduler with the UI communication delivery factory.
- [OK] `run_user_scheduler(user_id)` - Run the scheduler for one selected user.

#### `ui/service_manager.py`
**Functions:**
- [OK] `__init__(self)` - Initialize the object.
- [OK] `is_service_running(self)` - Check if the MHM service is running with validation.

Returns:
    tuple: (is_running, process_info)
- [OK] `restart_service(self)` - Restart the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `start_service(self)` - Start the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `stop_service(self)` - Stop the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
- [OK] `validate_configuration_before_start(self)` - Validate configuration before attempting to start the service.
**Classes:**
- [OK] `ServiceManager` - Manages the MHM backend service process.
  - [OK] `ServiceManager.__init__(self)` - Initialize the object.
  - [OK] `ServiceManager.is_service_running(self)` - Check if the MHM service is running with validation.

Returns:
    tuple: (is_running, process_info)
  - [OK] `ServiceManager.restart_service(self)` - Restart the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `ServiceManager.start_service(self)` - Start the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `ServiceManager.stop_service(self)` - Stop the MHM backend service with validation.

Returns:
    bool: True if successful, False if failed
  - [OK] `ServiceManager.validate_configuration_before_start(self)` - Validate configuration before attempting to start the service.

#### `ui/status_provider.py`
**Functions:**
- [OK] `__init__(self, service_manager)` - Special Python method
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `check_discord_status(self)` - Check if Discord channel is actually running and connected.
- [OK] `check_email_status(self)` - Check if Email channel is actually initialized and running.
- [OK] `check_ngrok_status(self)` - Check if ngrok tunnel is running and return PID.
- [OK] `check_service_status(self)` - Return the current backend service process status.
- [OK] `merge_rotated_channel_log_lines(primary, backup_dir)` - Merge recent lines from the primary channel log and TimedRotating backups.

Rotated files use ``{primary.name}.{date_suffix}`` under ``backup_dir``.
Order is oldest backup -> newest -> primary, so the combined sequence is
roughly chronological.
- [OK] `tail_file_lines(path, max_lines)` - Return up to the last max_lines lines from a text file.
**Classes:**
- [OK] `StatusProvider` - Collect service, channel, and tunnel status for the admin UI.
  - [OK] `StatusProvider.__init__(self, service_manager)` - Special Python method
  - [OK] `StatusProvider.check_discord_status(self)` - Check if Discord channel is actually running and connected.
  - [OK] `StatusProvider.check_email_status(self)` - Check if Email channel is actually initialized and running.
  - [OK] `StatusProvider.check_ngrok_status(self)` - Check if ngrok tunnel is running and return PID.
  - [OK] `StatusProvider.check_service_status(self)` - Return the current backend service process status.

#### `ui/status_view_updater.py`
**Functions:**
- [OK] `_set_status_label(label, text)` - Set text and visual state for a status label.
- [OK] `update_status_labels(ui, status_provider)` - Render service, channel, and tunnel status labels from a provider.

#### `ui/ui_app_qt.py`
**Functions:**
- [OK] `__getattr__(self, name)` - Resolve thin UI action delegates without defining each as a method.
- [OK] `__init__(self, action)` - Bind an action and its arguments for background execution.
- [OK] `__init__(self)` - Initialize the object.
- [OK] `_copy_user_selection_state(window)` - Copy controller selection state onto shell attributes.
- [OK] `_create_communication_manager()` - Create a communication manager without importing it at UI module load time.
- [OK] `_load_attr(module_name, attr_name)` - Load a project attribute through the UI lazy dependency boundary.
- [OK] `_on_checkin_prompt_request_finished(self, outcome)` - Show the check-in result and restore its button on the UI thread.
- [OK] `_on_test_message_request_finished(self, outcome)` - Show the result dialog and restore the send button on the UI thread.
- [OK] `closeEvent(self, event)` - Handle window close event
- [OK] `connect_signals(self)` - Connect UI signals to slots
- [OK] `create_new_user(self)` - Open dialog to create a new user.
- [OK] `disable_content_management(self)` - Disable content management buttons
- [OK] `enable_content_management(self)` - Enable content management buttons
- [OK] `initialize_ui(self)` - Initialize the UI state
- [OK] `load_theme(self)` - Load and apply the QSS theme from the styles directory
- [OK] `load_ui(self)` - Load the UI from the .ui file
- [OK] `load_user_categories(self, user_id)` - Load categories for the selected user.
- [OK] `main()` - Main entry point for the Qt-based UI application
- [OK] `on_category_selected(self, category)` - Handle category selection
- [OK] `on_user_selected(self, user_display)` - Handle user selection with validation.
- [OK] `refresh_user_list(self)` - Refresh the user list with validation.
- [OK] `restart_service(self)` - Restart the MHM service
- [OK] `run(self)` - Run the bound request action and emit its UI-neutral outcome.
- [OK] `run_category_scheduler(self)` - Run scheduler for the selected user and category
- [OK] `run_full_scheduler(self)` - Run the full scheduler for all users
- [OK] `run_user_scheduler(self)` - Run scheduler for the selected user
- [OK] `send_actual_test_message(self, category)` - Create a service-handled test-message request (background thread).
- [OK] `send_checkin_prompt(self)` - Create a service-handled check-in prompt request in the background.
- [OK] `send_task_reminder(self)` - Create a service-handled task reminder request.
- [OK] `send_test_message(self)` - Send a test message to the selected user
- [OK] `shutdown_ui_components(self)` - Shutdown UI components with validation.

Returns:
    None: Always returns None
- [OK] `start_service(self)` - Start the MHM service
- [OK] `stop_service(self)` - Stop the MHM service
- [OK] `update_service_status(self)` - Update the service status display
- [OK] `update_user_index_on_startup(self)` - Automatically update the user index when the admin panel starts
**Classes:**
- [OK] `MHMManagerUI` - Main MHM Management UI using PySide6
  - [OK] `MHMManagerUI.__getattr__(self, name)` - Resolve thin UI action delegates without defining each as a method.
  - [OK] `MHMManagerUI.__init__(self)` - Initialize the object.
  - [OK] `MHMManagerUI._on_checkin_prompt_request_finished(self, outcome)` - Show the check-in result and restore its button on the UI thread.
  - [OK] `MHMManagerUI._on_test_message_request_finished(self, outcome)` - Show the result dialog and restore the send button on the UI thread.
  - [OK] `MHMManagerUI.closeEvent(self, event)` - Handle window close event
  - [OK] `MHMManagerUI.connect_signals(self)` - Connect UI signals to slots
  - [OK] `MHMManagerUI.create_new_user(self)` - Open dialog to create a new user.
  - [OK] `MHMManagerUI.disable_content_management(self)` - Disable content management buttons
  - [OK] `MHMManagerUI.enable_content_management(self)` - Enable content management buttons
  - [OK] `MHMManagerUI.initialize_ui(self)` - Initialize the UI state
  - [OK] `MHMManagerUI.load_theme(self)` - Load and apply the QSS theme from the styles directory
  - [OK] `MHMManagerUI.load_ui(self)` - Load the UI from the .ui file
  - [OK] `MHMManagerUI.load_user_categories(self, user_id)` - Load categories for the selected user.
  - [OK] `MHMManagerUI.on_category_selected(self, category)` - Handle category selection
  - [OK] `MHMManagerUI.on_user_selected(self, user_display)` - Handle user selection with validation.
  - [OK] `MHMManagerUI.refresh_user_list(self)` - Refresh the user list with validation.
  - [OK] `MHMManagerUI.restart_service(self)` - Restart the MHM service
  - [OK] `MHMManagerUI.run_category_scheduler(self)` - Run scheduler for the selected user and category
  - [OK] `MHMManagerUI.run_full_scheduler(self)` - Run the full scheduler for all users
  - [OK] `MHMManagerUI.run_user_scheduler(self)` - Run scheduler for the selected user
  - [OK] `MHMManagerUI.send_actual_test_message(self, category)` - Create a service-handled test-message request (background thread).
  - [OK] `MHMManagerUI.send_checkin_prompt(self)` - Create a service-handled check-in prompt request in the background.
  - [OK] `MHMManagerUI.send_task_reminder(self)` - Create a service-handled task reminder request.
  - [OK] `MHMManagerUI.send_test_message(self)` - Send a test message to the selected user
  - [OK] `MHMManagerUI.shutdown_ui_components(self)` - Shutdown UI components with validation.

Returns:
    None: Always returns None
  - [OK] `MHMManagerUI.start_service(self)` - Start the MHM service
  - [OK] `MHMManagerUI.stop_service(self)` - Stop the MHM service
  - [OK] `MHMManagerUI.update_service_status(self)` - Update the service status display
  - [OK] `MHMManagerUI.update_user_index_on_startup(self)` - Automatically update the user index when the admin panel starts
- [OK] `_RequestActionWorker` - Run a request action off the UI thread so response polling stays responsive.
  - [OK] `_RequestActionWorker.__init__(self, action)` - Bind an action and its arguments for background execution.
  - [OK] `_RequestActionWorker.run(self)` - Run the bound request action and emit its UI-neutral outcome.

#### `ui/user_list_provider.py`
**Functions:**
- [OK] `build_enabled_features(self, user_account, user_preferences)` - Return enabled feature markers for a user.
- [OK] `build_user_combo_display_name(self, user_data)` - Create user dropdown display text including channel/features.
- [OK] `collect_active_users_for_combo(self)` - Load active users and normalized display metadata.
- [OK] `collect_fallback_display_names(self)` - Minimal account/context reads for combo labels when full refresh fails.
- [OK] `find_reselect_index(item_texts, user_id)` - Return combo index for a prior user id, if still listed.
- [OK] `format_category_display(category)` - Format stored category key for combo display.
- [OK] `load_category_names(self, user_id)` - Return category names for the selected user.
- [OK] `parse_user_id_from_display(user_display)` - Extract trailing user id from combo display text.
**Classes:**
- [OK] `UserListProvider` - Loads and formats user/category metadata for admin panel combo boxes.
  - [OK] `UserListProvider.build_enabled_features(self, user_account, user_preferences)` - Return enabled feature markers for a user.
  - [OK] `UserListProvider.build_user_combo_display_name(self, user_data)` - Create user dropdown display text including channel/features.
  - [OK] `UserListProvider.collect_active_users_for_combo(self)` - Load active users and normalized display metadata.
  - [OK] `UserListProvider.collect_fallback_display_names(self)` - Minimal account/context reads for combo labels when full refresh fails.
  - [OK] `UserListProvider.find_reselect_index(item_texts, user_id)` - Return combo index for a prior user id, if still listed.
  - [OK] `UserListProvider.format_category_display(category)` - Format stored category key for combo display.
  - [OK] `UserListProvider.load_category_names(self, user_id)` - Return category names for the selected user.
  - [OK] `UserListProvider.parse_user_id_from_display(user_display)` - Extract trailing user id from combo display text.

#### `ui/user_selection_controller.py`
**Functions:**
- [OK] `__init__(self, ui, provider, get_user_data_func)` - Special Python method
- [OK] `_set_content_controls_enabled(self, enabled)` - Set all user/content action controls to the same enabled state.
- [OK] `disable_content_management(self)` - Disable content management controls and reset the category combo.
- [OK] `enable_content_management(self)` - Enable content management controls.
- [OK] `load_user_categories(self, user_id)` - Load categories for the selected user into the category combo.
- [OK] `on_category_selected(self)` - Update category action enablement and return selected category data.
- [OK] `on_user_selected(self, user_display, parent_window)` - Handle user combo selection and return the selected user id.
- [OK] `populate_active_users(self)` - Populate user combo box from active user metadata.
- [OK] `refresh_user_list(self, parent_window)` - Refresh the user combo box while preserving selection when possible.
- [OK] `refresh_user_list_fallback(self, parent_window)` - Fallback user list refresh using minimal account/context reads.
- [OK] `reselect_user_if_present(self, current_user_id)` - Reselect prior active user if still present in combo list.
- [OK] `reset_user_combo_box(self)` - Clear user combo and add placeholder entry.
**Classes:**
- [OK] `UserSelectionController` - Own user/category combo state transitions for the admin UI shell.
  - [OK] `UserSelectionController.__init__(self, ui, provider, get_user_data_func)` - Special Python method
  - [OK] `UserSelectionController._set_content_controls_enabled(self, enabled)` - Set all user/content action controls to the same enabled state.
  - [OK] `UserSelectionController.disable_content_management(self)` - Disable content management controls and reset the category combo.
  - [OK] `UserSelectionController.enable_content_management(self)` - Enable content management controls.
  - [OK] `UserSelectionController.load_user_categories(self, user_id)` - Load categories for the selected user into the category combo.
  - [OK] `UserSelectionController.on_category_selected(self)` - Update category action enablement and return selected category data.
  - [OK] `UserSelectionController.on_user_selected(self, user_display, parent_window)` - Handle user combo selection and return the selected user id.
  - [OK] `UserSelectionController.populate_active_users(self)` - Populate user combo box from active user metadata.
  - [OK] `UserSelectionController.refresh_user_list(self, parent_window)` - Refresh the user combo box while preserving selection when possible.
  - [OK] `UserSelectionController.refresh_user_list_fallback(self, parent_window)` - Fallback user list refresh using minimal account/context reads.
  - [OK] `UserSelectionController.reselect_user_if_present(self, current_user_id)` - Reselect prior active user if still present in combo list.
  - [OK] `UserSelectionController.reset_user_combo_box(self)` - Clear user combo and add placeholder entry.

#### `ui/widgets/__init__.py`

#### `ui/widgets/category_selection_widget.py`
**Functions:**
- [OK] `__init__(self, parent)` - Initialize the object.
- [OK] `_build_category_checkboxes(self)` - Build checkboxes from CATEGORIES env (via get_message_categories).
- [MISSING] `_category_display_label(category_key)` - No description
- [MISSING] `get_selected_categories(self)` - No description
- [MISSING] `set_selected_categories(self, categories)` - No description
**Classes:**
- [MISSING] `CategorySelectionWidget` - No description
  - [OK] `CategorySelectionWidget.__init__(self, parent)` - Initialize the object.
  - [OK] `CategorySelectionWidget._build_category_checkboxes(self)` - Build checkboxes from CATEGORIES env (via get_message_categories).
  - [MISSING] `CategorySelectionWidget.get_selected_categories(self)` - No description
  - [MISSING] `CategorySelectionWidget.set_selected_categories(self, categories)` - No description

#### `ui/widgets/channel_selection_widget.py`
**Functions:**
- [OK] `__init__(self, parent)` - Initialize the ChannelSelectionWidget.

Sets up the UI for channel selection with Discord and Email options,
along with timezone selection. Populates timezone options and sets default
timezone to America/Regina.

Args:
    parent: Parent widget (optional)
- [OK] `_begin_sms(self)` - Show a phone ownership challenge without sending a paid text.
- [OK] `_begin_whatsapp(self)` - Show a phone ownership challenge without sending a paid text.
- [OK] `_disconnect_sms(self)` - Revoke SMS consent without deleting opt-out or delivery history.
- [OK] `_disconnect_whatsapp(self)` - Revoke WhatsApp consent and preserve other channel choices.
- [OK] `_verify_sms(self)` - Show whether the signed incoming text proved ownership.
- [OK] `_verify_whatsapp(self)` - Show whether the signed incoming text proved ownership.
- [OK] `get_all_contact_info(self)` - Get all contact info fields from the widget.
- [MISSING] `get_selected_channel(self)` - No description
- [OK] `get_timezone(self)` - Get the selected timezone.
- [OK] `populate_timezones(self)` - Populate the timezone combo box with options.
- [MISSING] `set_contact_info(self, email, discord_id, timezone, phone)` - No description
- [MISSING] `set_selected_channel(self, channel, value)` - No description
- [OK] `set_timezone(self, timezone)` - Set the timezone.
- [OK] `sms_selection_valid(self)` - Require an existing enrollment or a new phone-bound proof and explicit consent.
- [OK] `whatsapp_selection_valid(self)` - Require an existing enrollment or a new phone-bound proof and explicit consent.
**Classes:**
- [MISSING] `ChannelSelectionWidget` - No description
  - [OK] `ChannelSelectionWidget.__init__(self, parent)` - Initialize the ChannelSelectionWidget.

Sets up the UI for channel selection with Discord and Email options,
along with timezone selection. Populates timezone options and sets default
timezone to America/Regina.

Args:
    parent: Parent widget (optional)
  - [OK] `ChannelSelectionWidget._begin_sms(self)` - Show a phone ownership challenge without sending a paid text.
  - [OK] `ChannelSelectionWidget._begin_whatsapp(self)` - Show a phone ownership challenge without sending a paid text.
  - [OK] `ChannelSelectionWidget._disconnect_sms(self)` - Revoke SMS consent without deleting opt-out or delivery history.
  - [OK] `ChannelSelectionWidget._disconnect_whatsapp(self)` - Revoke WhatsApp consent and preserve other channel choices.
  - [OK] `ChannelSelectionWidget._verify_sms(self)` - Show whether the signed incoming text proved ownership.
  - [OK] `ChannelSelectionWidget._verify_whatsapp(self)` - Show whether the signed incoming text proved ownership.
  - [OK] `ChannelSelectionWidget.get_all_contact_info(self)` - Get all contact info fields from the widget.
  - [MISSING] `ChannelSelectionWidget.get_selected_channel(self)` - No description
  - [OK] `ChannelSelectionWidget.get_timezone(self)` - Get the selected timezone.
  - [OK] `ChannelSelectionWidget.populate_timezones(self)` - Populate the timezone combo box with options.
  - [MISSING] `ChannelSelectionWidget.set_contact_info(self, email, discord_id, timezone, phone)` - No description
  - [MISSING] `ChannelSelectionWidget.set_selected_channel(self, channel, value)` - No description
  - [OK] `ChannelSelectionWidget.set_timezone(self, timezone)` - Set the timezone.
  - [OK] `ChannelSelectionWidget.sms_selection_valid(self)` - Require an existing enrollment or a new phone-bound proof and explicit consent.
  - [OK] `ChannelSelectionWidget.whatsapp_selection_valid(self)` - Require an existing enrollment or a new phone-bound proof and explicit consent.

#### `ui/widgets/checkin_settings_widget.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [OK] `_add_question_template_picker(self, main_layout, dialog, fields, templates)` - Add the optional start-from-template combo used only when creating.
- [OK] `_apply_question_template_to_form(self, template, question_text_edit, display_name_edit, type_combo, category_combo)` - Copy template fields onto the add/edit custom-question form.
- [OK] `_build_custom_question_key(self, question_key, question_text, dynamic_checkin_manager)` - Build a stable custom question key for create/edit flows.
- [OK] `_build_custom_question_validation(self, question_type, display_name)` - Build validation structure for a custom question type.
- [OK] `_build_display_name_with_type_hint(self, display_name, question_type)` - Add a type hint suffix to display names when missing.
- [OK] `_build_question_details_form(self, form_layout, question_def, categories)` - Create question text, type, category, and display-name fields.
- [OK] `_clear_category_groups(self)` - Remove all category group boxes from the existing layout.
- [OK] `_clear_dynamic_question_checkboxes(self)` - Remove all dynamically created question checkboxes.
- [OK] `_collect_current_question_states(self)` - Collect include/enable state from current checkbox widgets.
- [OK] `_delete_custom_question(self, question_key)` - Delete a custom question.
- [OK] `_edit_custom_question(self, question_key)` - Edit an existing custom question.
- [OK] `_handle_custom_question_save_success(self, question_key, display_name, final_key, new_question_def)` - Apply UI updates and feedback after successfully saving a custom question.
- [OK] `_handle_question_template_selected(self, index, template_combo, templates, dialog, question_text_edit, display_name_edit, type_combo, category_combo)` - Apply a selected template, or warn if loading it fails.
- [OK] `_on_always_toggled(self, question_key, checked)` - Handle always checkbox toggle - ensure sometimes is unchecked if always is checked.
- [OK] `_on_max_changed(self, value)` - Handle maximum questions value change - lower min if needed.
- [OK] `_on_min_changed(self, value)` - Handle minimum questions value change - raise max if needed.
- [OK] `_on_sometimes_toggled(self, question_key, checked)` - Handle sometimes checkbox toggle - ensure always is unchecked if sometimes is checked.
- [OK] `_populate_category_combo(combo, categories, selected_category)` - Fill the category combo from manager data, with fallback keys.
- [OK] `_populate_question_type_combo(combo, selected_type)` - Fill the question-type combo and optionally select a type key.
- [OK] `_refresh_question_display(self)` - Refresh the question display from current in-memory state.

Similar to tag_widget.refresh_tag_list() - updates display without reloading from preferences.
- [OK] `_set_combo_current_by_data(combo, data)` - Select the combo item whose user data matches `data`.
- [OK] `_setup_question_count_controls(self)` - Add min/max question count controls below the questions list.
- [OK] `_show_question_dialog(self, question_key, question_def)` - Show dialog for adding or editing a custom question.

Args:
    question_key: If provided, edit existing question; otherwise create new
    question_def: Existing question definition (for editing)
- [OK] `_strip_type_hint_from_display_name(display_name)` - Remove a trailing ` (type hint)` suffix from UI display names.
- [OK] `_submit_custom_question(self, fields, question_key, question_def, dynamic_checkin_manager)` - Validate form values and save a new or edited custom question.
- [OK] `_validate_question_counts(self)` - Validate min/max question counts based on enabled questions.
- [OK] `add_new_period(self, checked, period_name, period_data)` - Add a new time period using the PeriodRowWidget.
- [OK] `add_new_question(self)` - Add a new check-in question.
- [OK] `build_custom_question_payload(question_type, question_text, display_name_with_hint, category, validation)` - Build the saved custom-question definition for create or edit.
- [OK] `category_combo_label(cat_key, cat_info)` - Return the category name shown in the custom-question combo.
- [OK] `clear_layout_widgets(layout)` - Remove and schedule deletion of all widgets in a layout.
- [OK] `compute_question_count_bounds(always_count, sometimes_count, total_enabled)` - Return the valid minimum and maximum ranges for question counts.

When Sometimes questions exist, Minimum must be below the total enabled
count so at least one question can be omitted. Maximum may include every
enabled question.
- [OK] `connect_question_checkboxes(self)` - Connect all question checkboxes to track changes.
- [OK] `ensure_vbox_layout(widget, spacing, margins)` - Return widget's QVBoxLayout, creating it only when the widget has none.

Qt will not replace an existing layout. Creating a second QVBoxLayout leaves
new children on an orphaned layout and the visible widget blank.
- [OK] `find_lowest_available_period_number(self)` - Find the lowest available integer (2+) that's not currently used in period names.
- [OK] `get_checkin_settings(self)` - Get the current check-in settings.
- [OK] `get_default_question_state(self, question_key)` - Get default enabled state for a question.
- [OK] `guard(_row_widget)` - Return True to abort removal (e.g. when only one period remains).
- [OK] `load_existing_data(self)` - Load existing check-in data.
- [OK] `number_from_widget(w)` - Return the check-in reminder number encoded in this widget's period name.
- [OK] `on_question_toggled(self, checked)` - Handle question checkbox toggle.
- [OK] `remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
- [OK] `set_checkin_settings(self, settings)` - Set the check-in settings.
- [OK] `set_question_checkboxes(self, questions)` - Set question checkboxes based on saved preferences.

Groups questions by category and creates Always/Sometimes checkboxes for each.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `showEvent(self, event)` - Handle widget show event.

Called when the widget becomes visible. Re-validate question counts to ensure
spinboxes have correct ranges when the dialog is shown.

Args:
    event: The show event object
- [OK] `undo_last_question_delete(self)` - Undo the last question deletion.
- [OK] `undo_last_time_period_delete(self)` - Undo the last time period deletion.
**Classes:**
- [OK] `CheckinSettingsWidget` - Widget for check-in settings configuration.
  - [OK] `CheckinSettingsWidget.__init__(self, parent, user_id)` - Initialize the object.
  - [OK] `CheckinSettingsWidget._add_question_template_picker(self, main_layout, dialog, fields, templates)` - Add the optional start-from-template combo used only when creating.
  - [OK] `CheckinSettingsWidget._apply_question_template_to_form(self, template, question_text_edit, display_name_edit, type_combo, category_combo)` - Copy template fields onto the add/edit custom-question form.
  - [OK] `CheckinSettingsWidget._build_custom_question_key(self, question_key, question_text, dynamic_checkin_manager)` - Build a stable custom question key for create/edit flows.
  - [OK] `CheckinSettingsWidget._build_custom_question_validation(self, question_type, display_name)` - Build validation structure for a custom question type.
  - [OK] `CheckinSettingsWidget._build_display_name_with_type_hint(self, display_name, question_type)` - Add a type hint suffix to display names when missing.
  - [OK] `CheckinSettingsWidget._build_question_details_form(self, form_layout, question_def, categories)` - Create question text, type, category, and display-name fields.
  - [OK] `CheckinSettingsWidget._clear_category_groups(self)` - Remove all category group boxes from the existing layout.
  - [OK] `CheckinSettingsWidget._clear_dynamic_question_checkboxes(self)` - Remove all dynamically created question checkboxes.
  - [OK] `CheckinSettingsWidget._collect_current_question_states(self)` - Collect include/enable state from current checkbox widgets.
  - [OK] `CheckinSettingsWidget._delete_custom_question(self, question_key)` - Delete a custom question.
  - [OK] `CheckinSettingsWidget._edit_custom_question(self, question_key)` - Edit an existing custom question.
  - [OK] `CheckinSettingsWidget._handle_custom_question_save_success(self, question_key, display_name, final_key, new_question_def)` - Apply UI updates and feedback after successfully saving a custom question.
  - [OK] `CheckinSettingsWidget._handle_question_template_selected(self, index, template_combo, templates, dialog, question_text_edit, display_name_edit, type_combo, category_combo)` - Apply a selected template, or warn if loading it fails.
  - [OK] `CheckinSettingsWidget._on_always_toggled(self, question_key, checked)` - Handle always checkbox toggle - ensure sometimes is unchecked if always is checked.
  - [OK] `CheckinSettingsWidget._on_max_changed(self, value)` - Handle maximum questions value change - lower min if needed.
  - [OK] `CheckinSettingsWidget._on_min_changed(self, value)` - Handle minimum questions value change - raise max if needed.
  - [OK] `CheckinSettingsWidget._on_sometimes_toggled(self, question_key, checked)` - Handle sometimes checkbox toggle - ensure always is unchecked if sometimes is checked.
  - [OK] `CheckinSettingsWidget._populate_category_combo(combo, categories, selected_category)` - Fill the category combo from manager data, with fallback keys.
  - [OK] `CheckinSettingsWidget._populate_question_type_combo(combo, selected_type)` - Fill the question-type combo and optionally select a type key.
  - [OK] `CheckinSettingsWidget._refresh_question_display(self)` - Refresh the question display from current in-memory state.

Similar to tag_widget.refresh_tag_list() - updates display without reloading from preferences.
  - [OK] `CheckinSettingsWidget._set_combo_current_by_data(combo, data)` - Select the combo item whose user data matches `data`.
  - [OK] `CheckinSettingsWidget._setup_question_count_controls(self)` - Add min/max question count controls below the questions list.
  - [OK] `CheckinSettingsWidget._show_question_dialog(self, question_key, question_def)` - Show dialog for adding or editing a custom question.

Args:
    question_key: If provided, edit existing question; otherwise create new
    question_def: Existing question definition (for editing)
  - [OK] `CheckinSettingsWidget._strip_type_hint_from_display_name(display_name)` - Remove a trailing ` (type hint)` suffix from UI display names.
  - [OK] `CheckinSettingsWidget._submit_custom_question(self, fields, question_key, question_def, dynamic_checkin_manager)` - Validate form values and save a new or edited custom question.
  - [OK] `CheckinSettingsWidget._validate_question_counts(self)` - Validate min/max question counts based on enabled questions.
  - [OK] `CheckinSettingsWidget.add_new_period(self, checked, period_name, period_data)` - Add a new time period using the PeriodRowWidget.
  - [OK] `CheckinSettingsWidget.add_new_question(self)` - Add a new check-in question.
  - [OK] `CheckinSettingsWidget.connect_question_checkboxes(self)` - Connect all question checkboxes to track changes.
  - [OK] `CheckinSettingsWidget.find_lowest_available_period_number(self)` - Find the lowest available integer (2+) that's not currently used in period names.
  - [OK] `CheckinSettingsWidget.get_checkin_settings(self)` - Get the current check-in settings.
  - [OK] `CheckinSettingsWidget.get_default_question_state(self, question_key)` - Get default enabled state for a question.
  - [OK] `CheckinSettingsWidget.load_existing_data(self)` - Load existing check-in data.
  - [OK] `CheckinSettingsWidget.on_question_toggled(self, checked)` - Handle question checkbox toggle.
  - [OK] `CheckinSettingsWidget.remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
  - [OK] `CheckinSettingsWidget.set_checkin_settings(self, settings)` - Set the check-in settings.
  - [OK] `CheckinSettingsWidget.set_question_checkboxes(self, questions)` - Set question checkboxes based on saved preferences.

Groups questions by category and creates Always/Sometimes checkboxes for each.
  - [OK] `CheckinSettingsWidget.setup_connections(self)` - Setup signal connections.
  - [OK] `CheckinSettingsWidget.showEvent(self, event)` - Handle widget show event.

Called when the widget becomes visible. Re-validate question counts to ensure
spinboxes have correct ranges when the dialog is shown.

Args:
    event: The show event object
  - [OK] `CheckinSettingsWidget.undo_last_question_delete(self)` - Undo the last question deletion.
  - [OK] `CheckinSettingsWidget.undo_last_time_period_delete(self)` - Undo the last time period deletion.
- [OK] `QuestionDialogFields` - Widgets collected from the add/edit custom-question form.

#### `ui/widgets/dynamic_list_container.py`
**Functions:**
- [OK] `__init__(self, parent, field_key)` - Initialize the object.
- [OK] `__post_init__(self)` - Post-initialization setup.
- [MISSING] `_add_blank_row(self)` - No description
- [MISSING] `_deduplicate_values(self, trigger_row, skip_warning)` - No description
- [MISSING] `_ensure_single_blank_row(self, current_blank)` - No description
- [MISSING] `_first_blank_index(self)` - No description
- [MISSING] `_on_preset_toggled(self, row)` - No description
- [MISSING] `_on_row_deleted(self, row)` - No description
- [MISSING] `_on_row_edited(self, row)` - No description
- [MISSING] `get_values(self)` - No description
- [MISSING] `set_values(self, selected)` - No description
**Classes:**
- [OK] `DynamicListContainer` - Manages a vertical list of DynamicListField rows.
  - [OK] `DynamicListContainer.__init__(self, parent, field_key)` - Initialize the object.
  - [OK] `DynamicListContainer.__post_init__(self)` - Post-initialization setup.
  - [MISSING] `DynamicListContainer._add_blank_row(self)` - No description
  - [MISSING] `DynamicListContainer._deduplicate_values(self, trigger_row, skip_warning)` - No description
  - [MISSING] `DynamicListContainer._ensure_single_blank_row(self, current_blank)` - No description
  - [MISSING] `DynamicListContainer._first_blank_index(self)` - No description
  - [MISSING] `DynamicListContainer._on_preset_toggled(self, row)` - No description
  - [MISSING] `DynamicListContainer._on_row_deleted(self, row)` - No description
  - [MISSING] `DynamicListContainer._on_row_edited(self, row)` - No description
  - [MISSING] `DynamicListContainer.get_values(self)` - No description
  - [MISSING] `DynamicListContainer.set_values(self, selected)` - No description

#### `ui/widgets/dynamic_list_field.py`
**Functions:**
- [OK] `__init__(self, parent, preset_label, editable, checked)` - Initialize the object.
- [MISSING] `_on_delete(self)` - No description
- [MISSING] `get_text(self)` - No description
- [MISSING] `is_blank(self)` - No description
- [MISSING] `is_checked(self)` - No description
- [OK] `on_checkbox_toggled(self, checked)` - Called when user clicks the checkbox.

Args:
    checked: The new checked state from the toggled signal (ignored, we read from widget)
- [OK] `on_editing_finished(self)` - Notify parent container that text editing has finished (for duplicate validation).
- [OK] `on_text_changed(self, text)` - Called when user types in the text field.

Args:
    text: The new text from the textEdited signal (ignored, we read from widget)
- [MISSING] `set_checked(self, state)` - No description
- [MISSING] `set_text(self, text)` - No description
**Classes:**
- [OK] `DynamicListField` - Single row consisting of checkbox + editable text + delete button.
  - [OK] `DynamicListField.__init__(self, parent, preset_label, editable, checked)` - Initialize the object.
  - [MISSING] `DynamicListField._on_delete(self)` - No description
  - [MISSING] `DynamicListField.get_text(self)` - No description
  - [MISSING] `DynamicListField.is_blank(self)` - No description
  - [MISSING] `DynamicListField.is_checked(self)` - No description
  - [OK] `DynamicListField.on_checkbox_toggled(self, checked)` - Called when user clicks the checkbox.

Args:
    checked: The new checked state from the toggled signal (ignored, we read from widget)
  - [OK] `DynamicListField.on_editing_finished(self)` - Notify parent container that text editing has finished (for duplicate validation).
  - [OK] `DynamicListField.on_text_changed(self, text)` - Called when user types in the text field.

Args:
    text: The new text from the textEdited signal (ignored, we read from widget)
  - [MISSING] `DynamicListField.set_checked(self, state)` - No description
  - [MISSING] `DynamicListField.set_text(self, text)` - No description

#### `ui/widgets/natural_language_settings_widget.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Special Python method
- [MISSING] `_build_ui(self)` - No description
- [OK] `get_preferences_dict(self)` - Return preferences.natural_language_defaults payload from form fields.
- [OK] `set_defaults(self, defaults)` - Populate fields from resolved defaults.
- [OK] `validate_fields(self)` - Return an error message when any time field is invalid, else empty string.
**Classes:**
- [OK] `NaturalLanguageSettingsWidget` - Edit phrase-to-time mappings stored under preferences.natural_language_defaults.
  - [OK] `NaturalLanguageSettingsWidget.__init__(self, parent, user_id)` - Special Python method
  - [MISSING] `NaturalLanguageSettingsWidget._build_ui(self)` - No description
  - [OK] `NaturalLanguageSettingsWidget.get_preferences_dict(self)` - Return preferences.natural_language_defaults payload from form fields.
  - [OK] `NaturalLanguageSettingsWidget.set_defaults(self, defaults)` - Populate fields from resolved defaults.
  - [OK] `NaturalLanguageSettingsWidget.validate_fields(self)` - Return an error message when any time field is invalid, else empty string.

#### `ui/widgets/period_row_widget.py`
**Functions:**
- [OK] `__init__(self, parent, period_name, period_data)` - Initialize the object.
- [OK] `_get_day_checkboxes(self)` - Get list of day checkboxes.
- [OK] `_set_read_only__all_period_read_only(self)` - Set ALL period to read-only with all days selected.
- [OK] `_set_read_only__apply_read_only_styling(self)` - Apply read-only visual styling.
- [OK] `_set_read_only__checkbox_states(self, read_only)` - Set checkbox states based on read-only mode and period type.
- [OK] `_set_read_only__clear_read_only_styling(self)` - Clear read-only visual styling.
- [OK] `_set_read_only__delete_button_visibility(self, read_only)` - Set delete button visibility based on read-only state.
- [OK] `_set_read_only__force_style_updates(self)` - Force style updates for all checkboxes.
- [OK] `_set_read_only__normal_checkbox_states(self, read_only)` - Set normal checkbox states for non-ALL periods.
- [OK] `_set_read_only__time_inputs(self, read_only)` - Set time input widgets to read-only mode.
- [OK] `_set_read_only__visual_styling(self, read_only)` - Apply visual styling for read-only state.
- [OK] `get_period_data(self)` - Get the current period data from the widget.
- [OK] `get_period_name(self)` - Get the current period name.
- [OK] `get_selected_days(self)` - Get the currently selected days.
- [OK] `is_valid(self)` - Check if the period data is valid.
- [OK] `load_days(self, days)` - Load day selections.
- [OK] `load_period_data(self)` - Load period data into the widget.
- [OK] `on_individual_day_toggled(self, checked)` - Handle individual day checkbox toggle.
- [OK] `on_select_all_days_toggled(self, checked)` - Handle 'Select All Days' checkbox toggle.
- [OK] `request_delete(self)` - Request deletion of this period row.
- [OK] `set_period_name(self, name)` - Set the period name.
- [OK] `set_read_only(self, read_only)` - Set the widget to read-only mode.
- [OK] `setup_functionality(self)` - Setup the widget functionality and connect signals.
**Classes:**
- [OK] `PeriodRowWidget` - Reusable widget for editing time periods with days selection.
  - [OK] `PeriodRowWidget.__init__(self, parent, period_name, period_data)` - Initialize the object.
  - [OK] `PeriodRowWidget._get_day_checkboxes(self)` - Get list of day checkboxes.
  - [OK] `PeriodRowWidget._set_read_only__all_period_read_only(self)` - Set ALL period to read-only with all days selected.
  - [OK] `PeriodRowWidget._set_read_only__apply_read_only_styling(self)` - Apply read-only visual styling.
  - [OK] `PeriodRowWidget._set_read_only__checkbox_states(self, read_only)` - Set checkbox states based on read-only mode and period type.
  - [OK] `PeriodRowWidget._set_read_only__clear_read_only_styling(self)` - Clear read-only visual styling.
  - [OK] `PeriodRowWidget._set_read_only__delete_button_visibility(self, read_only)` - Set delete button visibility based on read-only state.
  - [OK] `PeriodRowWidget._set_read_only__force_style_updates(self)` - Force style updates for all checkboxes.
  - [OK] `PeriodRowWidget._set_read_only__normal_checkbox_states(self, read_only)` - Set normal checkbox states for non-ALL periods.
  - [OK] `PeriodRowWidget._set_read_only__time_inputs(self, read_only)` - Set time input widgets to read-only mode.
  - [OK] `PeriodRowWidget._set_read_only__visual_styling(self, read_only)` - Apply visual styling for read-only state.
  - [OK] `PeriodRowWidget.get_period_data(self)` - Get the current period data from the widget.
  - [OK] `PeriodRowWidget.get_period_name(self)` - Get the current period name.
  - [OK] `PeriodRowWidget.get_selected_days(self)` - Get the currently selected days.
  - [OK] `PeriodRowWidget.is_valid(self)` - Check if the period data is valid.
  - [OK] `PeriodRowWidget.load_days(self, days)` - Load day selections.
  - [OK] `PeriodRowWidget.load_period_data(self)` - Load period data into the widget.
  - [OK] `PeriodRowWidget.on_individual_day_toggled(self, checked)` - Handle individual day checkbox toggle.
  - [OK] `PeriodRowWidget.on_select_all_days_toggled(self, checked)` - Handle 'Select All Days' checkbox toggle.
  - [OK] `PeriodRowWidget.request_delete(self)` - Request deletion of this period row.
  - [OK] `PeriodRowWidget.set_period_name(self, name)` - Set the period name.
  - [OK] `PeriodRowWidget.set_read_only(self, read_only)` - Set the widget to read-only mode.
  - [OK] `PeriodRowWidget.setup_functionality(self)` - Setup the widget functionality and connect signals.

#### `ui/widgets/tag_widget.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, mode, selected_tags, title)` - Initialize the tag widget.

Args:
    parent: Parent widget
    user_id: User ID for loading/saving tags
    mode: "management" for full CRUD operations, "selection" for checkbox selection
    selected_tags: List of currently selected tags (for selection mode)
    title: Title for the group box
- [OK] `add_tag(self)` - Add a new tag.
- [OK] `delete_tag(self)` - Delete the selected tag (management mode only).
- [OK] `edit_tag(self)` - Edit the selected tag (management mode only).
- [OK] `get_available_tags(self)` - Get the current list of available tags.
- [OK] `get_selected_tags(self)` - Get the currently selected tags (selection mode only).
- [OK] `load_tags(self)` - Load the user's tags.
- [OK] `on_tag_selection_changed(self, item)` - Handle when a tag checkbox is changed (selection mode only).
- [OK] `refresh_tag_list(self)` - Refresh the tag list display.
- [OK] `refresh_tags(self)` - Refresh the tags in the tag widget.
- [OK] `set_selected_tags(self, tags)` - Set the selected tags (selection mode only).
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `setup_ui(self)` - Setup the UI components based on mode.
- [OK] `undo_last_tag_delete(self)` - Undo the last tag deletion (account creation mode only).
- [OK] `update_button_states(self)` - Update button enabled states based on selection (management mode only).
**Classes:**
- [OK] `TagWidget` - Flexible tag widget that can work in management or selection mode.
  - [OK] `TagWidget.__init__(self, parent, user_id, mode, selected_tags, title)` - Initialize the tag widget.

Args:
    parent: Parent widget
    user_id: User ID for loading/saving tags
    mode: "management" for full CRUD operations, "selection" for checkbox selection
    selected_tags: List of currently selected tags (for selection mode)
    title: Title for the group box
  - [OK] `TagWidget.add_tag(self)` - Add a new tag.
  - [OK] `TagWidget.delete_tag(self)` - Delete the selected tag (management mode only).
  - [OK] `TagWidget.edit_tag(self)` - Edit the selected tag (management mode only).
  - [OK] `TagWidget.get_available_tags(self)` - Get the current list of available tags.
  - [OK] `TagWidget.get_selected_tags(self)` - Get the currently selected tags (selection mode only).
  - [OK] `TagWidget.load_tags(self)` - Load the user's tags.
  - [OK] `TagWidget.on_tag_selection_changed(self, item)` - Handle when a tag checkbox is changed (selection mode only).
  - [OK] `TagWidget.refresh_tag_list(self)` - Refresh the tag list display.
  - [OK] `TagWidget.refresh_tags(self)` - Refresh the tags in the tag widget.
  - [OK] `TagWidget.set_selected_tags(self, tags)` - Set the selected tags (selection mode only).
  - [OK] `TagWidget.setup_connections(self)` - Setup signal connections.
  - [OK] `TagWidget.setup_ui(self)` - Setup the UI components based on mode.
  - [OK] `TagWidget.undo_last_tag_delete(self)` - Undo the last tag deletion (account creation mode only).
  - [OK] `TagWidget.update_button_states(self)` - Update button enabled states based on selection (management mode only).

#### `ui/widgets/task_settings_widget.py`
**Functions:**
- [OK] `__init__(self, parent, user_id)` - Initialize the object.
- [OK] `add_new_period(self, checked, period_name, period_data)` - Add a new time period using the PeriodRowWidget.
- [OK] `find_lowest_available_period_number(self)` - Find the lowest available integer (2+) that's not currently used in period names.
- [OK] `get_recurring_task_settings(self)` - Get the current recurring task settings.
- [OK] `get_statistics(self)` - Get real task statistics for the user.
- [OK] `get_task_settings(self)` - Get the current task settings.
- [MISSING] `load_existing_data(self)` - No description
- [OK] `load_recurring_task_settings(self)` - Load recurring task settings from user preferences.
- [OK] `number_from_widget(w)` - Return the task reminder number encoded in this widget's period name.
- [OK] `refresh_tags(self)` - Refresh the tags in the tag widget.
- [OK] `remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
- [OK] `save_recurring_task_settings(self)` - Save recurring defaults and custom templates to task preferences.
- [OK] `set_recurring_task_settings(self, settings)` - Set the recurring task settings.
- [OK] `set_task_settings(self, settings)` - Set the task settings.
- [OK] `setup_connections(self)` - Setup signal connections.
- [OK] `showEvent(self, event)` - Handle widget show event.

Called when the widget becomes visible. Currently just calls the parent
implementation but can be extended for initialization that needs to happen
when the widget is shown.

Args:
    event: The show event object
- [OK] `undo_last_period_delete(self)` - Undo the last time period deletion.
- [OK] `undo_last_tag_delete(self)` - Undo the last tag deletion (account creation mode only).
**Classes:**
- [MISSING] `TaskSettingsWidget` - No description
  - [OK] `TaskSettingsWidget.__init__(self, parent, user_id)` - Initialize the object.
  - [OK] `TaskSettingsWidget.add_new_period(self, checked, period_name, period_data)` - Add a new time period using the PeriodRowWidget.
  - [OK] `TaskSettingsWidget.find_lowest_available_period_number(self)` - Find the lowest available integer (2+) that's not currently used in period names.
  - [OK] `TaskSettingsWidget.get_recurring_task_settings(self)` - Get the current recurring task settings.
  - [OK] `TaskSettingsWidget.get_statistics(self)` - Get real task statistics for the user.
  - [OK] `TaskSettingsWidget.get_task_settings(self)` - Get the current task settings.
  - [MISSING] `TaskSettingsWidget.load_existing_data(self)` - No description
  - [OK] `TaskSettingsWidget.load_recurring_task_settings(self)` - Load recurring task settings from user preferences.
  - [OK] `TaskSettingsWidget.refresh_tags(self)` - Refresh the tags in the tag widget.
  - [OK] `TaskSettingsWidget.remove_period_row(self, row_widget)` - Remove a period row and store it for undo.
  - [OK] `TaskSettingsWidget.save_recurring_task_settings(self)` - Save recurring defaults and custom templates to task preferences.
  - [OK] `TaskSettingsWidget.set_recurring_task_settings(self, settings)` - Set the recurring task settings.
  - [OK] `TaskSettingsWidget.set_task_settings(self, settings)` - Set the task settings.
  - [OK] `TaskSettingsWidget.setup_connections(self)` - Setup signal connections.
  - [OK] `TaskSettingsWidget.showEvent(self, event)` - Handle widget show event.

Called when the widget becomes visible. Currently just calls the parent
implementation but can be extended for initialization that needs to happen
when the widget is shown.

Args:
    event: The show event object
  - [OK] `TaskSettingsWidget.undo_last_period_delete(self)` - Undo the last time period deletion.
  - [OK] `TaskSettingsWidget.undo_last_tag_delete(self)` - Undo the last tag deletion (account creation mode only).

#### `ui/widgets/task_template_editor.py`
**Functions:**
- [OK] `__init__(self, parent, template_id, record)` - Build the template editor for a new or existing record.
- [OK] `__init__(self, parent)` - Build the compact task-template manager.
- [OK] `_refresh_table(self)` - Render the current template definitions in the summary table.
- [OK] `_selected_template_id(self)` - Return the selected custom template ID, if any.
- [OK] `_validate_and_accept(self)` - Accept the dialog only when its template definition is valid.
- [OK] `add_template(self)` - Open the editor and append one valid custom template.
- [OK] `delete_selected_template(self)` - Remove the selected custom template after confirmation.
- [OK] `edit_selected_template(self)` - Edit the selected custom template without changing its ID.
- [OK] `set_templates(self, value)` - Replace the editor contents with normalized saved templates.
- [OK] `template_record(self)` - Return the normalized template record represented by the form.
- [OK] `templates(self)` - Return a validated copy of the templates currently in the editor.
**Classes:**
- [OK] `TaskTemplateEditDialog` - Collect and validate one custom task-template definition.
  - [OK] `TaskTemplateEditDialog.__init__(self, parent, template_id, record)` - Build the template editor for a new or existing record.
  - [OK] `TaskTemplateEditDialog._validate_and_accept(self)` - Accept the dialog only when its template definition is valid.
  - [OK] `TaskTemplateEditDialog.template_record(self)` - Return the normalized template record represented by the form.
- [OK] `TaskTemplateManagerWidget` - Manage the account-owned task templates stored in task settings.
  - [OK] `TaskTemplateManagerWidget.__init__(self, parent)` - Build the compact task-template manager.
  - [OK] `TaskTemplateManagerWidget._refresh_table(self)` - Render the current template definitions in the summary table.
  - [OK] `TaskTemplateManagerWidget._selected_template_id(self)` - Return the selected custom template ID, if any.
  - [OK] `TaskTemplateManagerWidget.add_template(self)` - Open the editor and append one valid custom template.
  - [OK] `TaskTemplateManagerWidget.delete_selected_template(self)` - Remove the selected custom template after confirmation.
  - [OK] `TaskTemplateManagerWidget.edit_selected_template(self)` - Edit the selected custom template without changing its ID.
  - [OK] `TaskTemplateManagerWidget.set_templates(self, value)` - Replace the editor contents with normalized saved templates.
  - [OK] `TaskTemplateManagerWidget.templates(self)` - Return a validated copy of the templates currently in the editor.

#### `ui/widgets/user_profile_settings_widget.py`
**Functions:**
- [OK] `__init__(self, parent, user_id, existing_data)` - Initialize the object.
- [OK] `_get_personalization_data__ensure_required_fields(self, data)` - Ensure all required fields exist in the data structure.
- [OK] `_get_personalization_data__extract_basic_fields(self, data)` - Extract basic text fields from the UI.
- [OK] `_get_personalization_data__extract_date_of_birth(self, data)` - Extract date of birth from calendar widget with proper validation.
- [OK] `_get_personalization_data__extract_dynamic_containers(self, data)` - Extract data from all dynamic list containers.
- [OK] `_get_personalization_data__extract_gender_identity(self, data)` - Extract gender identity from checkboxes and custom input.
- [OK] `_get_personalization_data__extract_loved_ones(self, data)` - Extract loved ones data from text field with structured parsing.
- [OK] `_get_personalization_data__extract_notes(self, data)` - Extract notes for AI from text field.
- [OK] `get_personalization_data(self)` - Get all personalization data from the form, preserving existing data structure.
- [OK] `load_existing_data(self)` - Load existing personalization data into the form.
- [OK] `populate_timezones(self)` - Populate the timezone combo box with options and enable selection.
- [OK] `set_checkbox_group(self, group_name, values)` - Set checkboxes for a specific group based on values.
- [OK] `set_settings(self, settings)` - Set the user profile settings.
**Classes:**
- [OK] `UserProfileSettingsWidget` - Widget for user profile settings configuration.
  - [OK] `UserProfileSettingsWidget.__init__(self, parent, user_id, existing_data)` - Initialize the object.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__ensure_required_fields(self, data)` - Ensure all required fields exist in the data structure.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_basic_fields(self, data)` - Extract basic text fields from the UI.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_date_of_birth(self, data)` - Extract date of birth from calendar widget with proper validation.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_dynamic_containers(self, data)` - Extract data from all dynamic list containers.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_gender_identity(self, data)` - Extract gender identity from checkboxes and custom input.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_loved_ones(self, data)` - Extract loved ones data from text field with structured parsing.
  - [OK] `UserProfileSettingsWidget._get_personalization_data__extract_notes(self, data)` - Extract notes for AI from text field.
  - [OK] `UserProfileSettingsWidget.get_personalization_data(self)` - Get all personalization data from the form, preserving existing data structure.
  - [OK] `UserProfileSettingsWidget.load_existing_data(self)` - Load existing personalization data into the form.
  - [OK] `UserProfileSettingsWidget.populate_timezones(self)` - Populate the timezone combo box with options and enable selection.
  - [OK] `UserProfileSettingsWidget.set_checkbox_group(self, group_name, values)` - Set checkboxes for a specific group based on values.
  - [OK] `UserProfileSettingsWidget.set_settings(self, settings)` - Set the user profile settings.

### `user/` - User Data and Context

#### `user/__init__.py`
**Functions:**
- [OK] `__getattr__(name)` - Lazy-load user package exports to avoid import cycles during module init.

#### `user/context_manager.py`
**Functions:**
- [OK] `__init__(self)` - Initialize conversation history storage for in-memory session exchanges.
- [OK] `_get_conversation_history(self, user_id)` - Return recent in-memory session exchanges for this user.
- [OK] `_get_minimal_context(self, user_id)` - Fallback minimal context if envelope-backed context generation fails.
- [OK] `add_conversation_exchange(self, user_id, user_message, ai_response)` - Add a conversation exchange to in-memory session history.
- [OK] `build_context_with_session_overlay(self, user_id)` - Build envelope-backed chatbot context with in-memory session exchanges overlaid.

Prefer ``build_chatbot_context_dict`` when session overlay is not needed.
- [OK] `clear_expired(self)` - Release idle session state; persisted chat interactions are unaffected.
- [OK] `clear_user(self, user_id)` - Release one user's session history without affecting other users.
- [OK] `format_context_for_ai(self, context)` - Format user context into a concise string for AI prompt.
- [OK] `get_session_conversation_history(self, user_id)` - Return recent in-memory session exchanges for this user.
**Classes:**
- [OK] `UserContextManager` - Tracks per-session chat exchanges and overlays them on envelope-backed context.
  - [OK] `UserContextManager.__init__(self)` - Initialize conversation history storage for in-memory session exchanges.
  - [OK] `UserContextManager._get_conversation_history(self, user_id)` - Return recent in-memory session exchanges for this user.
  - [OK] `UserContextManager._get_minimal_context(self, user_id)` - Fallback minimal context if envelope-backed context generation fails.
  - [OK] `UserContextManager.add_conversation_exchange(self, user_id, user_message, ai_response)` - Add a conversation exchange to in-memory session history.
  - [OK] `UserContextManager.build_context_with_session_overlay(self, user_id)` - Build envelope-backed chatbot context with in-memory session exchanges overlaid.

Prefer ``build_chatbot_context_dict`` when session overlay is not needed.
  - [OK] `UserContextManager.clear_expired(self)` - Release idle session state; persisted chat interactions are unaffected.
  - [OK] `UserContextManager.clear_user(self, user_id)` - Release one user's session history without affecting other users.
  - [OK] `UserContextManager.format_context_for_ai(self, context)` - Format user context into a concise string for AI prompt.
  - [OK] `UserContextManager.get_session_conversation_history(self, user_id)` - Return recent in-memory session exchanges for this user.

#### `user/profile_service.py`
**Functions:**
- [OK] `_list_from_command_value(value)` - Normalize a comma-separated command value to a list.
- [OK] `apply_profile_updates(user_id, entities)` - Apply ParsedCommand profile updates to account/context storage.
- [OK] `load_profile_sections(user_id)` - Load account, context, and preferences sections for profile display.
**Classes:**
- [OK] `ProfileSections` - Loaded profile data sections.
- [OK] `ProfileUpdateResult` - Result of applying profile updates.

#### `user/user_context.py`
**Functions:**
- [OK] `__new__(cls)` - Create a new instance.
- [OK] `get_instance_context(self)` - Get basic user context from the current UserContext instance.

Returns:
    dict: Dictionary containing basic user context information
- [OK] `get_preferred_name(self)` - Retrieves the preferred_name from the user_data dictionary.

Returns:
    str: The current preferred name, or None if not set.
- [OK] `get_user_id(self)` - Retrieves the user_id from the user_data dictionary.

Returns:
    str: The current user ID, or None if not set.
- [OK] `load_user_data(self, user_id)` - Loads user data using the new user management functions.

Args:
    user_id (str): The user ID whose data needs to be loaded.
- [OK] `save_user_data(self, user_id)` - Saves user data using the new user management functions.

Args:
    user_id (str): The user ID whose data needs to be saved.
- [OK] `set_preferred_name(self, preferred_name)` - Sets the preferred_name in the user_data dictionary.

Args:
    preferred_name (str): The preferred name to be set.
- [OK] `set_user_id(self, user_id)` - Sets the user_id in the user_data dictionary.

Args:
    user_id (str): The user ID to be set.
**Classes:**
- [MISSING] `UserContext` - No description
  - [OK] `UserContext.__new__(cls)` - Create a new instance.
  - [OK] `UserContext.get_instance_context(self)` - Get basic user context from the current UserContext instance.

Returns:
    dict: Dictionary containing basic user context information
  - [OK] `UserContext.get_preferred_name(self)` - Retrieves the preferred_name from the user_data dictionary.

Returns:
    str: The current preferred name, or None if not set.
  - [OK] `UserContext.get_user_id(self)` - Retrieves the user_id from the user_data dictionary.

Returns:
    str: The current user ID, or None if not set.
  - [OK] `UserContext.load_user_data(self, user_id)` - Loads user data using the new user management functions.

Args:
    user_id (str): The user ID whose data needs to be loaded.
  - [OK] `UserContext.save_user_data(self, user_id)` - Saves user data using the new user management functions.

Args:
    user_id (str): The user ID whose data needs to be saved.
  - [OK] `UserContext.set_preferred_name(self, preferred_name)` - Sets the preferred_name in the user_data dictionary.

Args:
    preferred_name (str): The preferred name to be set.
  - [OK] `UserContext.set_user_id(self, user_id)` - Sets the user_id in the user_data dictionary.

Args:
    user_id (str): The user ID to be set.

#### `user/user_preferences.py`
**Functions:**
- [OK] `__init__(self, user_id)` - Initialize UserPreferences for a specific user.

Args:
    user_id: The user's unique identifier
- [OK] `get_all_preferences(self)` - Get all preferences.
- [OK] `get_preference(self, key)` - Get a preference value.
- [OK] `is_schedule_period_active(user_id, category, period_name)` - Wrapper for :func:`core.schedule_runtime.is_schedule_period_active`.
- [OK] `load_preferences(self)` - Load user preferences using the new user management functions.
- [OK] `remove_preference(self, key)` - Remove a preference.
- [OK] `save_preferences(self)` - Save user preferences using the new user management functions.
- [OK] `set_preference(self, key, value)` - Set a preference and save it.
- [OK] `set_schedule_period_active(user_id, category, period_name, is_active)` - Wrapper for :func:`core.schedule_runtime.set_schedule_period_active`.
**Classes:**
- [OK] `UserPreferences` - Manages user preferences and settings.

Provides methods for loading, saving, and managing user preferences
including schedule period settings and general user preferences.

Note: This class is available but currently unused in the codebase. Most code
accesses preferences directly via get_user_data() and update_user_preferences().
This class is useful for workflows that need to make multiple preference changes
or track preference state during operations.

Example usage:
    prefs = UserPreferences(user_id)
    prefs.set_preference('theme', 'dark')
    prefs.set_preference('notifications', True)
    # Both changes saved automatically
  - [OK] `UserPreferences.__init__(self, user_id)` - Initialize UserPreferences for a specific user.

Args:
    user_id: The user's unique identifier
  - [OK] `UserPreferences.get_all_preferences(self)` - Get all preferences.
  - [OK] `UserPreferences.get_preference(self, key)` - Get a preference value.
  - [OK] `UserPreferences.is_schedule_period_active(user_id, category, period_name)` - Wrapper for :func:`core.schedule_runtime.is_schedule_period_active`.
  - [OK] `UserPreferences.load_preferences(self)` - Load user preferences using the new user management functions.
  - [OK] `UserPreferences.remove_preference(self, key)` - Remove a preference.
  - [OK] `UserPreferences.save_preferences(self)` - Save user preferences using the new user management functions.
  - [OK] `UserPreferences.set_preference(self, key, value)` - Set a preference and save it.
  - [OK] `UserPreferences.set_schedule_period_active(user_id, category, period_name, is_active)` - Wrapper for :func:`core.schedule_runtime.set_schedule_period_active`.

