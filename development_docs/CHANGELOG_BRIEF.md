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

### 2026-12-25 - Repair nightly health guidance tests **COMPLETED**

- Fixed seven failing tests and added coverage for missing activity data from the previous day.

### 2026-12-24 - WhatsApp activation deferred

- Recorded the failed Meta test delivery (131031), business verification requirement and steps to resume.

### 2026-12-24 - M3 roadmap reconciliation **COMPLETED**

- Aligned the M3 invitation review with ordinary accounts, participant feedback and existing records.

### 2026-12-23 - Personal sleep and activity comparisons

- Personal sleep and step comparisons start after seven recorded days and grow to four weeks. Messages use completed days for activity.

### 2026-12-21 - Simplify invitation testing

- M3 uses regular accounts, feedback and existing service records. Removed pilot-only tooling and the proposed quiet-hours requirement.

### 2026-12-20 - M2 provider controls and recovery review

- Verified emergency controls for Twilio, OpenAI, Gmail and Discord without interrupting service.
- Reviewed M2 recovery and owner channel evidence. Unaided Discord onboarding and participant SMS verification remain open.
- Condensed completed roadmap sections and kept all scripts local.

### 2026-12-19 - M2 delivery, recovery and SMS reconciliation

- Corrected unsigned probe logging, aligned live Stripe portal settings except upgrade invoicing, verified a late sandbox payment left SMS blocked and verified one owner SMS arrived after simulated acknowledgement loss.

- Verified Stripe sandbox portal downgrade, cancellation and duplicate payment handling. Added a read-only SMS pause summary and a timeout recovery test.

- Added webhook mode checks and delayed payment tests. Isolated Stripe test traffic from production and verified signed delivery, downgrade at renewal, cancellation and automatic receiver shutdown.
- Added a read-only SMS review command (`python -m storage.sms_state`). Both December sends matched their receipts. The follow-up Twilio review identified the November delivery missing from local records. The live global pause remains open.
- Verified desktop recovery, Discord and SMS replies, provider activity during shutdown, and expired-code rejection and replacement login on the live website. Documented emergency provider controls.

### 2026-12-18 - M2 release review, support email and owner SMS

- Added optional SMS access for one configured active complimentary owner. Enrollment, STOP and pause checks still apply.

- Recorded the owner's two-way email test and added contact details to the pilot invitation and website source. Verified the live notice and closed the participant support gate.

- Rechecked all six live gates. Four remain open after owner acceptance of spending controls. Fixed late Stripe events overwriting newer subscriptions or cancellations. Verified OpenAI enforcement and Twilio balance alerts. Added a US$10 monthly Twilio spending alert. All 163 focused tests passed. Verified live SMS pause and resume. Only the fresh command received a reply.

### 2026-12-17 - Desktop pilot monitoring, recovery and audit fixes **COMPLETED**

- Added two-week activity and reminder timing, SMS history and controls, backup inventory and a pilot scorecard to System Health.
- Rehearsed two offline service cycles on restored data and tested SMS recovery and phone reassignment. Clarified Discord setup and prevented SMS refresh from applying consent to another phone.
- Fixed same-second backup collisions, updated the naming test and categorized pilot data errors. SMS recovery now uses fixed SQL statements and validates recovery images before writing. Live M2 gates remain open.

### 2026-12-16 - M2 pilot decisions, SMS recovery and audit cleanup **COMPLETED**

- Confirmed Discord and SMS for the private pilot. Recruitment and live provider checks remain open.
- Rehearsed the persistent SMS pause, offline review and restart recovery. Uncertain sends stayed visible, and duplicate callbacks did not repeat commands or sends.
- Made interrupted LINK, STOP and START writes retryable. Restoring paid access and replaying an old START cannot override a newer STOP.
- Verified Discord onboarding, billing and SMS integration in isolation. Refreshed the SMS registry, corrected billing fixture types and cleaned up the roadmap invitation.

### 2026-12-05 - Repair nightly backup and delivery tests **COMPLETED**

- Encrypted backup tests now generate their own keys and keep failure-path files inside the test directory. SMS and WhatsApp tests verify that recovery references survive a restart and stay scoped to their account.

### 2026-12-03 - M2 pause and uncertain-send runbook **COMPLETED**

- Documented local service pause and recovery; added signed-in-account-only SMS recovery references. Twilio (20), SMS enrollment (21), and browser UI (10) focused checks pass with local socket/gateway cases excluded; style and syntax checks pass. Route integration and live provider/operator gates remain open.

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
