# MHM Multi-User Roadmap

> **File**: `development_docs/MULTI_USER_ROADMAP.md`
> **Purpose**: Implementation phases for safely supporting additional MHM users
> **Last Updated**: 2026-12-20

## 1. Implementation status

**M2 is open.** Four of six gates are complete. The next step is to observe a new adult using Discord without coaching. A separate SMS exercise requires consent and a paid plan.

**M1 closed by owner acceptance on December 3, 2026.** Account isolation, memory controls and encrypted backup restoration passed focused checks. Exceptions remain for independent key recovery, historical plaintext backups, manual isolation and service recovery, and a recorded privacy review. See the [pre-pilot checklist](#before-the-first-external-pilot).

The [pilot policy](PLANS.md#73-messaging-pilot-launch-policy) covers Discord and SMS for 3 to 5 trusted adults in Canada or the US, later expanding to 10 to 25. Keep current prices and provider spending controls. WhatsApp remains disabled.

### 1.1. M2 live operational checklist

Reviewed December 20, 2026. No participants recorded.

| Gate | Status | Evidence or next action |
|---|---|---|
| Unaided onboarding | Open | Observe setup, linking and a useful private response on Discord. |
| Channel configuration | Open | Owner delivery verified. Confirm participant SMS eligibility, signed LINK, delivery, check-in, STOP/START and pause recovery. |
| Restart and recovery | Passed Dec 20 | Local restart, fresh delivery, email code replacement and one uncertain SMS reconciled without replay. Stripe sandbox verified downgrade, cancellation and delayed and duplicate payments. |
| Participant support | Passed Dec 18 | Two-way email verified. Sole operator, 48-hour reply target and possible downtime disclosed. |
| Provider budgets | Accepted Dec 18 | Owner reviews combined spending weekly against CAD 50 per month. Alerts require manual action. |
| Emergency pause | Passed Dec 20 | Local stop and resume exercised. Provider controls inspected without activating them. |

Record date, channel, revision, observer, outcome and recovery in the relevant checklist row. Omit personal identifiers, phone numbers, secrets and message content. Keep provider screenshots outside the repository.

**Closure rule:** M2 is **CLOSED** only when every live gate has dated passing
evidence or the product owner explicitly removes it from scope, and M1 has been
closed, including any owner-accepted exceptions. Repository tests alone cannot
close M2.

**Queue assessment:** The existing RetryManager owns an in-memory retry queue and
deduplicates pending delivery keys. It is not a durable outbound job queue. This
stage adds durable phone submission/recovery evidence with no automatic replay.
A general durable queue with expiry, atomic claiming and shared state remains
part of the infrastructure work before multiple dispatchers are introduced.

### 1.2. Discord and SMS pilot preparation

1. **Before enrollment**, recheck the published support address. Explain the
   48-hour reply target, possible downtime and lack of emergency monitoring.
   If the owner is unavailable, delay new enrollment until support resumes.
2. **Check the deployment.** Record the running revision, local changes and
   enabled channels. For the first Discord exercise, use the isolated Discord environment. Verify that SMS,
   email and checkout are unavailable for this exercise. Do not assume local
   defaults are safe for a rehearsal. Verify the Discord and AI provider
   controls and identify who receives alerts.
3. **Give one eligible new adult only the invitation and this prompt.**
   "Set up MHM in Discord and use it for one task, check-in or reminder that
   matters to you. Tell us whether the first response was useful. You can
   stop at any point. Please don't share your private message content."
4. **Observe without coaching.** Record whether the participant found setup,
   linked or created the correct account, received the response privately and
   judged it useful. If help was needed, record the point of failure and
   recovery separately. Do not count a coached retry as unaided onboarding.
5. **Stop on a privacy or spending incident.** Pause affected senders, verify
   no new admissions and check provider activity for in-flight work. Escalate
   to the owner, reconcile uncertain outcomes and document the
   resume decision. A local SMS pause cannot stop AI, Discord or another host.

#### Independent provider controls

The December 20 review confirmed the four controls below. Gmail revocation affects login codes, outgoing mail and inbox access. OpenAI changes can take minutes. Twilio allows Canada and the US with no subaccounts. Discord token reset leaves separate webhook credentials usable.

Use desktop Stop Service first. Check both UI and headless processes with
`run_headless_service.py info` on the host. Record the active account, affected
services and previous permissions before changing anything.

- [Twilio Messaging Geo Permissions](https://www.twilio.com/docs/messaging/guides/sms-geo-permissions) - clear affected destination regions in Messaging Geo Permissions, save and confirm. Check Canada and the US separately. Other enabled routes can still send. Verify account scope and inheritance. Restore only previously approved destinations after checking missed STOPs and outstanding receipts.
- [OpenAI project API keys](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform) - identify the MHM key under the correct project, edit permissions to Read Only and save to block model writes. Check for shared use and other keys. Restore prior permissions only after reconciliation.
- [Gmail app passwords](https://support.google.com/accounts/answer/185833) - if the SMTP sender uses a dedicated app password, remove that entry for emergency containment. Replacement requires a new password. Check IMAP dependencies. Review Sent in the SMTP account, separate from support mail.
- [Discord Developer Portal](https://docs.discord.com/developers/quick-start/getting-started) - for emergency credential replacement, open the MHM application, Bot, Reset Token. Replace the deployment secret before restarting. Verify disconnect and check other webhook senders separately. This is disruptive, as is Gmail revocation.

**Recovery limits.** Keep Stripe test traffic off production. Do not repeat the [owner SMS rehearsal](../communication/communication_channels/sms/SMS_GUIDE.md#owner-timeout-rehearsal) or replay the unmatched November 20 delivery.

**Repeatable whole-service recovery exercise**

1. Record all running senders, automatic restart mechanisms and provider activity.
   Use the [whole-service stop procedure](../communication/communication_channels/sms/SMS_GUIDE.md#emergency-whole-service-pause)
   on each host. Confirm Discord disconnects, the gateway stops and no new
   SMS, AI or email requests appear. Record in-flight completions separately.
   A service already stopped cannot demonstrate the transition.
2. Compare retained attempts with Twilio history by ID, including the November
   discrepancy. Check missed STOP events before enabling SMS. Review overdue
   jobs and record the decision for each unknown outcome without replay.
3. Restart one instance with SMS paused. Verify consent and callback processing,
   reconcile again, then resume with owner approval. Verify one fresh authorized
   message per active channel and record provider acceptance, final status
   and recipient confirmation separately. Check for duplicate effects after
   restart. Keep billing and authentication recovery evidence separate.

For each provider, keep a private record of the control name and location,
threshold and currency or alert-only status, recipient, review owner, cadence,
last verified date and alert response. Verify that a test alert reaches its
intended recipient where supported. For SMS, separate Canada and US routes.
Record only the dated result and a redacted reference in the relevant checklist row.

Run a separate live SMS exercise with an eligible, consenting participant.
Confirm the price and paid plan before checkout. Verify the destination,
signed LINK, delivery receipt, check-in, STOP and START. Test a pause and
controlled resume with authorized traffic. A successful Discord session
cannot establish SMS readiness.

#### Draft invitation for the first group

> I'm looking for 3 to 5 adults in Canada or the US to try MHM, a personal
> planning tool for reminders, tasks and check-ins. Would you be interested
> in trying it on Discord or by text and telling me how setup went? I'll
> explain pricing and privacy before you decide. SMS requires a paid plan.
> You can stop at any time. I only need feedback on how it worked, so please
> keep your personal messages private.
>
> I run MHM on my own. Service interruptions are possible. For help, email
> support@mhm.jacfogel.com without private health details. I aim to reply within 48 hours.
> MHM isn't monitored continuously and can't provide emergency help.

## 2. Roadmap

Planning baseline recorded 25 November 2026. MHM's next product step is a controlled service for other users, built on its existing shared core, account system, website, Discord, and SMS support. Prioritize account isolation, private memory, dependable delivery, and cost controls before public acquisition. Treat WhatsApp as a conditional channel expansion, so provider approval cannot block the rest of the product.

This roadmap develops the goal stated in [WhatsApp Cost Comparison](https://chatgpt.com/c/6b010752-0978-83e8-9878-7a7278a9a52b): supporting other users through one assistant with several messaging channels. It complements the existing [Messaging Expansion Roadmap](https://chatgpt.com/space/page_577c22d08ac881918fac8e9076be4e76), with broader priorities for onboarding, identity, privacy, infrastructure, pricing, and commercialization.

### 2.1. Existing capabilities and launch gaps

**Existing means documented implementation, not certification of production readiness.** The current project guides are the baseline below. Proposed work and release gates follow separately.

- **Discord exists:** Bot conversations, natural language commands, task reminders, check-ins, interactive controls, and account creation/linking use a shared communication pipeline. Discord transport cost and MHM subscription price are different concepts.

- **SMS exists:** Twilio delivery, account-bound phone verification, explicit consent, signed callbacks, persistent inbound deduplication, STOP/START, and paid-plan eligibility checks are documented. The channel still needs evidence from a broader user pilot.

- **Website onboarding and authentication exist:** Verified email signup, passwords stored as salted scrypt hashes, emailed sign-in codes, password recovery, optional configured social sign-ins, first-run setup, settings, inbox, tasks, notebook, and private insights. Signup does not require a messaging connection. New website accounts receive a 30-day trial.

- **Billing exists:** Stripe-hosted Checkout and Customer Portal, subscription reconciliation, and channel entitlement checks. Documented prices are CAD 10/month for Discord and CAD 20/month for Discord plus SMS. WhatsApp has a separate CAD 20/month plan definition; it does not grant SMS access.

- **Per-user data foundations exist:** Internal user IDs, user-scoped files under `data/users/{user_id}`, centralized storage helpers, account lifecycle functions, conversation history, and contextual AI. AI response cache keys include user ID. These mechanisms need adversarial isolation testing before wider access.

- **WhatsApp adapter exists but activation is blocked:** The 21 November activation record reports an unpublished app, restricted account pending business verification, failed saved test credentials, no registered production sender, and no approved notification template. WhatsApp is disabled and its Stripe product/price are inactive. Privacy-page updates are recorded as awaiting deployment. Recheck these operational facts before activation.

**Existing scaling constraint:** Website sessions and verification codes are held in memory; restart signs browsers out. The website guide requires one gateway process and shared session storage plus coordinated account creation before scaling. Per-user JSON storage and channel SQLite state are not, by themselves, a distributed deployment architecture.

### 2.2. Recommended technical decisions

#### One account across all channels

Keep the internal user ID as the canonical identity. Map verified Discord identities and verified phone enrollments to it; never derive ownership from a display name, phone number alone, or a client-supplied user ID. Require an authenticated account and proof of control for linking, with expiry, single use, uniqueness checks, and an audited recovery path for recycled phone numbers. Changing channels must preserve the same tasks, schedules, preferences, and permitted history.

Keep authentication, channel connection, consent, and subscription eligibility as separate checks. A paid subscription does not verify a phone, and SMS consent does not authorize WhatsApp. Require recent authentication for account linking, export, deletion, and recovery-sensitive changes. Add administrator MFA and separate support permissions before a wider launch; evaluate passkeys or a managed identity provider when operational burden justifies migration, rather than rebuilding the existing signup flow now.

#### Shared core with explicit user scope

Retain the channel-independent interaction manager and thin channel adapters. All reads and writes must use `storage.*` or the stable `core` facade. Resolve account identity at the trusted boundary, then carry explicit user scope through handlers, scheduling, exports, background jobs, AI context, and delivery. Deny ambiguous or absent ownership for personalized operations.

Authorize every object operation on the server, including access by task/note ID and website endpoints. Enforce unique identity ownership transactionally. Use canonical time utilities, centralized configuration, shared safe errors, and canonical component logging. Keep secrets and provider SDKs at service boundaries.

#### Private memory with user control

Treat conversation history, saved profile facts, inferred summaries, and optional health data as different data classes. The website Account page now lets an authenticated user inspect, correct, delete, clear, and disable saved chat history while account and billing records remain separately governed. Disabling the preference clears active chat rows and the duplicate website transcript and prevents future persistence/context retrieval; current-message processing remains necessary to answer the user. Test deletion, stale edits, and cache/context invalidation before launch.

Partition sessions, response/context caches, retrieval indexes, embeddings, analytics, and exports by user. Never share personal context through a global prompt or a shared cache entry. If semantic retrieval is introduced, enforce ownership before and after retrieval. Version memory updates so deleting or correcting a fact invalidates derived summaries, embeddings, and cached responses; prevent deleted content from being recreated by background summarization.

Default channel notifications to neutral content and direct users to the authenticated inbox for sensitive detail. Explain which providers receive message content and AI context. Restrict support access to the minimum required, record privileged access, redact content from operational logs, encrypt storage and backups, and define key access. Publish retention periods, export/deletion behavior, and the expiry of backup copies. Encryption at rest does not prevent an authorized service from reading content; do not promise end-to-end confidentiality across the whole assistant.

#### Durable delivery and measured infrastructure

Start with one active gateway and one scheduler/dispatcher on a managed host, with HTTPS, secret management, health checks, encrypted off-host backups, and a tested restore procedure. Avoid multiple uncoordinated processes reading separate copies of local state.

Proposed delivery work: assess a durable outbound queue through the storage layer, atomic job claims, and per-user ordering for conflicting mutations. Distinguish queued, accepted, delivered, failed, expired, and unconfirmed outcomes; retain provider-specific uncertainty safeguards. Check consent, quiet hours, and plan eligibility at dispatch. Preserve the confirmed pilot decision to keep spending controls, alerts, and usage review with providers. An MHM cost ledger, automatic overages, and application-enforced spending caps remain outside the authorized pilot policy.

Before horizontal scaling, migrate required accounts, delivery state, jobs, and sessions to shared transactional storage behind existing APIs. Managed PostgreSQL is the recommended first candidate; use a shared session store with revocation and expiry, and a durable queue once load warrants separate workers. Add database ownership constraints and, where practical, row-level access policies as defense in depth. Preserve current user data, validate migration, create a safety backup, and prove rollback before switching production.

### 2.3. Phased development roadmap

Dates below are relative planning ranges for one primary developer with product/operations support. Exit criteria govern release; provider waiting time is additional. Product owner, developer, and operations roles must be assigned to named people before a pilot.

#### Phase 0 Confirm the product and baseline

**Priority P0 * Approximately one week * Product owner and developer.** Start with 3 to 5 trusted adults in Canada or the United States and define the promise: supportive planning, reminders, check-ins, and personal organization. Publish the support email and response target, boundaries, retention, and the first pilot's workload. Inventory the actual deployed versions, enabled channels, billing configuration, and existing capabilities above. Review the owning behavior specs before implementation.

**Milestone M0:** A signed-off pilot scope, capability inventory, risk register, and prioritized backlog. Decide whether WhatsApp can qualify under current provider terms for MHM's actual AI behavior and target market. A generic productivity label does not establish eligibility. Proceed with existing channels if that decision remains blocked.

#### Phase 1 Prove account and memory isolation

**Priority P0 * Approximately two to three weeks * Developer with privacy/security review.** Trace identity from login or provider event through data access, AI context, caches, and background work. Complete object authorization, identity uniqueness, memory controls, redaction, administrator access boundaries, retention, and deletion/export behavior. Exercise existing authentication and recovery rather than assuming they need replacement.

**Milestone M1:** Isolated tests with at least two deliberately different users prove that guessed IDs, overlapping prompts, concurrent tasks, account switching, forged webhooks, exports, and recovery cannot reveal or alter another user's data. Deleted memory stays absent from caches and derived summaries. Backup restoration succeeds on isolated data. No unresolved critical isolation or authentication issues enter the pilot.

#### Phase 2 Make onboarding and delivery dependable

**Priority P0 * Approximately two to three weeks * Developer and operations.** Validate signup through first useful task/check-in, time zone and quiet hours, channel linking, consent, billing, disconnection, and account recovery. Assess shared queue requirements and operator recovery views; document provider spending alerts and manual review. Keep email and Discord as trial routes; preserve existing restrictions on live paid phone channels.

**Milestone M2:** A new tester completes setup and receives a useful message without developer intervention. Duplicate and out-of-order callbacks, restart, provider timeout, expired codes, STOP, late payment updates, cancellation, and subscription downgrade produce safe results. Every uncertain mutation or send has a visible recovery path. Provider alerts and manual pause procedures are documented and exercised.

#### Phase 3 Run an invitation pilot

**Admin > System Health Check > Pilot activity** compares the previous two
seven-day windows across all accounts. It reports saved check-ins, retained
task completions, returning accounts and timed task reminder outcomes. Timing
starts with newly recorded deadlines. An occurrence counts once after retries.
Missing jobs, deleted records and reminders outside this task dispatcher are
absent. Verify provider handoff and cohort membership separately before using
the M3 targets. No participant activity is inferred from outbound sends.

The desktop SMS history tab reconstructs daily recipient, attempt and linked
receipt counts for the prior 14 complete local days. Use it for operational
review only. It lacks scheduled due times, segment counts and cohort membership.
The backup inventory does not validate SMS recovery images. Desktop SMS
pause and resume controls affect only the configured local database.
Before replacement-host recovery, follow the [backup guide](BACKUP_GUIDE.md).

In the desktop manager, open **Admin > System Health Check > Pilot scorecard**.
Enter aggregate counts from one observation window and costs in cents. Record
the dates, inputs and results separately before closing. The calculator does
not retain observations. The adjacent SMS snapshot covers all retained records
and cannot establish a cohort's handoff timing, isolation or unaided setup.

**Priority P1 * At least two weeks of observation * Product owner and operations.** Begin with 3 to 5 trusted, consenting adults using Discord or eligible paid SMS. Review the initial group's experience before expanding to 10 to 25. Observe activation, useful task completion, reminder timeliness, quiet-hour correctness, support minutes, AI usage, segments, and recurring costs. Interview users about value and willingness to pay.

**Milestone M3:** Proposed pilot targets are at least 80% unaided setup completion and 95% of eligible reminders handed to providers within two minutes of schedule. Track handset delivery separately. Require zero observed cross-user disclosures or duplicate state-changing actions, all uncertain sends visible, and reconciled transport estimates within 10% of provider charges. Any isolation incident pauses enrollment for investigation; an incident-free pilot does not establish absolute security.

#### Phase 4 Validate paid beta and conditional WhatsApp

**Priority P1 * Approximately two to four development weeks after M3 * Product owner and developer.** Expand toward 50 to 100 users only after the pilot gates pass. Publish allowances, limits, renewal/cancellation/refund terms, support expectations, and provider disclosures. Exercise the full billing lifecycle, including failed payment, plan change, and account closure.

Run a separate 5 to 10 person WhatsApp pilot only after business verification and current AI eligibility are resolved, credentials are valid, the production sender and template are approved, privacy changes are deployed, and signed live webhooks work. Activate purchase availability only when delivery and entitlement checks pass. Continue with other channels if approval fails.

**Milestone M4:** Demonstrate live channel linking, message retrieval, full check-in/task replies, opt-out, callback handling, and paid entitlement reconciliation. Complete at least one measured billing cycle. Confirm acceptable contribution margin and a clear reason for users to renew before broader sales.

#### Phase 5 Scale operations and commercial distribution

**Priority P2 * Capacity gates rather than a promised launch date * Developer and operations.** Grow from 100 toward 1,000 active users after shared storage/session migration and atomic job claiming. Load-test twice the forecast peak, including a morning burst and provider outage recovery. Track queue age, failure rate, tenant fairness, AI latency/cost, and spend variance. Introduce more workers only when measured demand requires them.

**Milestone M5:** Meet pilot delivery targets at forecast peak, restore within an agreed recovery target, and demonstrate bounded backlog recovery without duplicate mutations. Proposed initial recovery objectives are four hours to restore service and no more than 24 hours of data loss; validate backup frequency against the promise before publishing it. At 10,000 users, obtain new capacity and staffing estimates, verify sender limits, and reassess regional operations before committing.

### 2.4. Messaging priorities

1. **Harden existing email and Discord first.** Use the authenticated website inbox as the durable place to review assistant content. Discord can be the recommended messaging route where users are comfortable with it; inexpensive transport does not make the product free to operate.

2. **Offer SMS with explicit allowances.** Budget actual billable segments, inbound traffic, carrier fees, and sender rental. Never describe SMS as an emergency or guaranteed medication-adherence channel.

3. **Activate the existing direct Meta WhatsApp adapter conditionally.** Avoid unofficial WhatsApp Web automation. Retain separate channel consent, verification, entitlement, and opt-out.

4. **Add category-level channel choices after central policy enforcement.** Let users choose where reminders, check-ins, and summaries go, with quiet hours and an explicitly consented fallback. Do not duplicate sensitive notifications automatically or use fallback to bypass an opt-out.

5. **Defer more integrations until retention supports them.** Telegram, native apps, voice, and organizational dashboards should follow demonstrated demand.

### 2.5. Infrastructure costs and pricing

#### Cost model to operate the service

Track monthly cost as fixed hosting, database, storage, backups, monitoring, email, and sender rental, plus per-user AI, messaging, payment fees, support, and incident work. Separate active users from paying subscribers. Keep provider costs in their invoice currency and compare them with CAD revenue using the actual billing exchange rate.

For planning only, use infrastructure envelopes of **USD 50 to 150/month for 10 to 25 pilot users**, **USD 150 to 400/month near 100 users**, and **USD 400 to 1,500/month near 1,000 users**, excluding AI, transport, payment processing, support labor, taxes, and setup. These are proposed spending envelopes, not vendor quotes or capacity guarantees. Obtain hosting and database quotes after measuring storage, peak jobs, backup retention, and deployment region.

An illustrative variable-cost stress test assumes 150 scheduled notifications and 30 conversational turns per active user each month, with USD 0.50 to 3.00 of AI expense per user. At 100 users that is USD 50 to 300/month for AI alone; at 1,000 it is USD 500 to 3,000. A turn means one user message and its reply. Measure tokens, model mix, context length, retries, and tool calls rather than treating this allowance as a model-price quote.

Calculate SMS from outbound segments x outbound rate, inbound segments x inbound rate, plus carrier and sender fees. Calculate WhatsApp from delivered messages by destination market and approved category, applying only the free treatment or allowances confirmed for the account's current rate schedule. Keep an allowance for service replies, template reclassification, verification traffic, and any intermediary fee. [Twilio Canada SMS pricing](https://www.twilio.com/en-us/sms/pricing/ca) and [Meta platform pricing](https://business.whatsapp.com/products/platform-pricing) are the vendor references.

The earlier discussion and Messaging Expansion Roadmap contain illustrative WhatsApp rates and a service-message allowance. Do not use those figures as a live price commitment: confirm the effective rate card, any AI-provider terms, and actual invoices before setting a channel allowance. The public pricing material and earlier assumptions do not establish MHM's account-specific charges.

#### Pricing decisions

Preserve the documented CAD 10 Discord and CAD 20 SMS pricing as the beta baseline. Keep WhatsApp unavailable for purchase until activation gates pass. A permanent free Discord tier was an earlier suggestion, not the implemented subscription policy; test it later only if acquisition and support economics justify it.

Keep the confirmed provider-owned budget approach for the pilot. Measure costs through provider invoices and manual review. An application-enforced allowance, automatic overage charges, or new prepaid plans require a separate product decision before implementation. Keep the current plan prices and live-paid eligibility.

Use **contribution per subscriber = net subscription revenue - variable AI - transport - payment fees - variable support**. Track fixed infrastructure separately and include acquisition, tax, and founder labor in the full business plan. A proposed paid-beta gate is at least 60% contribution margin after variable service costs, with a viable heavy-user scenario. This is a planning target, not a claim about current margins. Review pricing if actual usage fails that gate.

### 2.6. Commercialization milestones

- **Invitation pilot:** Validate that people beyond the owner can onboard, trust the service, and return weekly. Recruit a defined audience and record consent; avoid broad paid acquisition.

- **Paid beta:** Establish a named operator, support channel, incident process, business/banking and tax setup, payment terms, refund policy, and privacy review appropriate to the launch audience. Review applicable privacy and electronic-messaging obligations before selling; do not assume a general wellness label resolves them.

- **Public individual offering:** Publish accurate product claims and service boundaries. MHM supports organization and wellbeing; do not promise diagnosis, therapy, emergency response, or guaranteed message delivery. Measure four-week retention, paid conversion, churn, refunds, support load, and contribution margin before spending materially on acquisition.

- **Organizational offering later:** Require explicit demand, contracts, role permissions, organizational isolation, and clear consent rules before employer, clinician, or caregiver access. Do not reuse individual users' private memory for sponsor reporting or training by default.

### 2.7. Development checklist

#### Before the first external pilot

- [ ] Confirm deployed capability inventory and initial audience.
- [ ] Assign product, engineering, privacy/security, support, and incident owners.
- [ ] Read the relevant shared specs and record acceptance criteria.
- [ ] Trace authenticated user identity through every route, handler, job, cache, and AI context.
- [ ] Verify signup, login, recovery, session expiry, linking, unlinking, and recycled-number recovery.
- [ ] Define retention, provider disclosures, administrator access, and redacted logging.
- [ ] Validate durable dispatch, idempotency, expiry, uncertain-send review, and provider spending procedures.
- [ ] Test consent, STOP/START, plan denial, failed payment, and cancellation at dispatch.
- [ ] Retrieve the key from the password manager in a fresh process and repeat the restore drill; decide how to migrate or expire historical plaintext backups.
- [ ] Verify restored application startup with the actual scheduler, channel workers and gateway in an isolated deployment.
- [ ] Complete outstanding manual checks in the [AI isolation spec](../specs/ai-user-context-isolation.md) and record the owner privacy review.

#### Before paid beta

- [ ] Complete the observed pilot and review activation, retention, support time, incidents, and costs.

- [ ] Reconcile AI and messaging usage with invoices; confirm current vendor rate schedules.

- [ ] Confirm provider spending thresholds, review cadence, margin targets, cancellation, and refund terms.

- [ ] Test live billing and entitlements without treating test payments as live phone access.

- [ ] Publish accurate privacy, retention, support, and product-boundary information.

- [ ] Complete WhatsApp eligibility and business verification only if pursuing that channel.

- [ ] Validate WhatsApp credentials, sender, template, live callbacks, deployment, and separate plan before activation.

#### Before scaling beyond the first host

- [ ] Migrate shared transactional state through storage APIs and preserve existing data.

- [ ] Add shared sessions, unique identity constraints, atomic job claims, and tenant fairness.

- [ ] Load-test twice forecast peak and simulate provider outages, restart, and recovery.

- [ ] Verify monitoring, budget alerts, key rotation, access reviews, and operational runbooks.

- [ ] Run focused isolated tests and appropriate broader checks; use isolated test logs and mock Windows Task Scheduler.

- [ ] Update the owning guides/specs, detailed and brief changelogs, and active follow-ups when implementation occurs; refresh generated reports through their generator and run documentation synchronization.

### 2.8. Sources and decision record

Product context: [WhatsApp Cost Comparison](https://chatgpt.com/c/6b010752-0978-83e8-9878-7a7278a9a52b) and [Messaging Expansion Roadmap](https://chatgpt.com/space/page_577c22d08ac881918fac8e9076be4e76). Implementation baseline: repository [COMMUNICATION_GUIDE.md](../communication/COMMUNICATION_GUIDE.md), Discord/SMS/WhatsApp channel guides, [WEBSITE_GUIDE.md](../website/WEBSITE_GUIDE.md), [USER_DATA_MODEL.md](../core/USER_DATA_MODEL.md), [SYSTEM_AI_GUIDE.md](../ai/SYSTEM_AI_GUIDE.md), and `ai/client/cache_manager.py`. The WhatsApp activation status is the dated 21 November record, not a fresh provider-console check.

Provider launch checks: [Meta platform pricing](https://business.whatsapp.com/products/platform-pricing), [WhatsApp Business terms](https://www.whatsapp.com/legal/business-solution-terms), and [Twilio Canada SMS pricing](https://www.twilio.com/en-us/sms/pricing/ca). Resolve current contractual eligibility and account-specific charges before activation. Proposed durations, infrastructure envelopes, usage assumptions, margin targets, and release metrics above are planning decisions to validate.
