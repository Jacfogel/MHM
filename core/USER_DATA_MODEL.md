# User Data Model

> **File**: `core/USER_DATA_MODEL.md`  
> **Audience**: Developers and AI assistants working on MHM  
> **Purpose**: Canonical description of `data/users/{user_id}/...` layout, persisted artifacts, and validation expectations  
> **Style**: Contract-style, explicit guarantees only

This document defines the expected on-disk layout for per-user persisted state.

Key implementation references:
- `storage/user_data_registry.py`, `storage/user_data_read.py`, `storage/user_data_write.py` (centralized loader/saver API for top-level user files; section updates live in `storage/user_data_write.py`)
- `storage/user_item_storage.py` (shared helpers for user-scoped subdir JSON: notebook, tasks, future events)
- `core/profile_v2_schemas.py` / `core/profile_v2_io.py` (v2 envelopes for account/preferences/schedules in memory and on disk)
- `storage/user_data_v2_base.py` / `storage/user_data_v2_envelopes.py` (strict v2 primitives and envelopes for versioned JSON files)
- `core/config.py` (root path configuration: `BASE_DATA_DIR`, `USER_INFO_DIR_PATH`)

---

## 0. User data and schedule module map

One line per core module (plus related packages). **Read here first** when you are lost in filenames.

| Module | Read this path when you need... |
|--------|-------------------------------|
| `core/file_operations.py` | Generic JSON load/save, user file path helpers, creating default user files on disk. |
| `storage/user_item_storage.py` | Paths and load/save for user **subdirs** (`notebook/`, `tasks/`) without domain rules. |
| `storage/user_data_registry.py` | Loader table, caches, default load/save for `account`, `preferences`, `context`, `schedules`. |
| `storage/user_data_read.py` | `get_user_data`, cache clearing, ID helpers on the read path. |
| `storage/user_data_write.py` | `save_user_data`, transactions, and **centralised** `update_user_*` helpers (single save pipeline). |
| `storage/user_data_validation.py` | Primitive checks (email, phone, time formats) and rules used by handlers. |
| `core/profile_v2_schemas.py` | **Strict** v2 envelope models for account, preferences, schedules (`categories` wrapper), context, tags, chat interactions. Account/preferences/schedules use this shape in memory and on disk. |
| `core/profile_v2_io.py` | Load/save bridging: account/preferences/schedules stay as envelopes; `schedule_categories()` reads the category map from either envelope or flat input; context/tags/chat still unwrap to inner shapes. |
| `storage/user_data_v2_base.py` | **Strict** shared v2 item layer: `SCHEMA_VERSION`, `BaseItemModel`; re-exports `generate_short_id` from `core.ids` (dependency **leaf**: no `tasks/` or `notebook/` imports). |
| `core/ids.py` | Shared external short-ID helpers: prefixes (`t`/`n`/`l`/`j`/`m`/`d`/`c`), generate/parse/format/display. |
| `storage/user_data_v2_envelopes.py` | **Strict** v2 **envelopes** for check-ins, messages, deliveries, and profile/tags/chat; `validate_v2_document` orchestration. |
| `tasks/task_schemas.py`, `tasks/task_validation.py` | Task v2 disk models and `validate_tasks_v2_document`. |
| `notebook/notebook_schemas.py`, `notebook/notebook_validation.py` | Notebook v2 disk models and `validate_notebook_v2_document`. |
| `core/message_management.py` | User message **categories**, template files, deliveries, archive behaviour. |
| `core/schedule_runtime.py` | **Runtime** schedule periods (active windows, caches, manipulation against live `get_user_data`). |
| `core/schedule_period_normalize.py` | Leaf: default period shapes and wrapping unwrapped category maps (imported by envelopes without user I/O). |
| `core/schedule_document_defaults.py` | Ensures on-disk `schedules.json` categories have default periods; re-exports the leaf helpers. |
| `core/schedule_utilities.py` | Small shared schedule helpers (active period lists) without user I/O. |
| `storage/user_data_operations.py` | **Ops/admin facade**: `UserDataManager` + re-exports for backup, export, index, and summaries (not the hot read/write path). |
| `storage/user_data_user_info.py` | Shared user-info leaf: `get_user_info_for_data_manager`, message file listing, message references. |
| `storage/user_data_backup.py` | Per-user zip backup, structured export, and complete user deletion. |
| `storage/user_data_index.py` | `user_index.json` update/rebuild/search and `build_user_index`. |
| `storage/user_data_summaries.py` | Disk file summaries and analytics summaries. |
| `core/user_management.py` | User **lifecycle**: list users, create user, categories. |
| `storage/user_data_presets.py` | Static preset options (e.g. form dropdowns). |
| `core/tags.py` | Shared tag normalization used by notebook and elsewhere. |
| `core/response_tracking.py` | Check-in and chat interaction persistence and queries. |
| `core/checkin_dynamic_manager.py` | Bundled default check-in **prompt** JSON from `resources/`, not per-user `checkins.json`. |

