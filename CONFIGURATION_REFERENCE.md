# Configuration Reference

> **File**: `CONFIGURATION_REFERENCE.md`  
> **Audience**: Developers and AI assistants working on MHM  
> **Purpose**: Canonical reference for `.env` / `core/config.py` settings, what they do, and common failure modes  
> **Style**: Reference-oriented, explicit, non-marketing

This is the single canonical description of configuration for MHM.

- Source of truth for available settings: `.env.example`
- Loader/normalization/validation: `core/config.py`
- If information elsewhere conflicts with this doc, fix the other doc(s) to point here.

---

## 1. How configuration is loaded

1. `core/config.py` loads environment variables via `python-dotenv` (`load_dotenv(...)`) and normalizes certain values (notably path-like variables).  
2. Settings are then read by the application and used to compute paths, logging behavior, channel credentials, and AI behavior.  
3. During tests, configuration is expected to redirect user/data paths to test-safe locations (see `MHM_TESTING` and related settings).

**Validation:** If you suspect config issues, prefer running configuration validation (where supported) instead of debugging "weird behavior" downstream.

---

## 2. Core paths and data roots

These variables control where MHM reads/writes local state.

- `BASE_DATA_DIR`  
  **Used for**: the base directory for `data/` storage (user directories, state, etc.).  
  **Breaks if wrong**: user data can't be found, schedules/messages appear "missing," or new data is created in an unexpected location.

- `USER_INFO_DIR_PATH`  
  **Used for**: the root folder where user directories live (for example `data/users`).  
  **Breaks if wrong**: users cannot be loaded; account creation may write to a different tree.

- `DEFAULT_MESSAGES_DIR_PATH`  
  **Used for**: location for default message templates.  
  **Breaks if wrong**: categories may appear empty or message initialization may fail.

### 2.1. Profile JSON v2

