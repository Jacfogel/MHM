# AI user context isolation

> **File**: `specs/ai-user-context-isolation.md`
> **Last Updated**: 2026-12-01
> **Implementation**: `ai/client/cache_manager.py`, `ai/context/service.py`, `ai/context/assembly.py`, `ai/context/chatbot_context.py`, `ai/fallback/context.py`, `ai/context/lifecycle.py`, `user/context_manager.py`, `core/response_tracking.py`, `core/user_lifecycle.py`, `core/web_privacy.py`, `core/web_account_service.py`, `communication/message_processing/interaction_manager.py`, `communication/communication_channels/website/inbox.py`
> **Automated tests**: `tests/ai/test_cache_manager.py`, `tests/unit/test_conversational_context_envelope.py`, `tests/behavior/test_retained_message_memory.py`, `tests/unit/test_web_account_service.py`, `tests/unit/test_logging_privacy.py`, `tests/unit/test_conversation_memory_controls.py`

## 1. Purpose

Keep reused AI context and cached replies scoped to their owning account.

## 2. Requirements

### 2.1. Requirement: Cache identities remain distinct

- Response-cache identities SHALL preserve user, prompt type, and prompt boundaries. An absent user ID SHALL differ from a literal user ID named anonymous.
- Context-cache reads and writes and session-history reads SHALL use independent copies of nested mutable values.
- Cache and contextual-generation diagnostics SHALL NOT include prompt or personal-context previews.

#### Scenario: Ambiguous delimiters

GIVEN two user and prompt-type combinations that produce the same colon-joined text, WHEN one user caches a reply, THEN the other combination SHALL not retrieve it.

### 2.2. Requirement: Reused envelopes require ownership

- Prompt assembly, chatbot summaries, and contextual fallbacks SHALL reject an envelope whose metadata lacks the requested user ID or names a different user.
- Rejection SHALL use the existing safe error boundary without exposing the foreign envelope in replies or diagnostic text.

#### Scenario: Foreign envelope

GIVEN an envelope belonging to another account, WHEN it is supplied for a user's reply, THEN no foreign names, tasks, history, or context SHALL appear in the generated message array or fallback context.

### 2.3. Requirement: Website deletion clears initialized AI state

- Successful website account deletion SHALL clear that user's initialized response/context caches, session overlay, and conversation-history manager state.
- Cleanup SHALL be idempotent, SHALL preserve other users' entries, and SHALL not initialize unused cache/history instances.
- Cleanup failure SHALL return the existing unconfirmed-deletion response instead of reporting success.

### 2.4. Requirement: Users control saved conversation memory

- Authenticated memory reads and mutations SHALL use the account resolved by the server; client-supplied user IDs SHALL not select records.
- A user SHALL be able to review, correct, delete one saved exchange, clear all saved exchanges, and disable persistent conversation memory.
- Disabling persistent memory SHALL clear saved chat exchanges and the website transcript copy. Future exchanges SHALL not be added to saved history or returned as conversational context.
- Edits and deletes SHALL use a revision of the complete current history and a stable interaction identifier, rejecting stale writes.
- A successful edit, deletion, or clear SHALL invalidate initialized AI caches, session history, and conversation context for that user only.
- Website account deletion and cross-channel message processing SHALL serialize on the same account lifecycle lock. A completed deletion SHALL prevent stale in-process message work from recreating the deleted account's conversation files.
- Operational diagnostics SHALL not contain message or response previews.

#### Scenario: Disable persistent memory

GIVEN an account with saved cross-channel chat history, WHEN its signed-in user disables conversation memory, THEN the persistent history and website transcript copy are cleared, future chat turns are not retained, and old turns are absent from AI context.

#### Scenario: Stale memory edit

GIVEN two memory pages based on the same revision, WHEN one page changes a saved exchange, THEN a mutation from the older page is rejected without overwriting the newer history.

#### Scenario: Message races with deletion

GIVEN an account deletion and a cross-channel conversation request arriving concurrently, WHEN deletion completes, THEN the request either finishes before deletion and is removed with the account or is rejected after deletion; it cannot recreate conversation data.

## 3. Out of scope

Administrator deletion paths, shared sessions, and distributed workers remain out of scope. This contract does not certify complete account isolation across every subsystem or replace live pilot and backup-restore evidence.

## 4. Manual test checklist

- On isolated accounts, compare private conversation context and cached replies across account switching.
- Delete one isolated website account and verify the other account's conversation still works.
- Disable conversation memory, confirm history and website transcript disappear, then send another turn and confirm it is not retained or used as later context.
- Edit and delete individual exchanges; verify stale tabs must reload before saving.
- Race a cross-channel message with account deletion and verify no deleted conversation file is recreated.

## 5. Related documentation

- [AI guide](../ai/SYSTEM_AI_GUIDE.md)
- [Multi-user roadmap](../development_docs/MULTI_USER_ROADMAP.md)
- [Website guide](../website/WEBSITE_GUIDE.md)