### 0.0. "Leaf" and validation styles

**Leaf module** (informal graph term): a module near the bottom of the import graph that does **not** pull in heavier neighbours-so other modules can safely import it first. Example: `user_data_v2_base` must stay free of `tasks` and `notebook` imports so `notebook_schemas` and `user_data_v2_envelopes` can share `BaseItemModel` without circular imports.

**Profile account/preferences/schedules:** `get_user_data` / `save_user_data` use the same v2 envelope shape as on disk (`schema_version`, `updated_at`; schedules wrap periods in `categories`). Validate with `core/profile_v2_schemas.py`. Call `schedule_categories(payload)` when you need the flat category map. Call `account_extra(account, key)` for pass-through fields stored under `metadata`. Saves accept either an envelope or a flat category map (`ensure_profile_envelope` / wrap).

**Other versioned documents:** `profile_v2_schemas` + `user_data_v2_base` + `user_data_v2_envelopes` + domain validators remain **strict** for tasks, notebook, check-ins, messages, deliveries, and on-disk context/tags/chat files. Context/tags/chat still unwrap to inner in-memory shapes. Pydantic `extra="forbid"`, canonical timestamps; `validate_v2_document` for tooling and recovery.

**Profile v2 on disk:** Runtime load expects v2 envelopes only. Saves always emit v2 via `core/profile_v2_io.py`.

---

## 1. Root layout

User data is stored under:

- `data/users/{user_id}/...`

Where `{user_id}` is typically a UUID.

Example (typical user directory):

- `data/users/{user_id}/account.json`
- `data/users/{user_id}/preferences.json`
- `data/users/{user_id}/schedules.json`
- `data/users/{user_id}/tags.json`
- `data/users/{user_id}/user_context.json`
- `data/users/{user_id}/chat_interactions.json`
- `data/users/{user_id}/checkins.json`
- `data/users/{user_id}/messages/`
- `data/users/{user_id}/notebook/`
- `data/users/{user_id}/tasks/`

---

## 2. Canonical files and their roles

### 2.0. Top-level JSON files

- `account.json`  
  User identity and feature enablement flags (for example, automated messages, check-ins, task management).  
  Validation: v2 envelope in memory and on disk (`core/profile_v2_schemas.py`).