Profile files (`account.json`, `preferences.json`, `schedules.json`, `user_context.json`, `tags.json`, `chat_interactions.json`) are always `schema_version: 2` envelopes via `core/profile_v2_io.py`. Runtime load expects v2 on disk. See [USER_DATA_MODEL.md](core/USER_DATA_MODEL.md#0-user-data-and-schedule-module-map), section 0. "User data and schedule module map"

**Natural-language phrase defaults** (optional): set `preferences.natural_language_defaults` to tune how phrases like `tonight`, `after work`, and `tomorrow morning` map to times. Fields: `tonight_start_time`, `after_work_school_time`, `time_of_day_defaults` (object), `weekend_this_week_means_coming_week` (boolean). Shipped defaults: [`resources/default_natural_language_defaults.json`](resources/default_natural_language_defaults.json). Discord: `show phrase settings`, `set tonight to 8pm`, etc. Admin UI: **Phrase Settings** button (not under Task Management). See [USER_DATA_MODEL.md](core/USER_DATA_MODEL.md#20-top-level-json-files), section 2.0. "Top-level JSON files"

**Deterministic message pressure** (optional): `preferences.message_pressure_settings` stores `quiet_mode_until` (canonical local timestamp or null), `automatic_energy_rules` (boolean), and `low_energy_threshold` (1-4). Missing values preserve the shipped defaults: quiet mode off, automatic energy rules on, threshold 2. These are user settings, not environment variables or AI prompt controls. See [USER_DATA_MODEL.md](core/USER_DATA_MODEL.md#20-top-level-json-files), section 2.0. "Top-level JSON files"

---

## 3. Logging

MHM supports global logging settings and per-component log files.

### 3.1. General logging

- `LOG_LEVEL`  
  Controls the base logging verbosity (common values: `DEBUG`, `INFO`, `WARNING`, `ERROR`).

- `LOGS_DIR`, `LOG_BACKUP_DIR`, `LOG_ARCHIVE_DIR`  
  Base locations for logs, backups, and archives.

- `LOG_FILE_PATH`  
  Default main log output path.

- `LOG_MAX_BYTES`, `LOG_BACKUP_COUNT`, `LOG_COMPRESS_BACKUPS`, `DISABLE_LOG_ROTATION`  
  Rotation controls.

- `TEST_VERBOSE_LOGS`  
  Extra verbosity for tests.

### 3.2. Per-component log files

Each of these controls where a specific component writes logs:

- `LOG_MAIN_FILE`
- `LOG_DISCORD_FILE`
- `LOG_AI_FILE`
- `LOG_USER_ACTIVITY_FILE`
- `LOG_ERRORS_FILE`
- `LOG_COMMUNICATION_MANAGER_FILE`
- `LOG_EMAIL_FILE`
- `LOG_TELEGRAM_FILE`
- `LOG_UI_FILE`
- `LOG_FILE_OPS_FILE`
- `LOG_SCHEDULER_FILE`

**Breaks if wrong:** you may think "nothing is happening" because logs are going somewhere unexpected; or log file creation fails due to missing directories / permissions.

---

### 3.3. SMS pilot configuration

WhatsApp uses the direct Meta Cloud API and its own $20 CAD/month plan. Set `WHATSAPP_ENABLED` (default false), `WHATSAPP_ACCESS_TOKEN`, `WHATSAPP_APP_SECRET`, `WHATSAPP_VERIFY_TOKEN`, `WHATSAPP_BUSINESS_ACCOUNT_ID`, `WHATSAPP_PHONE_NUMBER_ID`, and international `WHATSAPP_PHONE_NUMBER`. `WHATSAPP_API_VERSION` defaults to `v27.0`; `WHATSAPP_WEBHOOK_PORT` defaults to 8083. Publish GET/POST `/whatsapp/webhook` through HTTPS. Outside the 24-hour reply window, `WHATSAPP_NOTIFICATION_TEMPLATE` and `WHATSAPP_TEMPLATE_LANGUAGE` (default `en_US`) select an approved parameterless notification; the user replies OPEN to receive saved text. `STRIPE_WHATSAPP_PRICE_ID` selects its separate recurring CAD price. Restart after configuration changes. See [WHATSAPP_GUIDE.md](communication/communication_channels/whatsapp/WHATSAPP_GUIDE.md).

SMS is configured separately with `SMS_SIMULATION_ENABLED` or `SMS_TWILIO_ENABLED` (both default false; enable only one). Live SMS requires `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_PHONE_NUMBER`, `SMS_PUBLIC_BASE_URL` (HTTPS origin only), and `SMS_WEBHOOK_PORT` (default 8082). Set `SMS_OWNER_USER_ID` locally to one internal account ID to allow SMS for the active comped owner. Leave blank to disable. Restart after changes. Per-account verified phone enrollment and consent replace the retired global pilot settings. Except for the optional pilot owner, only active paid Discord + SMS subscriptions ($20 CAD/month) can use SMS; trial accounts use Discord only. See [SMS_GUIDE.md](communication/communication_channels/sms/SMS_GUIDE.md) for connection, callbacks, and recovery. Restart after configuration changes.

## 4. Email configuration

Email supports outbound messages through SMTP and inbound text replies through IMAP while the service is running. Replies from a registered email address use the shared interaction handlers; task/check-in threading preserves the matching context.

- `EMAIL_SMTP_USERNAME`
- `EMAIL_SMTP_PASSWORD`
- `EMAIL_SMTP_SERVER`
- `EMAIL_SMTP_PORT`
- `EMAIL_IMAP_SERVER`
- `EMAIL_IMAP_PORT`

**Breaks if wrong:** SMTP failures prevent delivery; IMAP failures prevent incoming replies from being processed. Errors appear in the configured email and error logs.

The browser account gateway also uses these SMTP credentials for verification
codes, with SMTP over TLS on port 465, matching the current email adapter.
Password login uses salted scrypt hashes in each canonical account document;
emailed codes remain available for initial verification and fallback access.
`WEB_PUBLIC_ORIGIN` defaults to `http://localhost:8080`; set it to the exact
website HTTPS origin in production. `WEB_PROXY_SECRET` must contain at least 32
random characters in production and match the Cloudflare Worker's
`MHM_API_SECRET` secret. The Worker's `MHM_API_ORIGIN` variable points to the
gateway's HTTPS origin. Misconfiguration prevents browser login; it does not
change existing app accounts. See [website/WEBSITE_GUIDE.md](website/WEBSITE_GUIDE.md).

`WEB_GATEWAY_ENABLED` defaults to `true`: the background service starts its website
gateway and stops it on shutdown. `python run_headless_service.py start` starts bots,
scheduler, and gateway together without a UI or persistent terminal. Set this to
`false` only when running a separate standalone gateway. `WEB_GATEWAY_HOST` defaults to `127.0.0.1` and
`WEB_GATEWAY_PORT` to `8080`; match `WEB_PUBLIC_ORIGIN` to the browser origin when
changing the port. An occupied port is logged and leaves the bots and scheduler
running; stop the other gateway and restart the MHM service. The alternative
`web` command runs only the gateway in the foreground. Use one gateway process
for browser sessions.

Optional social login credentials are `GOOGLE_OAUTH_CLIENT_ID`,
`GOOGLE_OAUTH_CLIENT_SECRET`, `GOOGLE_OAUTH_REDIRECT_URI`, and the corresponding
`FACEBOOK_OAUTH_*` values. Blank redirect URIs default to
`${WEB_PUBLIC_ORIGIN}/api/auth/oauth/<provider>/callback`.

Stripe billing uses `STRIPE_SECRET_KEY`, `STRIPE_DISCORD_PRICE_ID` ($10 CAD/month),
`STRIPE_PHONE_PRICE_ID` ($20 CAD/month, Discord + SMS),
`STRIPE_PORTAL_CONFIGURATION_ID`, and `STRIPE_WEBHOOK_SECRET`.
`BILLING_PLANS` in `core/config.py` owns the public CAD catalog amounts and names.
Use separate Stripe Products for the two monthly prices so the dedicated customer
portal supports switching. Configure prorated upgrades and period-end downgrades.
Both the subscription status and reconciled price tier control SMS access;
checkout metadata alone never grants a tier. Test-mode subscriptions cannot unlock real SMS, and public test-mode Checkout/Portal actions are disabled. The retired `STRIPE_PRICE_ID` is no
longer read. Test and live Stripe objects must be configured together in the same
mode. Restart MHM after changing these values.

The secret key, Price, and webhook signing secret must all belong to the same
Stripe mode. Test-mode values cannot be mixed with live-mode values. Restart the
running MHM service after changing any Stripe value; the gateway reads them at
process startup. Use the cutover and rollback checklist in
[website/WEBSITE_GUIDE.md](website/WEBSITE_GUIDE.md#21-live-mode-cutover-and-rollback).

---

## 5. Channel credentials

### 5.1. Telegram (legacy/mostly removed)

- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

If Telegram is being removed, these should remain unused/ignored in code.

### 5.2. Discord (primary channel)

- `DISCORD_BOT_TOKEN`
- `DISCORD_CLIENT_SECRET` - Discord application's OAuth2 client secret; keep this on the gateway host and never expose it to browser code.
- `DISCORD_OAUTH_REDIRECT_URI` - exact Discord OAuth2 callback URL. Defaults to `${WEB_PUBLIC_ORIGIN}/api/auth/discord/callback` when blank.
- `DISCORD_PUBLIC_KEY` - ed25519 key checked by the webhook HTTP server; missing keys skip verification in development. Keep it configured for exposed webhooks.
- `DISCORD_AUTO_NGROK` - default in code is `false`; when `true`, the bot spawns ngrok for the webhook port (requires ngrok v3+ authtoken on the machine or the child exits immediately).
- `DISCORD_WEBHOOK_PORT`

**Breaks if wrong:** Discord bot fails to start, slash command verification fails, webhook cannot bind, or messages do not send.

---

## 6. OpenAI and AI behavior

These settings control the optional hosted AI integration.

### 6.1. OpenAI connection

- `OPENAI_BASE_URL` - defaults to `https://api.openai.com/v1`; HTTPS required.
- `OPENAI_MODEL` - defaults to `gpt-5.4-mini`; change in local `.env` if needed.
- `OPENAI_API_KEY` - server-side API key. A value present in the project `.env` takes precedence over the inherited process environment; an explicitly blank local value disables the inherited key. Without a local key setting, deployment environment credentials are used. Missing keys produce a warning and deterministic fallbacks.
- `AI_CONTEXT_TOKENS` - bounded application prompt budget, default 16384, minimum 1024.

Requests use the Responses API with `store=false` and bounded output. Readiness checks query model access without generating text. Local server startup and model loading are no longer needed. The old `LM_STUDIO_*` settings are ignored. Restart the desktop app and service after changing model credentials.

API billing is separate from ChatGPT subscriptions; manage spending through OpenAI. See [OpenAI text-generation documentation](https://developers.openai.com/api/docs/guides/text).

**Breaks if wrong:** AI calls fail or fall back (depending on implementation); the rest of MHM should continue functioning without AI.

### 6.2. Optional AI usage controls

- `AI_USAGE_MODE` - `automatic` (default) permits configured model features; `manual` permits only an explicit task-breakdown request (Discord **Break down with AI** or the deterministic simplify-task command), with no automatic calls; `off` prevents model requests while deterministic commands, reminders, and fallbacks continue. Model connection settings are not required when this is `off`.
- `AI_DISABLED_FEATURES` - optional comma-separated list of model-backed features to disable. Supported names are `conversation`, `command_interpretation`, `personalized_messages`, `action_planning`, `response_enhancement`, `task_breakdown`, and `task_effort`.

Desktop administrators can use **Admin > AI Controls** to save a global switch and feature switches for the whole installation. These controls are not user preferences and do not appear on the website. Saved desktop overrides take precedence over these environment defaults. Select **Use environment defaults** and save to return to the environment policy.

The shared `ai_usage_settings.json` configuration file lives under `BASE_DATA_DIR`. Its schema version is 1, with `use_environment` and, for an override, `mode` plus a `disabled_features` list. Writes are atomic. New policy decisions in the desktop and service read the saved values without a restart; requests already in progress can finish. Missing files use environment defaults. Unreadable or invalid saved overrides disable AI and fail configuration validation until repaired through the admin dialog.

Disabled features do not use cached AI responses. Unknown feature names in environment defaults produce a configuration warning. MHM does not duplicate provider billing limits, budgets, or price tracking.

**Breaks if wrong:** when environment defaults are active, an invalid `AI_USAGE_MODE` fails validation and runtime policy fails closed. Misspelled environment feature names are ignored after producing a warning; invalid names in saved desktop overrides fail closed.

### 6.3. Prompt and timeouts

- `AI_SYSTEM_PROMPT_PATH`
- `AI_USE_CUSTOM_PROMPT`

Timeout controls:
- `AI_TIMEOUT_SECONDS`
- `AI_CONNECTION_TEST_TIMEOUT`
- `AI_API_CALL_TIMEOUT`
- `AI_COMMAND_PARSING_TIMEOUT`
- `AI_PERSONALIZED_MESSAGE_TIMEOUT`
- `AI_CONTEXTUAL_RESPONSE_TIMEOUT`
- `AI_QUICK_RESPONSE_TIMEOUT`

Response size/shape controls:
- `AI_MAX_RESPONSE_LENGTH`
- `AI_MAX_RESPONSE_WORDS`
- `AI_MAX_RESPONSE_TOKENS`
- `AI_MIN_RESPONSE_LENGTH`

Sampling controls:
- `AI_CHAT_TEMPERATURE`
- `AI_COMMAND_TEMPERATURE`
- `AI_CLARIFICATION_TEMPERATURE`

Action planner (on by default):
- `AI_ACTION_PLANNER_ENABLED` - when `true` (default), low-confidence messages use the product-AI action planner instead of plain contextual chat; set `false` to skip planner fallback
- `AI_ACTION_PLAN_MIN_CONFIDENCE` - minimum planner confidence before executing an action (otherwise asks for clarification)

**Breaks if wrong:** long stalls / timeouts, truncated responses, inconsistent parsing behavior, or overly-random command interpretation.

---

## 7. Caching and scheduler

- `CONTEXT_CACHE_TTL`
- `CONTEXT_CACHE_MAX_SIZE`
- `SCHEDULER_INTERVAL`
- `AUTO_CREATE_USER_DIRS`

**Breaks if wrong:** excessive API calls, stale context, delayed scheduling, or missing user directory creation.

### 7.1. Google Health (read-only wellness integration)

For Google Cloud setup, connection/reconnection, personalization controls, and troubleshooting, use [GOOGLE_HEALTH_GUIDE.md](integrations/google_health/GOOGLE_HEALTH_GUIDE.md). This section remains the canonical configuration reference.

- `GOOGLE_HEALTH_ENABLED` - master switch (default `false`)
- `GOOGLE_HEALTH_CLIENT_ID` / `GOOGLE_HEALTH_CLIENT_SECRET`
- `GOOGLE_HEALTH_REDIRECT_URI` - local OAuth callback (default `http://127.0.0.1:8765/oauth/google-health/callback`)
- `GOOGLE_HEALTH_SCOPES` - comma-separated scope suffixes or full URLs
- `GOOGLE_HEALTH_SYNC_TIMES` - local wall-clock sync slots per user (default `06:30,18:00`; uses `account.timezone`; polled every 30 minutes)
- `GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES` - refresh before expiry (default `10`)
- `GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY` - optional Fernet key; encrypts OAuth tokens in `google_health_auth.json` when set (generate via `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`)
- `GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS` - idempotent re-fetch window (default `3`)
- `GOOGLE_HEALTH_BASELINE_WINDOW_DAYS` - prior calendar-day baseline window (default `28`, valid range `7`-`90`); excludes the target day and future dates. Sleep duration and steps each require seven prior days with that measurement. Sparse history is not extended past this window. Fewer than 7 valid baseline days gives low confidence and no personalization guidance; 7-13 gives medium and 14 or more high confidence.
- `GOOGLE_HEALTH_SYNC_FAILURE_PAUSE_THRESHOLD` - auto-pause after N failures (default `5`)
- `LOG_GOOGLE_HEALTH_FILE` - component log path

See [GOOGLE_HEALTH_GUIDE.md](integrations/google_health/GOOGLE_HEALTH_GUIDE.md).

**Breaks if wrong:** sync never runs, OAuth connect fails, or tokens cannot refresh (user must reconnect once).

---

## 8. Categories

- `CATEGORIES`

Defines the enabled categories list (comma-separated).  
Standard categories (`motivational`, `health`, `quotes_to_ponder`, `word_of_the_day`, `fun_facts`) use pre-written message libraries under `data/users/{user_id}/messages/`.  
`personalized_checkin`, `personalized_google_health`, and `personalized_profile` are AI-generated at send time from their named source and do not use message library files.
**Breaks if wrong:** categories vanish, message loading does not match expectations, or UI lists are incomplete.

---

## 9. Backups and developer diagnostics

- `BACKUP_ENCRYPTION_KEY` - required for creating encrypted MHM backups and for live restores (which first create an encrypted safety backup). Generate a Fernet key with `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`. Store it in the deployment secret store and keep an independent recovery copy in a password manager. Do not reuse the Google Health token key. Keep the key stable while backups need to remain restorable; key rotation requires re-encrypting retained artifacts or retaining access to the prior key. Losing the key makes encrypted backups unrecoverable.
- `BACKUP_RETENTION_DAYS`
- `FILE_AUDIT_ENABLED`
- `FILE_AUDIT_DIRS`
- `FILE_AUDIT_POLL_INTERVAL`
- `FILE_AUDIT_IGNORE_DIRS`
- `FILE_AUDIT_STACK`

**Breaks if wrong:** backup creation and restoration fail closed if the key is missing or invalid; backups are not retained as expected; or file auditing becomes noisy or misses important directories.

---

## 10. Testing settings

- `MHM_TESTING`

This flag is used to indicate test mode. In test mode, the project is expected to:
- Redirect user/data writes to test directories
- Avoid touching real OS scheduler resources
- Keep logs and artifacts under `tests/`

**Breaks if wrong:** tests may touch real data, create real artifacts, or fail unpredictably due to path mismatches.

---

## 11. Updating configuration docs

- When adding a new setting:
  - Add it to `.env.example` with a clear comment header.
  - Add it to this doc with "used for" and "breaks if wrong" notes.
  - Remove any duplicate explanation elsewhere and replace with a link to this doc.


---

## 12. Context cache behavior (canonical semantics)

The context cache controls reuse of recently computed AI context to reduce recomputation and external API calls.

- `CONTEXT_CACHE_TTL`  
  **Used for**: maximum time (in seconds) a cached context entry remains valid.  
  **Behavior**:
  - Cached entries older than this value are treated as expired and recomputed.
  - Expiration is time-based only; cache entries are not refreshed automatically.
  **Breaks if wrong**:
  - Too high: stale context may be reused longer than intended.
  - Too low: excessive recomputation and AI calls.

- `CONTEXT_CACHE_MAX_SIZE`  
  **Used for**: upper bound on the number of cached context entries.  
  **Behavior**:
  - ContextCache evicts the least recently accessed entry at capacity and clears expired entries on writes; explicit `clear_expired()` also releases idle entries. Response-cache writes remove expired replies before capacity eviction.
  - In-memory chat sessions separately retain up to 100 users, 20 exchanges each, and expire after one hour of inactivity. Expiry is checked on the next session read/write or explicit sweep; saved chat interactions remain available through the normal context loader.
  **Breaks if wrong**:
  - Too low: cache provides little benefit.
  - Too high: unnecessary memory growth.

This cache is an optimization only. Correctness must not depend on cached context.

---

## 13. Scheduler timing semantics

- `SCHEDULER_INTERVAL`  
  **Used for**: base interval (in seconds) at which the scheduler loop wakes and evaluates pending work.  
  **Behavior**:
  - This value controls *polling frequency*, not execution guarantees.
  - Scheduled actions may run later than their nominal time depending on load.
  **Breaks if wrong**:
  - Too low: unnecessary CPU wakeups.
  - Too high: delayed message delivery or task execution.


Phone data retention is centralized in `core/config.py`: `PHONE_DELIVERY_RETENTION_DAYS=90` expires terminal outgoing details and completed inbound account attribution; `WHATSAPP_PENDING_RETENTION_HOURS=24` expires pending bodies before retrieval/export and during activity/maintenance. These are code constants, not environment settings. Unlinked inbound IDs and STOP suppression survive retention. Phrases `time_of_day_defaults.night` and `.morning` interpret time phrases and do not automatically pause user-configured delivery schedules.
