# AI System Documentation

> **File**: `ai/SYSTEM_AI_GUIDE.md`
> **Audience**: Developers and AI collaborators working on MHM's AI system
> **Purpose**: Explain how the AI subsystem is structured, how it behaves at runtime, and how to extend it safely
> **Style**: Technical, concise, system-level (hybrid of conceptual and concrete details)
> **Last Updated**: 2026-11-05

AI reply failures ask users to retain their text and check the relevant saved task or settings before repeating requested changes. If a planned action cannot be prepared after earlier actions ran, show the earlier handler results and identify the current and remaining actions as not run. Do not discard completed outcomes or invite replay of the entire plan.

## 1. Overview

The MHM AI subsystem is responsible for generating context-aware, safety-aligned responses and for helping interpret user messages (for example, parsing commands) across all channels.

It is designed to:

- Centralize AI-specific logic (so channels can be added/removed without duplicating behavior)
- Use OpenAI models when configured, with clear fallbacks
- Build rich user context (history, mood, schedules, preferences) in a safe, controlled way
- Apply strict prompt, logging, and error-handling rules
- Support both rule-based and AI-enhanced parsing without making AI a single point of failure

This guide focuses on the AI implementation layer. For overall system design, see section 1. "Directory Overview" in [ARCHITECTURE.md](../ARCHITECTURE.md#1-directory-overview).

---

## 2. High-Level Architecture

### 2.1. Core components

The AI subsystem lives primarily under `ai/` (pipeline subpackages) and collaborates with `user/` and `core/`:

| Path | Role |
|---|---|
| `ai/chat/chatbot.py` | Main AI chatbot logic (modes, OpenAI calls, caching, fallbacks). |
| `ai/chat/action_planner.py` | Low-confidence action planning (`AIActionPlan`: answer-only, clarify, or execute-action). Uses up to two recent user turns so follow-ups like "add that as a task" can reuse a title the user already stated, and so "make that due tomorrow" can set `TASK_IDENTIFIER: that`. |
| `ai/prompts/manager.py` | Loads prompts and composes product-AI category prompts via `compose_product_prompt()`. |
| `ai/prompts/action_catalog.py` | Metadata-only action catalog for prompts/planner (no handler imports or writes). |
| `ai/prompts/flows.py` | Named product-AI flows and category ownership (`chat_response`, `action_interpretation`, `action_result_response`, `fallback_response`). |
| `ai/client/cache_manager.py` | Response and context caching with TTL and LRU cleanup. |
| `ai/context/service.py` | Canonical `AIContextEnvelope` for structured product-AI context. |
| `ai/context/analytics.py` | AI re-export of shared check-in analysis (`CheckinAnalysis`, `analyze_checkin_entries`). |
| `ai/context/chatbot_context.py` | Envelope-backed chatbot summary dict for contextual fallback personalization. |
| `ai/context/history.py` | Persists and retrieves per-user conversational history. |
| `ai/client/openai_client.py` | Sends Responses requests and checks configured model access. |
| `ai/chat/interaction_types.py` | Named interaction types mapped from `generate_response` modes. |
| `ai/fallback/` | Template and data-aware fallback responses when OpenAI is unavailable or API calls fail. Coordinator, check-in summary, conversational keyword support, personalized greetings, and categories live here. Public API: `get_fallback_responses().contextual(...)` / `.personalized(...)`. |
| `ai/prompts/command_interpreter.py` | Mode detection, command parsing prompts, and structured extraction from model output. |
| `ai/chat/response_generator.py` | Builds comprehensive conversational context prompts via `assemble_comprehensive_messages()`. |
| `ai/prompts/command_registry.py` | Dynamic command intent list for the command system prompt (from rule-based parser patterns). |
| `communication/message_processing/command_parser.py` | Enhanced command parser combining rule-based and AI parsing. |
| `communication/message_processing/action_plan_executor.py` | Executes `AIActionPlan` through `dispatch_structured_command` and result-aware replies. |

**Module ownership:** `ai/chat/chatbot.py` orchestrates OpenAI, locks, cache, and mode routing and calls `get_fallback_responses()`, `get_command_interpreter()`, and `get_response_generator()` directly. Channels import only `get_ai_chatbot()`; behavior tests that target module logic should use the canonical getters, not private chatbot delegates. See [SYSTEM_AI_OVERHAUL_PLAN.md](../archive/SYSTEM_AI_OVERHAUL_PLAN.md) Section 8.1.
Supporting modules:

- `user/context_manager.py`  
  - In-memory session-history overlay on envelope-backed chatbot context.
- `core/response_tracking.py`  
  - Stores and retrieves recent responses and check-ins for use in context.
- `core/config.py`  
  - AI- and LM-Studio-related configuration (URLs, timeouts, thresholds).
- `core/error_handling.py` and `core/logger.py`  
  - Centralized error handling and logging for all AI components.

### 2.2. Request / response flow (simplified)

At a high level:

1. A message arrives from a channel (e.g., Discord, Email) and enters `InteractionManager.handle_message`.
2. **Hybrid routing (rule-parser-first):**
   - High-confidence structured parse (`confidence >= min_command_confidence`, default 0.3): dispatch via `dispatch_structured_command` (planner is not invoked).
   - Low-confidence message with `AI_ACTION_PLANNER_ENABLED=true` (default on): `ActionPlanner` -> `ActionPlanExecutor` (answer-only, clarify, or execute-action through existing handlers). Planning stays compact (no full context envelope) but includes up to two recent user turns so pronouns like "that" can map to a title the user already said. Update/complete/note follow-ups that say "that" fill `task_identifier` with `that`; the task handler resolves it to a recent or mentioned task and asks when a leftover task would be a guess. After that ask, a number (`1.`) or the task name applies the remembered update. Thinking-out-loud creates (`i should...`, `i gotta...`) are high-confidence `create_task` with `confirm=true` and ask before saving (bot copy says "task list", not "list", because notebook lists are a separate note type).
   - Planner returns `None`: retry partial structured parse when usable, then contextual chat.
   - Planner disabled: low-confidence messages go straight to contextual chat.
3. When a free-form AI reply is needed, code calls into `AIChatBotSingleton.generate_response` or `generate_contextual_response`.
4. The chatbot:
   - Detects mode (`chat`, `command`, `command_with_clarification`, or `personalized`).
   - Builds one `AIContextEnvelope` and reuses it for session overlay, fallback, and conversational prompt assembly.
   - Builds prompts via `PromptManager.compose_product_prompt()` plus envelope prompt sections (not duplicated behavioral rules in code).
   - Calls OpenAI (if available) with timeouts and error handling.
   - Applies **mode-specific** cleaning (`_post_process_generated_response(mode, ...)`): personalized messages strip letter sign-offs, homework-style `Use Case` / `Scenario` dumps, and placeholder names like `[Your Name]`.
   - Caches appropriate responses via `ResponseCache` (skip contextual cache when prior session turns exist).
5. The final response goes back through the communication layer to the user.

Completed context/action overhaul history: [PRODUCT_AI_RESPONSE_INFLUENCE_AUDIT.md](../archive/PRODUCT_AI_RESPONSE_INFLUENCE_AUDIT.md).

---

## 3. Entry Points and Modes

### 3.1. Main runtime entry points

The core public entry points in `ai/chat/chatbot.py` are:

- `generate_response(user_prompt, timeout=None, user_id=None, mode=None)`  
  - Core synchronous generation function used by other helpers.  
  - Decorated with `@handle_errors("generating AI response", default_return="I'm having trouble generating a response right now. Please try again in a moment.")`.
- `async_generate_response(user_prompt, user_id=None)`  
  - Thin async wrapper that runs `generate_response` on an executor.
- `generate_contextual_response(user_id, user_prompt, timeout=None)`  
  - Builds rich context for the user first, then calls into `generate_response`.
- Higher-level helpers in communication or parsing modules call these functions; avoid calling OpenAI directly from elsewhere.

All of these are accessed via a singleton instance; use `get_ai_chatbot()` rather than instantiating the chatbot class directly.

### 3.2. Interaction types and modes

Per [SYSTEM_AI_OVERHAUL_PLAN.md](../archive/SYSTEM_AI_OVERHAUL_PLAN.md), the system separates **why** AI is called from **what** happens with the output. `AIInteractionType` in `ai/chat/interaction_types.py` is the canonical name; `generate_response(..., mode=...)` remains the runtime API.

| `AIInteractionType` | Typical `mode` | User-visible? | May execute actions? |
|---------------------|----------------|---------------|----------------------|
| `conversational` | `chat` | Yes | No |
| `command_interpretation` | `command` | No | No (structured candidate only) |
| `clarification` | `command_with_clarification` | Yes (short question) | No |
| `fallback` | (any; LM/API failure paths) | Yes | No |

**AI output is not system authority.** Only deterministic handlers in `communication/message_processing/` (for example `interaction_manager._handle_structured_command`, rule-based `EnhancedCommandParser`) validate and execute actions. AI must not claim an action completed unless the deterministic layer did it.

**Chat mode** (`mode="chat"`): general wellness/support conversation; no response caching for natural variation.

**Command mode** (`mode="command"`): structured parsing for `EnhancedCommandParser`; caching when safe; output cleaned via `get_command_interpreter().extract_command_from_response`.

**Clarification mode** (`mode="command_with_clarification"`): follow-up questions when command fields are ambiguous; routed by `get_command_interpreter().detect_mode` / `interaction_manager._try_ai_command_parsing`.

**Fallback**: `ai/fallback/` supplies templates and check-in-aware text when OpenAI is down, the API is busy, or generation fails. Fallbacks must not pretend AI succeeded or invent data not retrieved deterministically.

**Fallback ownership boundary**: Fallback *content* and routing belong in `ai/fallback/`. `communication/` adapters (Discord, email, etc.) format and deliver messages only; they must not own business fallback text or check-in-aware wording. See Phase 4.5 in [SYSTEM_AI_OVERHAUL_PLAN.md](../archive/SYSTEM_AI_OVERHAUL_PLAN.md).

`get_command_interpreter().detect_mode(user_prompt)` chooses a mode when `generate_response` is called without `mode=`. Prefer explicit `mode=` from callers that already know the interaction type (for example command parsing).

When you add new high-level capabilities, prefer:

- Keeping **mode detection rules** in `ai/prompts/command_interpreter.py`, and
- Introducing **explicit mode override** where higher-level code already knows the correct mode.

### 3.3. Command parsing integration

The enhanced command parser in `communication/message_processing/command_parser.py` uses two layers:

1. **Rule-based parsing**  
   - Regex patterns for common intents (`create_task`, `update_task`, `edit_schedule_period`, etc.).
   - If a high-confidence match is found (above `AI_RULE_BASED_HIGH_CONFIDENCE_THRESHOLD` in `core/config.py`), it returns a structured `ParsedCommand` without calling AI.

2. **AI-enhanced parsing**  
   - When the rule-based layer is not confident enough, `EnhancedCommandParser._ai_enhanced_parse` calls:
     ```python
     ai_response = self.ai_chatbot.generate_response(
         message,
         mode="command",
         user_id=user_id,
         timeout=AI_COMMAND_PARSING_TIMEOUT,
     )
     ```
   - The AI is expected to return either:
     - A key-value style response, or
     - JSON with `intent` and `details`, which the parser then normalizes into a `ParsedCommand`.

Confidence scores for AI parsing rely on thresholds from `core/config.py`:
- `AI_AI_PARSING_BASE_CONFIDENCE`
- `AI_AI_PARSING_PARTIAL_CONFIDENCE`
- `AI_AI_ENHANCED_CONFIDENCE_THRESHOLD`

Do not hard-code these thresholds in new code; use the values from `core/config.py` and, where necessary, refer to section 9. "Configuration" in this guide.

### 3.4. Command intent list injection (live paths)

The command system prompt must list the same intents as the rule-based parser. Do not maintain a second hardcoded list in `ai/chat/chatbot.py` or channel code.

**Single source:** `EnhancedCommandParser.intent_patterns` in `communication/message_processing/command_parser.py`. On construction, the parser sets the module-global `RULE_BASED_INTENT_PATTERNS`.

**Bridge:** `ai/prompts/command_registry.py` exposes `get_command_intent_names()` and `inject_command_actions_into_prompt()`. The registry lazy-imports `get_rule_based_intent_names()` from the parser to avoid circular imports during package init.

**Runtime contract:** `ai.prompts.planning.build_planning_system_prompt()` supplies one canonical ACTION contract and live action-field definitions. `PromptManager.get_prompt("command")`, its template accessor, and `CommandInterpreter.create_command_parsing_prompt()` share that contract. The compatibility command parser requests one action; the action planner supports ordered multiple actions. Prose clarification is a separate, non-executing request.

**Initialization:** The action catalog initializes the parser registry lazily, after prompt-manager construction, to avoid circular startup. `resources/prompts/command.txt` is retired and is not read at runtime. The registry's text-injection helper remains available for callers with older templates.

**Name canonicalization:** `canonicalize_intent_name()` in `communication/message_processing/intent_validation.py` maps spaced/hyphenated ACTION lines (`create note`, `start check-in`) onto live parser names. The command parser uses that helper directly. AI code (action planner) must call the re-export on `ai/prompts/command_registry.py` instead of importing communication. This replaces hardcoded 3-5 item alias lists.

**Tests:** `tests/unit/test_command_prompt_injection_live_path.py` (exact set equality for catalog, injected prompt, and planning summary). Registry unit tests in `tests/unit/test_command_registry.py` cover line replacement and self-init.

---

## 4. Context and Conversation State

### 4.1. Context envelope and user context manager

Product-AI context is envelope-first. Derived check-in metrics are computed once and stored on the envelope.

- `checkins/analysis.py` (`CheckinAnalysis`, `analyze_checkin_entries`)  
  - Canonical check-in calculator for chat, fallback, and `CheckinAnalytics` wellness/reports. One wellness formula (mood 30 / energy 20 / habits 30 / sleep 20); missing components are omitted and weights renormalized. Named wellness score still requires at least 3 check-ins.
- `ai/context/service.py` (`build_ai_context_envelope`, `AIContextEnvelope`)  
  - Canonical structured context: account, preferences, tasks, check-ins, messages, schedules, notebooks, health, conversation, action catalog, and analytics (`checkin_analysis` plus counts).
- `ai/context/analytics.py`  
  - Thin AI re-export of `checkins.analysis` so existing imports keep working.
- `ai/context/chatbot_context.py` (`build_chatbot_context_dict`)  
  - Envelope-backed summary dict for contextual fallback personalization. Accepts an existing envelope.
- `user/context_manager.py` (`UserContextManager`)  
  - Session-history overlay only. Prefer `build_chatbot_context_dict` when overlay is not needed. Accepts an existing envelope.

`generate_contextual_response` builds the envelope once and passes it through overlay, fallback, and prompt assembly.

If context cannot be built (for example, missing data, file corruption), envelope builders fall back to safe empty sections rather than failing the entire AI request.

#### 4.1.1. Google Health context

Google Health personalized messages refresh data before building their context,
including when AI is unavailable and the fallback message is used. Pulls and
failed attempts are reused for five minutes to avoid repeated provider requests.
The refresh respects message personalization permissions, feature state, and
testing mode. A failed refresh leaves normal saved-data/general-message fallback
behavior available. The background local-time sync schedule remains active.

`ai/context/service.py` builds the health section through `core/health_context_builder.py`; `ai/context/assembly.py` appends selected health guidance. The builder respects disabled/paused account feature state and signal availability. Tone guidance is coarse, while recent-pattern text can include rounded sleep hours, steps, active minutes, and streaks. These are wellness context, not medical interpretation; prompts must not diagnose or recommend treatment. Separate `use_in_messages` / `use_in_chat` preferences remain deferred in TODO.md section 4.1. See `tests/unit/test_health_context_builder.py` for the implemented context contracts.

### 4.2. Conversation history and recent activity

Conversation history lives through:

- `ai/context/history.py`  
  - Handles storage and retrieval of messages per user.
  - Limits the number of entries used in prompts to keep context manageable (most recent interactions only).
- `core/response_tracking.py`  
  - Provides `get_recent_responses`, `get_recent_checkins`, and related helpers.
  - Stores user interactions in JSON files under user-specific directories.
  - Decorated with `@handle_errors` to avoid crashes when log files are missing or corrupted.
- `ai/chat/action_planner.py`  
  - For low-confidence follow-ups, reads up to two recent **user** turns from in-memory session history and `get_recent_chat_interactions`. It does not load the full context envelope. Pronoun updates (`make that due tomorrow`) are resolved later by [`tasks/task_reference.py`](../tasks/task_reference.py) from recent chat titles or a recently touched task. After a more recent completion, "that" asks which task instead of updating a leftover.

`analyze_checkin_entries` uses recent check-in rows to include:

- Average mood/energy, breakfast and brushing rates, trends, and the shared wellness score.
- Insights used by phrasing and fallback copy.

When you add new forms of tracked data, prefer:

1. Extending `core/response_tracking.py` (or related tracking utilities).
2. Updating `build_ai_context_envelope` section builders.
3. Putting new derived check-in metrics in `checkins/analysis.py`, not in assembly or `CheckinAnalytics`.
4. Keeping the context summary short and stable to avoid prompt bloat.

### 4.3. Conversational context and actionability

Comprehensive chat prompts are assembled in `ai/context/` (`ai/context/assembly.py` orchestrates; `ai/context/phraser.py` phrases facts; behavioral rules live in `resources/prompts/product_ai/*.txt` and are composed by `ai/prompts/manager.py`). `ai/chat/response_generator.py` calls `assemble_comprehensive_messages()` for `mode="chat"` / contextual generation.

**`ai/` package layout (pipeline-aligned):**

| Subpackage | Role |
|---|---|
| `ai/client/` | OpenAI API, connection manager, response cache |
| `ai/context/` | `AIContextEnvelope`, context phrasing, chat message assembly |
| `ai/prompts/` | Category composition, command interpretation helpers, action catalog |
| `ai/chat/` | Chatbot orchestration, response post-processing, action-boundary checks |
| `ai/fallback/` | Deterministic copy when the model is unavailable |

Import paths use the subpackages above (`ai.chat.chatbot`, `ai.context.assembly`, `ai.prompts.manager`, etc.). Legacy flat modules (`ai.chatbot`, `ai.prompt_manager`, `ai.fallback_responses`, `ai.conversational_context`) were removed after migration.

**Assembly order (high level):**

1. Profile and goals (`append_profile_sections`)
2. Feature availability (`append_feature_enablement`) - see table below
3. Check-in summary and trends (skipped when check-ins disabled)
4. Conversation history
5. Today's check-in status (skipped when check-ins disabled)
6. Recent automated sends (`append_recent_sent_messages`) - only when automated messages enabled
7. Task reminder line from recent sends (only when messages enabled and a task_reminders send exists)
8. Task data
9. Schedule details (skipped when automated messages disabled)

**Feature flags in prompts** (`append_feature_enablement`):

| Account feature (`account.features`) | Helper | When disabled, context tells the model |
|--------------------------------------|--------|--------------------------------------|
| `checkins` | `is_user_checkins_enabled()` | Do not mention check-ins or check-in data |
| `task_management` | `are_tasks_enabled()` | Task creation is available and scheduled task reminders are off |
| `automated_messages` | `is_automated_messages_enabled()` | Do not mention scheduled categories, recent sends, or enabling automated messages |

**Recent automated messages:** `append_recent_sent_messages` lists up to three non-checkin sends (full text for the most recent). Check-in outbound messages are excluded from this block. `data_honesty.txt` adds: do not suggest repeating the same category unless the user asks.

**Actionability boundaries:**

- Context supplies facts; `data_honesty.txt` and `action_boundaries.txt` forbid fabricating data and claiming completed actions.
- Disabled features must not appear in suggestions even if stale files exist on disk (sections are gated before reading sends/schedules).
- Task reminder context is additive when a recent `task_reminders` send exists and scheduled task reminders are enabled.

**Tests:** `tests/ai/test_context_includes_recent_messages.py` (recent sends + task reminder); `tests/unit/test_conversational_context_actionability.py` (feature flags and messages-disabled gating); `tests/behavior/test_conversational_action_boundaries.py` (prompt ACTION BOUNDARIES rules, false-CRUD detection, validator integration, fallback regression); `tests/unit/test_ai_action_planner.py` (recent-turn grounding for follow-up creates and pronoun updates); `tests/unit/test_task_reference.py` (pronoun task resolution). Shared detector: `ai/chat/action_boundaries.py`.

---

## 5. Prompting and Model Interaction

### 5.1. Prompt manager and product-AI categories

**Rule:** Product AI flows choose categories; categories own prompt text; runtime services provide data and actions.

Canonical product-AI composition is `PromptManager.compose_product_prompt(flow_name)` using ownership from `ai/prompts/flows.py`. Category files live under `resources/prompts/product_ai/`:

| Category | File | Owns |
|---|---|---|
| `persona` | `persona.txt` | Personality, style, length defaults |
| `reply_rules` | `reply_rules.txt` | Greetings, direct answers, follow-ups, stated-fact reuse, task list vs notebook list wording |
| `data_honesty` | `data_honesty.txt` | Context visibility, missing-data honesty |
| `action_boundaries` | `action_boundaries.txt` | No false CRUD claims; safe offer language |
| `available_actions` | (runtime) | Injected from `AIActionCatalog`, not a prompt file |

Command parsing uses the shared ACTION contract in `ai.prompts.planning.build_planning_system_prompt` and live catalog field metadata.

`resources/prompts/assistant_system_prompt.txt` is a comment-only override stub when `AI_USE_CUSTOM_PROMPT` is enabled; canonical persona text is `product_ai/persona.txt`.

When you adjust conversational behavior, edit the category file for that concern. Do not reintroduce duplicated rules in `ai/chat/chatbot.py`, fallback copy, or post-processing (post-processing cleans leaks/format only, plus narrow coherence/fact reinforcement).

### 5.2. OpenAI integration

`ai/chat/chatbot.py` delegates model interaction to OpenAI via HTTP:

- Uses OpenAI configuration from `core/config.py`:
  - `OPENAI_BASE_URL`
  - `OPENAI_API_KEY`
  - `OPENAI_MODEL`
  - `AI_API_CALL_TIMEOUT` and related timeouts.
- `ai/client/openai_client.py` sends `POST /responses` with `store=false`, bounded output, and policy checks before HTTP. It extracts assistant output text and rejects incomplete, refused, or malformed responses. Stop sequences are applied locally; temperature is omitted for model compatibility.
- `ai/client/openai_client.py` checks configured model access using `GET /models/<model>`. It never generates test completions, starts a local process, or loads a local model.
- The default is `gpt-5.4-mini` with no reasoning. `AI_CONTEXT_TOKENS` bounds input independently of the model's context window.
- Keep `OPENAI_API_KEY` in local environment configuration. An explicit project `.env` key wins over inherited Windows credentials (including an explicit blank); deployments without that local setting use the process environment. No key is exposed in status, website settings, or request-failure logs.

`AIChatBotSingleton`:

- Tests OpenAI connectivity at initialization (`_test_openai_connection`).
- Uses `openai_available` flags to decide whether to call the model or fall back to local responses.
- Applies timeouts to each request so a hung OpenAI instance does not block the whole app.

Do not bypass these helpers or call OpenAI directly from other modules.

### 5.3. Optional AI usage policy

`ai/usage_policy.py` is the provider-neutral boundary that decides whether a model-backed feature may run:

- Desktop **Admin > AI Controls** owns installation-wide global and feature switches. They are administrator settings, excluded from website user settings.
- Saved overrides in `BASE_DATA_DIR/ai_usage_settings.json` take precedence over environment defaults, apply to subsequent policy checks across processes, and fail closed when unreadable. The desktop dialog can restore environment defaults. Requests already in progress may finish.
- `AI_USAGE_MODE=automatic` preserves normal model use.
- `AI_USAGE_MODE=manual` blocks automatic calls and allows only explicitly requested task breakdown. Desktop Admin > AI Controls exposes the same choice. Global off and task-breakdown disables still win.
- `AI_USAGE_MODE=off` prevents model requests while deterministic handlers and fallbacks continue.
- `AI_DISABLED_FEATURES` disables selected features: conversation, command interpretation, personalized messages, action planning, response enhancement, task breakdown, or model-based task-effort estimates.

`ai/client/openai_client.py` enforces the policy immediately before HTTP requests. Higher-level chatbot paths check it before reading the AI response cache, so disabling a feature cannot return an older generated response. Direct feature callers pass their `AIUsageFeature` when requesting a completion.

The policy intentionally does not implement billing budgets or price tracking; the provider owns those controls. Explicit authorization is passed as `explicit_request=True` from the task handler through `suggest_breakdown` to the client for that request only. Other features cannot use this flag to bypass manual mode. Manual breakdown calls the client directly without chatbot availability initialization, which is blocked for automatic use in manual mode; client failures retain the own-step fallback.

---

## 6. Caching and Performance

### 6.1. Response and context caches

`ai/client/cache_manager.py` provides:

- `ResponseCache`:
  - Caches AI responses keyed by prompt, user_id, and prompt type.
  - Uses TTL and LRU cleanup to control memory usage.
  - Controlled by:
    - `AI_CACHE_RESPONSES`
    - `AI_RESPONSE_CACHE_TTL`
- `ContextCache`:
  - Caches built context to avoid recomputing expensive summaries on every request.
  - Controlled by:
    - `CONTEXT_CACHE_TTL`

Cache identities serialize separate user, prompt-type, and prompt fields; a missing
identity is distinct from the literal user ID `anonymous`. Context-cache reads and
writes and session-history reads return independent nested values. Diagnostics
record lengths rather than private prompt/context previews. Reused envelopes must
match the requested user's metadata before prompt assembly, summary construction,
or fallback personalization. See [AI isolation spec](../specs/ai-user-context-isolation.md).

After website account deletion, `ai/context/lifecycle.py` clears initialized AI
caches, session overlay, and conversation history for that user only. Cleanup
failure is reported as unconfirmed deletion. Signed-in users can review, edit,
delete individual saved chat exchanges, clear all saved chat history, or disable
persistent conversation memory in Account settings. Disabling memory clears saved
cross-channel exchanges and the website transcript copy; later turns are excluded
from saved history and conversational context. Memory mutations invalidate that
user's initialized AI state. Website deletion and cross-channel message processing
share an account lifecycle lock so stale in-process work cannot recreate a deleted
account's chat files. Administrator deletion, shared sessions, and distributed
workers remain in the [multi-user roadmap](../development_docs/MULTI_USER_ROADMAP.md).

`AIChatBotSingleton.generate_response`:

- Skips cache for pure chat responses and certain fallback messages to allow variation.
- Uses cache only when the key is valid (for example, non-empty prompt and mode).
- Cleans cached command responses (for example, extracting just the relevant JSON or key-value segment).

### 6.2. Locks and concurrency

To avoid concurrent generation conflicts, the chatbot uses:

- A global `_generation_lock` to guard certain shared operations.
- Per-user locks (`_locks_by_user`) backed by `threading.Lock`:
  - Allows concurrent requests across users.
  - Serializes requests per user to avoid interleaving conversation state or exceeding model capacity.

When adding new concurrent behavior around AI calls, reuse these locks instead of adding new global synchronization primitives.

---

## 7. Configuration and Feature Flags

AI configuration semantics are defined in section 6. "OpenAI and AI behavior" in [CONFIGURATION_REFERENCE.md](../CONFIGURATION_REFERENCE.md#6-openai-and-ai-behavior); cache lifecycle semantics are in section 12. "Context cache behavior (canonical semantics)" in [CONFIGURATION_REFERENCE.md](../CONFIGURATION_REFERENCE.md#12-context-cache-behavior-canonical-semantics).

All AI-related configuration is loaded in `core/config.py`. When changing AI behavior:

1. Prefer adjusting existing configuration values (or their environment variables) rather than hardcoding new constants.
2. If you add new AI-related configuration, ensure it is:
   - Validated in `core/config.py`, and
   - Documented in [CONFIGURATION_REFERENCE.md](../CONFIGURATION_REFERENCE.md) (and any relevant human guide sections that provide operational context).

## 8. Error Handling and Fallbacks

AI components rely heavily on the centralized error handling system:

- Most public methods in the AI stack are decorated with `@handle_errors`, for example:
  - `get_command_interpreter().detect_mode`
  - `generate_response`
  - `build_user_context`
  - Cache operations
  - Command parsing

For detailed patterns, see:

- section 2. "Architecture Overview" in [ERROR_HANDLING_GUIDE.md](../core/ERROR_HANDLING_GUIDE.md#2-architecture-overview) and section 4. "Error Categories and Severity" in [ERROR_HANDLING_GUIDE.md](../core/ERROR_HANDLING_GUIDE.md#4-error-categories-and-severity).

### 8.1. Typical AI-specific fallbacks

Common fallback behaviors include:

- If OpenAI is not available or model calls repeatedly fail:
  - Use a local, simple fallback response (for example, supportive generic messages) via `get_fallback_responses().contextual`.
  - Log the failure to the AI component logger and, where appropriate, to user-activity logs.
- If context building fails:
  - Log the failure.
  - Use a minimal "New user" context string and continue with generation rather than failing the entire request.
- If caching operations fail:
  - Log and continue without caching instead of blocking.

When extending behavior:

- Do not raise new exceptions at the edges of the AI subsystem without routing them through `handle_errors`.
- Prefer adding new, specific error messages and recovery actions in `core/error_handling.py` rather than catching everything locally and swallowing errors silently.

---

## 9. Testing and Troubleshooting

### 9.1. Automated tests

The AI subsystem is covered both by general tests and AI-specific functionality tests.

- For overall testing strategy and layout, see:
  - section 1. "Purpose and Scope" in [TESTING_GUIDE.md](../tests/TESTING_GUIDE.md#1-purpose-and-scope) and section 3. "Fixtures, Utilities, and Safety" in [TESTING_GUIDE.md](../tests/TESTING_GUIDE.md#3-fixtures-utilities-and-safety).
- For AI-specific functional tests, see:
  - [SYSTEM_AI_FUNCTIONALITY_TESTING_GUIDE.md](../tests/ai/SYSTEM_AI_FUNCTIONALITY_TESTING_GUIDE.md) for behavior-focused AI test flows.
  - [MANUAL_TESTING_GUIDE.md](../tests/MANUAL_TESTING_GUIDE.md) and [MANUAL_DISCORD_TEST_GUIDE.md](../tests/MANUAL_DISCORD_TEST_GUIDE.md) for channel-specific manual checks.

These guides describe how to:

- Run automated AI functionality tests (for example, via `tests/ai/run_ai_functionality_tests.py`).
- Validate mode detection behavior.
- Confirm that prompts, context, and fallbacks behave as expected.
- Check that error handling and logging work correctly for AI failures.

### 9.2. Logs and debugging

AI-related logs are routed to component loggers named:

- `ai` / `ai_chatbot`
- `ai_context`
- `ai_cache`
- `ai_prompt`
- `user_activity` (for response tracking)

For logging details, see:

- section 2. "Logging Architecture" in [LOGGING_GUIDE.md](../logs/LOGGING_GUIDE.md#2-logging-architecture) and section 4. "Component Log Files and Layout" in [LOGGING_GUIDE.md](../logs/LOGGING_GUIDE.md#4-component-log-files-and-layout).

When debugging:

1. Check the AI component logs for mode detection, prompt building, and OpenAI call issues.
2. Check `user_activity` logs and response tracking files for context/history problems.
3. Use configuration validation helpers in `core/config.py` to detect misconfiguration (for example, invalid URLs or timeouts).

### 9.3. Common troubleshooting steps

If AI responses stop working or degrade:

- Verify `OPENAI_API_KEY`, model access, network connectivity, and provider quota.
- Check timeouts (`AI_API_CALL_TIMEOUT`, `AI_TIMEOUT_SECONDS`, `AI_COMMAND_PARSING_TIMEOUT`) for values that are too low or too high.
- Inspect AI logs for repeated errors or timeouts.
- Confirm that the system prompt file exists at `AI_SYSTEM_PROMPT_PATH` and is readable.
- Run AI functionality tests to see whether failures are localized (for example, only parsing) or global (OpenAI down).

---

## 10. Module Map (Short Reference)

For quick navigation when working on the AI subsystem:

- `ai/chat/chatbot.py`  
  - Main AI entry points, modes, OpenAI calls, caching, and concurrency.
- `ai/context/service.py`  
  - Canonical envelope construction and section metadata.
- `ai/context/analytics.py`  
  - Check-in analytics shared by phrasing and fallback.
- `user/context_manager.py`  
  - Manages user profile, preferences, schedules, and insights; produces a structured AI context object.
- `core/response_tracking.py`  
  - Stores and retrieves user responses, check-ins, and interactions.
- `ai/prompts/manager.py`  
  - System prompt and product-AI category composition; safety and style rules.
- `ai/client/cache_manager.py`  
  - Response and context caches (TTL and LRU).
- `ai/context/history.py`  
  - Conversation history persistence; limits history passed into prompts.
- `ai/client/openai_client.py`
  - Responses transport and model-access checks without generation or local process management.
- `communication/message_processing/command_parser.py`  
  - Enhanced command parser using both rule-based and AI-assisted parsing.
- `core/config.py`  
  - AI configuration values, thresholds, and validation logic.


## 11. Prompt follow-ups, selection, and evaluation

Planning sends at most two bounded recent user turns and, only for a follow-up reference, the most recent assistant reply (up to 4,000 characters; oversized replies are omitted). Assistant text is reference material, never authorization or execution evidence. Entity grounding accepts an explicitly selected numbered suggestion or a single clear action offer; ambiguous selections cannot supply a missing title. Existing handler validation and confirmation requirements remain authoritative.

Conversation assembly honors the envelope's selected domains. Time, account/feature state, preferences, and recent conversation remain available; detailed tasks, check-ins, health, messages, schedules, notebooks, analytics, and personal context are included by relevance. Follow-up domain selection can consult recent user turns. Selection uses word boundaries to avoid accidental matches such as `rest` inside `interested`.

Content repairs intervene on recognizable unusable deflections, not every request about a fact, focus, feelings, capabilities, or stories. Normal statements that a feature is disabled are not prompt leaks. Output sanitation and false-action-claim checks remain in place.

For synthetic-only live checks, run `python -m tests.ai.evaluate_prompts --live --repeat 2 --output tests/ai/results/ai_prompt_evaluation.json`. This makes paid requests using the configured model and policy, without handlers, user-store writes, or fallbacks. It records raw/final responses, topic/contract checks, request latency, and provider token usage. A failed request is a failed evaluation, not a fallback success. Read the raw/final examples as well as the checks; the finite cases are not a general quality guarantee. See the [AI functionality testing guide](../tests/ai/SYSTEM_AI_FUNCTIONALITY_TESTING_GUIDE.md) for current cases, evidence, and review requirements.