- `preferences.json`  
  User preferences (presentation, defaults, and other user-tunable settings).  
  Validation: v2 envelope in memory and on disk.  
  **Conversation memory** (root boolean `conversation_memory_enabled`, default `true` for existing accounts): when false, new chat exchanges are not persisted and saved chat history is unavailable to AI context. The signed-in Account page clears existing `chat_interactions.json` rows and website inbox `turns` when the user turns it off. Website inbox `messages` are outbound deliveries and are preserved. Use the authenticated privacy route or centralized storage helpers; never edit the profile file directly.
  **Health personalization** (under `health_personalization`): strict booleans `use_in_messages` and `use_in_chat` default to `true` for existing and new accounts. Each applies at its own message/chat boundary, including fallback replies. Neither enables health sync or overrides `account.features.google_health`; disabled/paused accounts supply no personal health data. Edit with the selected user's **Google Health** panel and **Save Personalization**, or `update_user_preferences()`; use centralized helpers rather than editing files.
  **Natural-language phrase defaults** (optional, under `natural_language_defaults` at the preferences root): `tonight_start_time` (default `18:00`), `after_work_school_time` (default `17:00`, used for both "after work" and "after school"), `time_of_day_defaults` (`morning`, `afternoon`, `evening`, `night`), and `weekend_this_week_means_coming_week` (boolean, default `true` for Sat/Sun "this week" parsing). Shipped defaults live in [`resources/default_natural_language_defaults.json`](../resources/default_natural_language_defaults.json); loaded by `core/natural_language_defaults.py`. Used by task due-date parsing and other phrase interpretation. View or change from Discord (`show phrase settings`, `set tonight to 8pm`) or admin **Phrase Settings** dialog.
  **Message pressure settings** (optional, under `message_pressure_settings`): `quiet_mode_until` is a local full timestamp, `automatic_energy_rules` enables deterministic adaptation from today's check-in energy, and `low_energy_threshold` is an integer from 1 through 4. Missing settings default to quiet mode off, automatic rules on, and threshold 2. The website **Support mode** section owns these controls. Its tomorrow shortcut uses the saved Phrases morning start time in the account timezone. Low-energy recovery holds are derived from saved check-in timestamps for 30 minutes after a low answer today; no extra preference or runtime state is stored. Disabling energy rules bypasses the hold. These support preferences are separate from global and feature-level AI switches, which belong in the desktop admin UI.

- `schedules.json`  
  Schedule periods / time windows and schedule-related persisted configuration.  
  Validation: v2 envelope (`categories` map) in memory and on disk; `core/schedule_period_normalize.py` for period wrapping, `core/schedule_document_defaults.py` for inserting missing category defaults.

- `tags.json`  
  User tag taxonomy (`core/tags.py`). v2 envelope on disk.

- `user_context.json`  
  Persisted contextual/user-profile style data used by messaging/AI and other components.  
  Validation: `storage/user_data_validation.py` for partial updates; strict v2 envelope on disk.

- `chat_interactions.json`  
  Stored chat interaction history (`core/response_tracking.py`). v2 `interactions[]` envelope on disk. Each new row has an `interaction_id` used by revision-checked user edits/deletes; legacy rows receive a deterministic ID only when listed. User edits, deletes, clear, and disablement invalidate initialized user-scoped AI state.

- `checkins.json`  
  Check-in history, responses, and state.

- `email_reply_context.json`  
  Email thread index for two-way mail. Stores recent outbound `Message-ID` values (check-in, task reminder, or general message) and inbound ids that were already answered. It is a channel lookup file, not a profile document.

### 2.1. Messages subtree

- `messages/motivational.json`  
  Category message definitions / templates (category-specific; the file names may vary by category list).

- `messages/word_of_the_day.json`  
  Example of a category-specific message file.

- `messages/sent_messages.json`  
  Tracking for messages sent (used to prevent spam/repeats and to support analytics).  
  **Retention**: Current v2 `deliveries[]` older than **365 days** are archived alongside the sent-history file when scheduled cleanup runs. Archives are included in account exports and removed with the account. Historical archive files may retain their original format; archiving is not immediate deletion.

### 2.2. Notebook subtree

- `notebook/entries.json`  
  Notebook entry storage.

### 2.3. Tasks subtree

- `tasks/tasks.json`

This file is the canonical v2 task collection. Active/completed state lives in each task's `status` and `completion`, not in separate files. Historical v1 files (`tasks/active_tasks.json`, `tasks/completed_tasks.json`, `tasks/task_schedules.json`) were replaced for migrated users and should not be recreated for migrated data. Access via `tasks.task_data_handlers` (which uses `storage.user_item_storage`). To add a new item type (e.g. events), use the same pattern: `ensure_user_subdir`, `load_user_json_file`, `save_user_json_file` from `storage.user_item_storage`, and `is_valid_user_id` from `storage.user_data_validation` (non-empty string, max length 100, alphanumeric plus `_` and `-` only, aligned with command-handler validation).

