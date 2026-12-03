# Changelog Brief
> **File**: `development_docs/CHANGELOG_BRIEF.md`
> **Audience**: Developers and AI collaborators
> **Purpose**: Lightweight summary of recent changes
> **Style**: Concise, essential-only, scannable
> **See [CHANGELOG_DETAIL.md](CHANGELOG_DETAIL.md) for the full history**

## Overview

This file is a lightweight summary of recent changes for all contributors. It provides essential context without overwhelming detail. For the complete historical record, see [CHANGELOG_DETAIL.md](CHANGELOG_DETAIL.md).

## How to Update This File
1. Add a new entry at the top summarising the change in 1-3 bullets.
2. Keep the title short: "YYYY-MM-DD - Brief Title **COMPLETED**".
3. Reference affected areas only when essential for decision-making.
4. Move older entries to [CHANGELOG_BRIEF_ARCHIVE.md](changelog_history/CHANGELOG_BRIEF_ARCHIVE.md) to stay within 10 total.
Template:
```markdown
### YYYY-MM-DD - Brief Title **COMPLETED**
- Key accomplishment in one sentence
- Extra critical detail if needed
- User impact or follow-up note
```
Guidelines:
- Keep entries concise
- Focus on what was accomplished and why it matters
- Limit entries to 1 per chat session; update the existing session entry as work progresses.
- Maintain chronological order (most recent first)
- REMOVE OLDER ENTRIES when adding new ones to keep context short
- Target 10 recent entries maximum for optimal AI context window usage

## Recent Changes (Most Recent First)

### 2026-12-03 - Encrypted backups and M1 owner closure **COMPLETED**

- Confirmed the local backup key is configured and recorded isolated full-backup restore and per-user encrypted ZIP integrity drills. Fixed Windows encrypted-artifact publishing and made pre-restore safety backup names unique. Corrected backup tests for encrypted artifacts and fixed config-file inclusion in encrypted full backups; 10 focused serial cases and 5 parallel cases passed. The owner closed M1 with explicit acceptance of unverified key recovery, historical plaintext-backup handling, remaining manual isolation/service-recovery checks, and owner/privacy review; these are not recorded as passing checks. M2 live gates remain open.

### 2026-12-02 - M1 hardening and M2 Discord rehearsal **COMPLETED**

- Added user controls for persistent conversation history, serialized conversation/deletion work, Fernet-encrypted full and per-user backups with a dedicated key, completed the error-handling and dependency audit fixes, and integrated M2's checklist into the existing roadmap. Key setup/recovery, the encrypted restore drill, historical plaintext backup handling, and remaining manual evidence stay open.
- Repaired Discord onboarding so welcome paths include account setup controls, all three account features default to enabled, and enabled check-ins use default questions. The owner completed and verified a saved check-in in the isolated Discord trial; duplicate-interaction routing and first-use check-in history handling were also corrected.
- The owner reports the full audit now passes. The five reported Tier 3 Discord welcome failures were resolved; 64 focused tests passed. Owner-run rehearsal is partial M2 evidence and does not close the unaided-participant, provider, budget, support, pause, or recovery gates.
- Validated all 13 fallback-help examples and fixed routing collisions for check-in history, profile updates, and schedule status; profile updates now preserve entered casing. The focused help-discovery tests pass.
- Fixed the five Discord help-topic buttons to open matching, rule-routed category guidance, including new dedicated schedule and analytics help.

### 2026-11-30 - Visual website check-ins **COMPLETED**

- Added visual scale and yes/no cards; all remaining check-in questions now appear on one page with editable choices, blank-answer skipping, and one validated submission. Response cards now use about 25% less height and desktop width; click a selected card again to deselect it instead of using Clear / skip. Audit follow-up categorizes validation errors, fixes response typing, and refreshes the function registry. Fixed the missing public Worker route for full-page check-ins.

### 2026-11-25 - Multi-user privacy and delivery foundations **COMPLETED**

- Hardened AI cache and context ownership, removed private previews from diagnostics, and cleared user-scoped AI runtime state after website deletion. All 213 regression tests and targeted style/type checks passed. Recovered the roadmap into the project; the wider multi-user roadmap remains active.
- Added M2 phone connection recovery, durable uncertain-submission records, and account-scoped STOP/review status. Validation passed: 279 broader checks, 88 focused phone checks, 58 browser checks, style/type checks and doc-sync. Live pilot and provider-budget evidence remain release gates in the roadmap.
- Resolved audit follow-ups: regenerated registry entries, typed submission-data errors, and normalized roadmap formatting/links. All 16 focused checks and targeted style/type checks pass; fresh registry/error-handling/doc-sync checks are clean.

### 2026-11-25 - Repair nightly cache probe policy failure **COMPLETED**

- Removed unnecessary success output from the standalone cache probe while preserving its behavioral assertions. All eight focused cache and no-print policy tests pass; doc-sync passes.

### 2026-11-24 - Restore audit test suite caching **COMPLETED**

- Fixed standalone cache imports and made cache disabling/failures visible; seven focused regressions pass.

### 2026-11-24 - Messaging pilot policy and data controls **COMPLETED**
- Recorded the Canada/US adult pilot decisions, preserved user-defined schedules without automatic overnight suppression, removed automatic channel switching on disconnection, and extended phone export/deletion and retention controls.
- Moved shared phone-store lifecycle coordination out of the SMS base to remove the SMS/WhatsApp circular import.

### 2026-11-24 - Repair nightly test classification **COMPLETED**
- Added the missing behavior and communication markers to the standalone help regression test that failed the nightly suite's category policy guard.

### 2026-11-23 - Correct social signup account selection **COMPLETED**
- Prevented Google/Facebook signup and login from linking to an unrelated signed-in browser account; Connect now requires explicit intent and a live session.
- Passed 129 account-service, website-page, and browser/proxy checks, published the website, restarted the gateway, and verified live signup/Connect responses. Any previously incorrect saved link still needs identification.

### 2026-11-23 - Clearer website delivery choices **COMPLETED**
- Corrected the Tier 3 website test that still expected the old free-trial wording.
- Made Messages manage categories and delivery as well as editable default and custom messages, preserving libraries when paused.
- Kept the Home chat welcome after replies and moved the full command list out of basic help into the existing commands request.
- Simplified signup copy and delivery cards, labeled the phone plan SMS, and gated phone enrollment on paid access.
- Added a profile-completion reminder under personalized messages, Email trial wording and made setup progress show feature details only from Features onward, with no Free trial step for SMS/WhatsApp.


### 2026-11-23 - Resume interrupted account signup **COMPLETED**
- Corrected two Tier 3 test failures and the changelog guide link; both affected Python files pass (82 tests).
- Moved channel connection and paid signup to a subsequent Connect step; phone fields accept drafts and validate/normalize international numbers.
- First-run delivery now uses responsive option cards, highlights Discord as recommended, and clarifies trial pricing and included Email/Discord.
- Retrying account creation now emails a sign-in code for an existing active account, preserving its password and setup progress.

### 2026-11-23 - Setup delivery and paid phone enrollment **COMPLETED**
- Audit follow-up corrected the outdated website assertion and five billing-test type findings; all 44 affected tests passed and full-project Pyright is clean.
- Fixed setup delivery layout, conditional connection controls, recovery errors, and paid phone checkout returning to verification.