### 2.4. Health subtree (Google Health integration)

- `health/google_health_auth.json` - OAuth tokens and refresh metadata (**sensitive**; never log token values; optional Fernet encryption via `GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY`, field `tokens_encrypted`).
- `health/daily_summaries.json` - v2 collection of normalized daily raw metrics (sleep, steps, HR/HRV).
- `health/health_signals.json` - v2 collection of derived wellness signals and `message_guidance` tokens.
- `health/sync_state.json` - last sync timestamps, error counts, baseline metadata, `last_scheduled_slot` (per-user timezone slot dedupe), `reconnect_notice_sent` (primary-channel acknowledgement), and `reconnect_notice_website_sent` (independent website copy). Pending auth warnings are retried while auto-paused; both acknowledgement flags reset after successful sync.

Access via `integrations.google_health.data_handlers` (uses `storage.user_item_storage`). Feature flag: `account.json` -> `features.google_health` (`enabled` | `disabled` | `paused`). Delete all local health data with `delete_user_health_data()` in the same module.

### 2.5. Canonical v2 item model

Shared v2 item primitives live in `storage.user_data_v2_base`. Task and notebook/journal
persistence models (`TaskV2Model`, `TaskCollectionV2Model`, `NotebookV2Model`,
`NotebookCollectionV2Model`) live in `tasks.task_schemas` and `notebook.notebook_schemas`.
Check-in, message template, and delivery models remain in `storage.user_data_v2_envelopes`.
`storage.user_data_v2_envelopes.validate_v2_document` validates against Pydantic models with `extra="forbid"`, so
any field that is not part of the v2 schema (including old v1-only keys) is rejected
with a normal validation error-there is no separate v1 key denylist.

Shared v2 item fields:

- `id`: stable internal identifier, usually a UUID string.
- `short_id`: mobile-friendly no-dash identifier derived from `id`, with a kind prefix such as `t`, `n`, `l`, `j`, `m`, `d`, or `c`.
- `kind`: canonical item kind, such as `task`, `note`, `list`, or `journal_entry`.
- `title`, `description`, `category`, `tags`, `status`.
- `source`: object describing best-known origin (`system`, `channel`, `actor`, optional `migration`).
- `linked_item_ids`: list of related canonical item IDs.
- `created_at`, `updated_at`, `archived_at`, `deleted_at`: canonical timestamps from `core.time_utilities`; nullable timestamps use `null` when absent.
- `metadata`: only for still-useful values that cannot be safely mapped to canonical fields.

**Task field semantics (category vs priority)**

The scheduler stores daily and deferred claims in `tasks/reminder_delivery.json`.
Each current claim can include a host-local `scheduled_for` and up to 64 earlier
samples per task and reminder kind. Samples contain only the deadline, result
timestamp and status. New claims drop samples updated more than 15 days ago.
Inactive records are not pruned on read. Account deletion removes the file.

For `kind: "task"` records in `tasks/tasks.json`:

- **`priority`**: urgency/importance only. Allowed values are the `VALID_PRIORITIES` set in `tasks/task_schemas.py` (`low`, `medium`, `high`, `urgent`, `critical`). Runtime validation rejects unknown values (defaulting where appropriate).
- **`category`**: broad semantic domain (examples: `health`, `home`, `family`, `personal`). Free string; avoid storing priority words here. Set `priority` explicitly on new data (older v1 upgrades once mapped priority-like `category` values into `priority` when `priority` was absent).
- **`tags`**: flexible multi-label metadata (`list[str]`).
- **`links`**: optional web links on the task (`list` of `{url, label}`). `url` must be `http://` or `https://` (a leading `www.` is stored as `https://www....`). `label` is an optional short name. Distinct from `linked_item_ids`, which points at other MHM items. Max 10 links per task.
- **`parent_id`**: optional id of the task this step belongs to. Empty for a top-level task. Steps are one level deep, so a task that already has a `parent_id` cannot contain its own steps. Completing or deleting the parent completes or deletes its steps. Restoring the parent can bring those finished steps back when you ask it to; a step cannot be restored while its parent remains completed. Clearing `parent_id` makes the step its own task. A step cannot repeat independently: repeating belongs to the top-level parent.
- **Repeated task families**: recurrence stores an internal `series_id` and `previous_occurrence_id`. Completing a repeating parent creates the next occurrence and copies its steps with descriptions, category, tags, links, reminders, source, linked item IDs, metadata, and remapped sibling dependencies. Uncompleting the prior occurrence removes its immediately generated next family before restoring it. Once that next occurrence has itself been completed, the prior occurrence cannot be restored because the series has progressed.
- Older v2 task files may contain retired blocking fields. MHM ignores them when loading tasks and omits them on the next task save.
- **`reminder_sent`**: true after a task reminder has been handed to delivery. Kept so a snooze can tell that a reminder already went out.
- **`tasks/reminder_delivery.json`** keeps the latest daily and deferred delivery attempts per task. MHM writes an attempt before calling the channel. An unfinished attempt from a previous service process is recorded as unconfirmed and is not resent automatically. Explicit delivery failures remain eligible for retry. The file holds delivery metadata, not message text.
- **`reminder_sent_on`**: user-local `YYYY-MM-DD` of that handoff. Blocks a second reminder for the same task on that date. A later day can send again. A saved `reminder_snooze_until` still allows the snooze reminder to arrive. A missing date does not block delivery.
- **`reminder_snooze_until`**: optional canonical timestamp. When set to a future time, reminder delivery waits until then without changing `due`. Used by Discord **Snooze** (1 hour, tonight or tomorrow morning, next week, or a custom time) and by **Leave me alone** on one-off tasks (until tomorrow morning). Recurring skips also use this field until the next occurrence.
- **`reminder_deferrals`**: the five newest reminder snooze/skip records (`action`, canonical `at`, and optional canonical `until`). This bounded history changes later reminder guidance without retaining an unlimited interaction log.
- **Convention**: avoid copying the same token into `category` and `tags` unless you mean two different roles; this is a modeling convention, not a runtime constraint.

**Short IDs (no dash)**

Persisted `short_id` values use [`core.ids.generate_short_id`](ids.py) (also re-exported from `storage.user_data_v2_base`): prefix + hex fragment, **no hyphen**, default length 6. Shared prefixes: tasks `t...`, notes `n...`, lists `l...`, journal entries `j...`, plus `m`/`d`/`c` for message/delivery/checkin. Notebook entry references accept only `n`/`l`/`j` (and bare hex / UUID / title); a `t...` token is a valid shared short ID but not a notebook entry ref. A fragment or title that matches more than one entry is ambiguous and must not select an arbitrary entry; user-facing callers ask for an exact short ID. User-facing confirmations should use the canonical form; dashed `n-...` / `t-...` display is obsolete.

Canonical v2 files:

- `tasks/tasks.json`: versioned task collection with `tasks[]`. Active/completed state lives in each task's `status` and `completion`, not in separate storage files.
- `notebook/entries.json`: versioned notebook collection with `entries[]` containing `note`, `list`, and `journal_entry` records. Notes and journals use `description` for their main text. Lists preserve list items in `items`. Creates and mutations hold the file lock across the complete read-modify-write transaction, and list creation persists final item completion states in that single transaction.
- `checkins.json`: versioned check-in collection with `checkins[]`. Individual answers live under `responses`, and `questions_asked` records the prompt set used at submission time.
- `messages/<category>.json`: versioned message template collection with `messages[]`, `text`, `active`, and nested `schedule`.
- `messages/sent_messages.json`: versioned delivery collection with `deliveries[]`, distinct from reusable templates.

**Migration tooling:** There is **no** shipped migration or verification CLI under `scripts/` for user data. The tree is v2-native. Recover stale trees from backups or project history; validate in code with `storage.user_data_v2_envelopes.validate_v2_document` (or hand-fix using Section 2.6). Do not expect an in-repo one-click migrator.

### 2.6. Schema validation (v2)

`storage.user_data_v2_envelopes.validate_v2_document` dispatches to domain validators for tasks and notebook files (`tasks.task_validation.validate_tasks_v2_document`, `notebook.notebook_validation.validate_notebook_v2_document`) and runs collection models for check-ins, templates, and deliveries. Unknown or misspelled keys fail validation like any other schema error. For allowed fields and shapes, use Section 2.5 and 2.7.

### 2.7. Runtime contract (v2-native)

On-disk user data and bundled message resources are **v2**. Runtime code treats v2 shapes as canonical: tasks in `tasks/tasks.json`, notebook entries with `description` / `journal_entry`, check-ins in `checkins.json` with `responses` and `submitted_at`, templates with `id`/`text`/`schedule`, and deliveries with `deliveries[]` (`message_template_id`, `sent_text`, `sent_at`, `status`). Check-in **writes** and **reads** require the v2 envelope (`schema_version: 2`, `checkins[]`). Legacy bare arrays or other non-v2 shapes are skipped on read and rejected on append (see logs). There is no in-repo check-in repair helper: restore `checkins.json` from backup or hand-edit JSON to this section's shape, run `validate_v2_document('checkins', data)`, then `core.file_operations.save_json_data`. New users get an empty v2 file from `core.file_operations._create_user_files__checkins_file`. Missing or corrupted `checkins.json` recreated by centralized recovery (`core.error_handling` file-not-found / JSON-decode strategies) uses that same empty v2 envelope, not a bare list. Broader legacy cleanup tracking (unrelated v1 terms, docs, and dev-tools mirrors) remains in `development_docs/devtools/DEPRECATION_INVENTORY.json` and [LEGACY_COMPATIBILITY_GUIDE.md](../development_docs/LEGACY_COMPATIBILITY_GUIDE.md).

---

## 3. Access rules (developer contract)

### 3.0. Code must use centralized handlers

All reads/writes of user data should go through `storage/user_data_registry.py`, `storage/user_data_read.py`, and `storage/user_data_write.py` (and their internal helpers), not ad-hoc `json.load`/`json.dump` in random modules.

Rationale:
- Centralizes validation and normalization
- Centralizes caching behavior
- Centralizes path computation and directory creation
- Makes future migrations possible without hunting down dozens of call sites

### 3.1. Validation and tolerance

Account, preferences, and schedules use **strict v2 envelopes** in memory and on disk (`core/profile_v2_schemas.py`):
- Unknown top-level fields are rejected (`extra="forbid"`). Account overflow keys go into `metadata` on wrap; read them with `account_extra()`.
- Feature flags still coerce bool-like values into `"enabled"` / `"disabled"` (and `"paused"` for google_health).
- Validation issues should be logged and recovered from where possible, rather than crashing.

**Do not** "tighten" schemas in a way that breaks existing real user data unless an explicit migration plan is in place.

---

## 4. Manual editing rules

Default posture: **do not edit user JSON files directly**.

Manual edits are allowed only when:
- You are doing recovery work on your own local data.
- You understand the expected shape for the file (check `core/profile_v2_schemas.py` and the loader code first).
- You make a backup of the user directory before editing.

If manual editing becomes a common need, that is a sign the UI/admin tools need additional repair/maintenance features.

---

## 5. Migration expectations

MHM uses file-based JSON persistence and will evolve over time.

Required expectations for new changes:
- New fields must be backward-compatible where possible.
- Removing/renaming fields must be accompanied by:
  - Tolerant reads for older shapes, and/or
  - A migration step/tool with clear documentation.

If you introduce new persisted files:
- Put them under the existing user root or an appropriate subtree (`messages/`, `tasks/`, `notebook/`).
- Add an entry to this doc describing the new file and its purpose.
- Ensure tests run in isolated test data directories (never write to real user data during tests).

---

## 6. Test isolation

During tests, user data must be redirected into test-controlled directories (for example under `tests/data/` or `tests/data/tmp/`).

If a test touches real `data/users/`, it is a defect.

See:
- [TESTING_GUIDE.md](../tests/TESTING_GUIDE.md)
- `core/config.py` (test-mode redirection controls)

---

## 7. Quick "where is X stored?" map

- Feature enablement -> `account.json`
- User preferences -> `preferences.json`
- Schedules/time windows -> `schedules.json`
- Sent-message tracking -> `messages/sent_messages.json`
- Check-ins -> `checkins.json`
- Tasks -> `tasks/*.json`
- Notebook entries -> `notebook/entries.json`
- Persistent AI/chat history (when `preferences.conversation_memory_enabled` is true) -> `chat_interactions.json`; website inbox `turns` is a duplicate display transcript. Turning memory off clears both active copies but cannot retract provider-delivered messages or copies already held in backups.
## 8. Backup scope expectations

Backups are expected to include the full per-user directory tree under `data/users/{user_id}/`, including:

- All top-level JSON files
- All category message files under `messages/`
- Notebook and task subtrees

No guarantees are made about backup *frequency* or *retention* here; those are controlled by configuration and operational tooling.

This section defines **scope only**, not scheduling or retention behavior.

---

## 9. AI access expectations

AI-related components are expected to:

- Read user data via `storage/user_data_read.py` and related storage user data modules
- Write only to files defined in this model
- Avoid creating ad-hoc files outside documented subtrees

AI components must not assume exclusive access to user files and must tolerate concurrent updates.

---

## 10. SMS account enrollment

`BASE_DATA_DIR/sms_state.sqlite3` stores phone-to-account enrollment, verification
and consent timestamps, hashed expiring connection challenges, opt-outs, receipts,
and prompt references through `storage/sms_state.py`. One phone maps to one account
and one account maps to one phone. The account document retains its canonical
`phone`; every send rechecks that it matches the enrollment and that the account
has an active paid `phone` subscription plan. The account also stores `stripe_price_id` from the reconciled subscription; `subscription_plan` is empty, `discord`, or `phone`. The reconciled `billing_livemode` flag must also be true for live SMS access. Disconnecting removes the enrollment and its prompt
contexts but retains opt-out and delivery history. Expired challenges are removed
when a new challenge is issued. Raw connection secrets and message bodies are not
stored in the SMS database. Back up the database with application data.

## 11. WhatsApp contact and runtime state

`account.whatsapp_phone` is a separate verified WhatsApp contact; `account.phone` remains the SMS contact. `subscription_plan=whatsapp` identifies the separate $20 CAD/month plan, and preferences use `channel.type=whatsapp`. The v2 schema and load/save bridge preserve these fields. `storage.whatsapp_state.WhatsAppState` owns independent consent, receipts, opt-outs, session windows, and pending text in `whatsapp_state.sqlite3`. Pending bodies are user data; protect and back up this database with application data. See [WHATSAPP_GUIDE.md](../communication/communication_channels/whatsapp/WHATSAPP_GUIDE.md).


Account exports include attributed phone records and archived sent history. Account deletion revokes phone enrollments and removes attributed records, pending bodies and number associations; unlinked inbound IDs and pseudonymous STOP suppression digests remain. Terminal outgoing records and completed inbound attribution expire after 90 days; unresolved records remain for recovery. Pending WhatsApp bodies expire after 24 hours. See [messaging data controls spec](../specs/messaging-quiet-hours-and-data-controls.md).

Phone-store lifecycle coordination lives in `storage/phone_state_lifecycle.py`, which imports both adapters. The SMS base store does not import its WhatsApp subclass.

Both phone stores also own `delivery_attempts`: random attempt ID, account ID,
submission state, provider ID if returned, and canonical created/updated times.
This table contains no body, phone number, token, or credential. A row is committed
before a provider call, so interrupted or unconfirmed submission remains visible
after restart. The table is included in account export/deletion. Accepted/rejected
attempts expire after 90 days; submitting/unconfirmed records remain for review.
