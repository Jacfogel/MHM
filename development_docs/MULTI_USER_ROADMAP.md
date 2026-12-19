# MHM Multi-User Roadmap

> **File**: `development_docs/MULTI_USER_ROADMAP.md`
> **Purpose**: Implementation phases for safely supporting additional MHM users
> **Last Updated**: 2026-12-13

## 1. Implementation status

**M1: CLOSED BY OWNER ACCEPTANCE (2026-12-03). Roadmap status: ACTIVE for M2.** AI cache identity boundaries, copied context, owned envelope validation, prompt-log redaction, website account-deletion cleanup, user-controlled conversation-memory controls, and in-flight conversation/deletion serialization are implemented. On 2026-12-01, the M1 isolation/recovery test batch passed 234 tests and the cache/retention/account behavior batch passed 45 tests; the existing logging-privacy and focused memory-control batches also passed. An isolated restore drill passed with 55 files and its temporary restore directory was removed. New full and per-user backups use a dedicated Fernet key; the owner confirmed it is configured and a recovery copy saved, and synthetic isolated full-backup restore and per-user archive checks passed on 2026-12-03. M1 is closed at the owner's direction with accepted exceptions: recovery from the separate key copy was not demonstrated, historical plaintext backups were not migrated or expired, some manual isolation/service-recovery scenarios remain unverified, and a recorded owner/privacy review is outstanding. This administrative closure does not mean those checks passed. M2's live operational gates remain open.

The confirmed pilot policy in [PLANS.md](PLANS.md#73-messaging-pilot-launch-policy) governs. Launch with Discord and SMS for 3 to 5 trusted adults, expanding later to 10 to 25 adults in Canada or the United States. Keep current plan prices and provider-managed spending controls. This policy supersedes conflicting suggestions from the original Page, including Canada-only scope and application cost ledgers/caps. Operational launch gates remain unverified until evidenced; WhatsApp stays disabled.

**Current M2 work:** the owner selected Discord for the first exercise on the local PC at commit `28791bc7` and authorized the configured OpenAI API for normal MHM requests. In the isolated run, preflight found zero accounts, only Discord plus the inert website channel enabled, and the website gateway disabled. The bot came online; `/start` showed create/link controls; the owner submitted account creation and Discord confirmed the account was created and linked. Automated messages were disabled in that run, so the new-account default is now changed to enabled for future accounts. A subsequent `Interaction has already been acknowledged` (40060) error was logged while opening account creation; button routing has since been changed to a single global interaction route. After restart, `/help` returned the command list. `/checkin` first found no saved question choices; the flow now falls back to predefined questions marked enabled by default when choices are absent. The owner completed a live check-in, and `checkin status` returned a dated record, confirming persistence. A missing `checkins.json` file also generated an error log on first history access; reads now use an empty v2 collection for this expected first-use case. This remains partial owner-run evidence, not the unaided participant gate. M2 live exercises, provider evidence, and support arrangements cannot be completed through repository changes alone. Shared session/database migration follows measured capacity requirements.

**Second milestone implementation (2026-11-25):** Phone connection retries now
recognize an existing matching verified connection without renewing consent, while
enforcing active-account, plan, owner, and opt-out boundaries. SMS and WhatsApp
persist an account-scoped attempt before provider submission, including unresolved
outcomes without a provider ID. Connection refresh exposes only that account's
review counts and STOP status; SMS now also lists limited references, states, and
timestamps for that account's unresolved records. Export/deletion and retention
cover the new records.
The paired changelogs record automated validation; no fresh live provider evidence
or deployment is implied.

**M2 release evidence still required:** The live operational gates below remain
open. Automated coverage is not live evidence. Do not mark the operational
milestone complete from repository tests alone.

**Automated preflight (2026-12-01):** 170 billing, callback, enrollment,
delivery, and webhook tests passed locally. This confirms tested code paths only;
it is not evidence of provider configuration, live delivery, recovery in the
deployed service, or participant onboarding.

**Local rehearsal baseline (2026-12-02):** The project owner identifies their
PC as the current MHM environment and confirms the latest commit is a good
baseline. The repository HEAD was verified as `28791bc7` (2026-12-01,
`click a selected card again to deselect it instead of using Clear / skip`).
This records the local code baseline only; no live deployment, participant
exercise, provider configuration, or operational recovery is implied.

### 1.1. M2 live operational checklist

**Last reviewed:** 2026-12-18. **Status:** OPEN - four live gates remain. No participants have been recorded. M2 requires a new participant
to finish setup and receive a useful message without developer intervention.
Record redacted evidence here and omit participant message content, personal
identifiers, secrets, and full phone numbers.

| Gate | Status | Evidence required before closure |
|---|---|---|
| Unaided setup and first useful message | **OPEN** | Date; channel; deployment/version; observer; setup steps completed without help; whether the first task, check-in, or reminder was useful; failures and recovery. Use an adult participant within the approved Canada/US scope. |
| Active channel/provider configuration | **OPEN - owner Discord and SMS delivery verified** | Provider; sender type; permitted destination; consent and entitlement state; signed inbound callback; delivery receipt; STOP/START test for phone messaging; destination-specific pricing source and review date. WhatsApp remains disabled and is not an M2 dependency. |
| Restart and delivery/auth/billing recovery | **OPEN - live restart, Discord, SMS, email code recovery and end-to-end Stripe sandbox schedule passed** | Exercise restart, provider timeout, duplicate and out-of-order events, expired codes, STOP, late payment update, cancellation, downgrade, and uncertain-send recovery in the intended deployment and provider environment. Record environment, dated result, visible user/operator recovery, and proof that uncertain sends were not replayed automatically. Reference isolated results separately. |
| Participant support | **PASSED - 2026-12-18** | The owner accepts sole operation and downtime risk for the private pilot. Two-way email tested and 48-hour reply target published. No guaranteed uptime or continuous monitoring. |
| Provider budget controls and review | **CLOSED - owner acceptance 2026-12-18** | The owner reviews combined spending weekly against CAD 50 per month. Enable alerts wherever available. For each active provider: configured threshold or explicit alert-only/no-hard-cap status; alert recipients; review owner and cadence; dated provider-console evidence; alert response procedure. Review Canadian and US SMS separately if both are enabled. |
| Manual pause and uncertain-send reconciliation | **OPEN - local stop, restart, reconciliation and fresh delivery passed** | The persistent local SMS-only pause, emergency service stop, reconciliation and controlled resume are documented in [SMS_GUIDE.md](../communication/communication_channels/sms/SMS_GUIDE.md#31-operator-pause-and-uncertain-send-recovery). The desktop Stop Service control halted the local backend. Provider options are documented below. Gmail Sent and OpenAI model history showed no activity in the stop window. Confirm independent provider control scope before closing. No uncertain live attempt was available to resolve. Recipient STOP is an opt-out, not a substitute for a global pause. |

Add a dated evidence entry for each exercise. If needed, retain links to redacted
provider screenshots or test reports outside this source tree.

| Date | Gate/scenario | Result and evidence reference | Operator |
|---|---|---|---|
| 2026-12-16 | Restored service and onboarding rehearsal | Two isolated service instances discovered restored accounts, entered the request loop and shut down via a flag. Provider, gateway and scheduler workers were mocked. Discord tests covered duplicate submission, timeout and feature-specific guidance. SMS form tests covered changing numbers and retaining pending verification through refresh. No live participant evidence. | Repository validation |
| 2026-12-16 | Offline SMS recovery | Staged a pre-STOP encrypted backup in a new directory. Live STOP persisted. The staged copy rejected duplicate commands and an old START, blocked submissions and retained an uncertain attempt. Replacement-host and live provider reconciliation remain open. | Repository validation |
| 2026-12-16 | Reassigned SMS number | An isolated restart after disconnect and fresh verification kept STOP in force, cleared the old task context and kept the previous receipt with its original account. Live recovery remains open. | Repository validation |
| 2026-12-01 | M2 readiness status | Project owner confirmed no live exercises have occurred and they are the sole project operator; no pilot/provider/support evidence submitted. Operational gates remain open; backup/support gate blocked pending a named backup and published support coverage. | Project owner |
| 2026-12-02 | Local rehearsal baseline (not live gate evidence) | Owner identified their PC as the current environment and confirmed the latest commit is a good baseline; repository HEAD verified as `28791bc7`. This does not establish a live deployment, participant exercise, or provider configuration. | Project owner |
| 2026-12-02 | Discord isolated onboarding and check-in (partial evidence only) | Owner selected Discord and authorized the configured OpenAI API for normal MHM requests. The isolated preflight initially reported zero users, channels `discord,website`, and `website_gateway=False`; email was disabled. The bot came online; `/start` displayed Create a New Account and Link to Existing Account controls. Discord confirmed account creation and linking. The owner then shared a 40060 `Interaction has already been acknowledged` error from the create-account button; button routing was changed to a single global interaction route and automated messages now default to enabled for future accounts. After restart, `/help` returned the command list. `/checkin` initially returned "No check-in questions are enabled" because the new account had no saved choices; the owner later completed a check-in using the resource-defined default questions. `checkin status` returned a dated record, confirming the result was saved. A first-use missing `checkins.json` error was also observed; reads now return an empty v2 collection for this expected case. This owner-run interaction does not satisfy the unaided participant gate. | Project owner |
| 2026-12-02 | Local provider configuration snapshot (not console evidence) | Local config reports Discord configured, email configured, Twilio SMS enabled, and WhatsApp disabled. No provider-console budget threshold, alert recipient, or review evidence was inspected; the Discord rehearsal disabled email and SMS. | Project owner |
| 2026-12-03 | Local pause/reconciliation runbook (documentation only) | Added current local headless-service stop/status controls, unresolved-attempt/provider-history reconciliation guidance, and controlled-resume steps to the SMS guide. No provider-console pause control was inspected and no live pause/resume exercise occurred; the gate remains open. | Project owner |
| 2026-12-03 | Account-scoped SMS recovery summaries (automated) | Added per-account unresolved submission/reply references, states, and timestamps to authenticated refresh and the SMS settings UI. The Twilio behavior batch passed 20 tests and the enrollment/billing batch passed 21 tests. This run excluded the local listener and gateway cases after both stalled. All 10 browser-module tests passed, along with Ruff, JavaScript syntax, and whitespace checks. | Project owner |
| 2026-12-06 | Automated onboarding, billing, and SMS recovery at `7192a3c0` | 107 focused tests passed on Windows, including signed HTTP through the local SMS listener and authenticated SMS enrollment through the local website gateway. The first run timed out opening an asyncio localhost socket in the sandbox. The rerun with loopback access passed using isolated fixtures and mocked providers. M2 live gates remain open. | Repository validation |
| 2026-12-06 | Isolated SMS timeout, pause, reconciliation, and process restart | On Windows at `7192a3c0`, the mocked provider accepted one reply and timed out before returning its ID. The signed inbound ID was delivered twice and invoked one command. The SMS listener then stopped and blocked a new send. A separate process read both unresolved records offline and reconciled the submission against simulated provider history. A fresh listener process replayed neither the command nor its reply, and a separate new send reached the mock provider once. A late queued callback left the delivered status intact. The original reply remained under review. | Isolated rehearsal |
| 2026-12-06 | Scheduler, authentication, and billing recovery (automated) | 158 isolated Python checks and 10 SMS browser-module tests passed. Scheduler tests covered interrupted and unconfirmed reminders after replacement, plus explicit-failure retry. Website and SMS checks covered expired codes and fresh-code recovery. Signed billing fixtures covered duplicate events, late failure after payment recovery, late payment after cancellation, and removal of SMS entitlement on downgrade. The account page rendered unresolved references. Provider-console alerts and pause controls still await access. | Repository validation |
| 2026-12-13 | SMS consent after billing changes | Four isolated dispatch cases passed with signed callback fixtures and a mock sender. START alone could not restore sending after past-due payment, cancellation, Discord downgrade or test billing. Restoring paid access and replaying an earlier START left the newer STOP intact. Only a fresh START followed by a new send reached the mock sender once. Live provider verification remains open. | Repository validation |
| 2026-12-13 | Interrupted STOP and START writes | Both signed fixtures reproduced false HTTP 200 responses on storage failure. After the fix, SQLite aborted each write with HTTP 503, the previous flag survived reopening, and the same ID succeeded on retry. A committed duplicate left a later change intact. Live callback redelivery remains unverified. | Isolated rehearsal |
| 2026-12-13 | Local SMS pause and recovery | Separate Python processes exercised the documented PowerShell pause, status and resume against a temporary database. A new attempt was blocked while paused and admitted after resume. Signed fixtures covered interrupted LINK, consent and status callbacks, delayed commands and an in-flight timeout. Six independent database connections tested concurrent updates. 97 checks passed, excluding four socket-dependent cases. | Isolated rehearsal |
| 2026-12-13 | Read-only configuration check | Working tree based on `7192a3c0`. Discord and OpenAI credentials present. Website gateway and Twilio enabled, simulation off, HTTPS callback configured. Stripe key has a live prefix, phone price and webhook secret present. WhatsApp disabled. No secrets recorded. This does not establish service state, provider access, delivery, checkout availability or budget settings. | Local configuration |
| 2026-12-13 | Owner decisions | Discord and SMS remain in scope. Start with 3 to 5 trusted adults before expanding to 10 to 25. Sole operation accepted for the pilot. Email support and weekly budget review approved. No participants recruited, no live gates passed by this decision. | Project owner |
| 2026-12-18 | Live owner SMS after restart | Local PC, working tree based on `99120a5e` with owner SMS enabled. Discord connection error at 04:19:07 CST, backend running at 04:19:35 and Discord ready by 04:19:37. Twilio recorded one inbound at 04:23:15 and one outbound at 04:23:16. Both IDs matched local records. One accepted attempt, delivered receipt at 04:23:18, owner confirmed receipt. No unresolved attempts or inbound review. This checks owner delivery after resume, not paid access or blocking traffic during pause. | Owner, service logs and Twilio console |
| 2026-12-18 | Local SMS pause and recovery | With the service stopped, paused the configured database at 01:25:34, verified persistence from a separate process, reviewed matching Twilio account logs and resumed to the original state. Zero pending, submitting, unconfirmed or review items throughout. Twilio showed seven delivered and five received on Nov 20, with no new activity on refresh. Six local receipts from that day leave one historical delivery unmatched. Do not replay. Ten isolated recovery tests passed. See the separate live exercise below. | Local operator and Twilio console |
| 2026-12-18 | SMS pricing | [Canada](https://www.twilio.com/en-us/sms/pricing/ca) and [US](https://www.twilio.com/en-us/sms/pricing/us) each list US$0.0083 per inbound or outbound long-code SMS segment before carrier fees. Check US registration costs separately. | Twilio public pricing |
| 2026-12-18 | Live SMS-only pause and resume | Local service, CST. Paused via change_sms_pause at 04:31:37. Inbound at 04:31:49 matched Twilio, entered needs_review and produced no send attempt. Gateway returned its login requirement. Reviewed the test receipt without replay and resumed at 04:32:13. Fresh inbound at 04:32:27 produced exactly one accepted reply, delivered by 04:32:29. All three provider IDs matched. SMS enabled with no unresolved attempts or inbound reviews. Discord traffic and provider-wide controls were not exercised. | Owner, local receipts and Twilio logs |
| 2026-12-18 | Twilio spending controls | Pay as you go in USD. Auto-recharge off. Account owners receive a low-balance notification below US$5. Created and verified a monthly totalprice email trigger at US$10 for the account owner. Both alerts are notification-only. On a warning, review combined spend against CAD 50 and pause affected senders if overspend is likely. Alert delivery and actual route costs remain unverified. | Live console review |
| 2026-12-18 | Isolated billing and recovery | Fixed two reproduced Stripe ordering failures. Verified cancellation and downgrade, late and repeated notifications, expired codes, and uncertain Twilio replies after database reopen. 164 tests passed with 34 warnings. Live recovery still requires separate evidence. | Local tests |
| 2026-12-18 | Spending controls accepted | Owner accepted the existing controls for the pilot. Continue weekly combined CAD 50 review. Acceptance does not establish alert delivery, measured cutoff or a combined hard cap. | Project owner |
| 2026-12-18 | OpenAI organization limits | Owner enabled enforcement. Live console showed $0.03 of $10 with the organization limit enforced and $5 and $8 email alerts to organization owners. Confirm MHM billing scope and currency. Alert delivery and cutoff were not exercised. Combined provider review remains open. | Live console review |
| 2026-12-18 | Participant support | Owner confirmed incoming delivery through Cloudflare and a successful Gmail reply via SMTP2GO as support@mhm.jacfogel.com. Verified the [live support notice](https://mhm.jacfogel.com/#support) includes the correct mailto link, 48-hour target, downtime and emergency limits. Source revision `99120a5e`. | Project owner |
| 2026-12-18 | Release recheck at `6383863b` | 163 focused tests passed with isolated fixtures, including signed HTTP, website enrollment, billing, Discord account flow, pilot monitoring and backup helpers. Headless service stopped. Local settings enable the website gateway and Twilio with simulation off. Stripe has a restricted live key prefix. Use isolated settings for Discord rehearsal. No new live evidence. | Repository validation |
| 2026-12-19 | Desktop gateway deployment (CST) | Validation files updated at 01:24 and 01:28. UI shutdown completed at 01:32:23. The gateway and backend restarted at 01:32:35 with the updated source. No live payment or cross-mode webhook probe. | Host timestamps and service log |
| 2026-12-19 | End-to-end Stripe sandbox recovery **PASSED** | The owner ran the rehearsal (now `scripts/run_stripe_rehearsal.py`) through a temporary Cloudflare tunnel. Signed events updated the isolated MHM account. The CAD 20 phone tier remained active at simulated Jan 19, 2027 07:40:59 UTC. At 07:41:00 the account switched to CAD 10 Discord. At Feb 19 07:41:01 it was canceled. All three checks matched Stripe. Real SMS stayed blocked at the initial phone check. The temporary destination returned disabled. | Owner terminal output and receiver checks |
| 2026-12-19 | Scheduled Stripe downgrade | With the production-facing test destination disabled, a sandbox schedule retained CAD 20 at 07:33:05 UTC on simulated Jan 19, 2027. At 07:33:06 the same subscription had a single CAD 10 item. Both simulated invoices had one line and the expected amount paid. The schedule ended canceled. A separate local receiver test verified signed test-only reconciliation, duplicate handling and blocked SMS. The separate end-to-end run above used a second test clock. | Stripe test clock and local HTTP test |
| 2026-12-19 | Stripe webhook isolation | Live and test destinations both targeted the public billing webhook for the same seven event types. Stripe recorded three HTTP 400 attempts for a Dec 6 test subscription update with unchanged price. Cause unconfirmed. With owner approval, disabled only the test destination and rechecked both statuses. Live remained enabled. | Stripe Workbench |
| 2026-12-19 | Stripe-only rehearsal and separate MHM replay | A new test customer with a simulated payment method subscribed to CAD 20 monthly. Stripe emitted invoice.paid and invoice.payment_succeeded for the same invoice. Changed the single item immediately to CAD 10 without proration, then canceled. No pending webhooks for these events. An isolated MHM test used synthetic signed events, delayed the second payment notification until after cancellation and replayed both IDs. SMS stayed blocked and cancellation persisted. Portal scheduling and end-to-end delivery remain unverified. | Stripe test mode and isolated HTTP test |
| 2026-12-19 | Live email code recovery (CST) | Existing active owner account. Mail accepted at 01:06:13. After ten minutes the original challenge showed an explicit expiry error and offered a new code. The replacement opened the authenticated home page by 01:17:38. Logged out and verified return to login. | Live MHM website, Gmail and gateway log |
| 2026-12-19 | Automated email during desktop shutdown | Matched the signed-in mailbox to the configured SMTP username. Gmail Sent returned no matches for `in:sent after:1797662705 before:1797662811`, covering 00:45:06 through 00:46:50 CST. Local email logs showed shutdown and initialization without a send. This checks sent mail, not failed SMTP attempts. | Gmail and local email log |
| 2026-12-19 | Provider history and recovery tests | OpenAI Default project key suffix matched local configuration. Minute-level Responses and Chat Completions showed no results for 05:56-06:56 UTC, covering shutdown at 06:45:17 and backend return at 06:46:50. Local logs show AI initialization and email startup without a logged send during the stop. Connected Gmail account differed from the SMTP sender. Stripe dashboard required sign-in. 134 isolated tests passed with 34 warnings covering web accounts, billing, delivery eligibility and Twilio. | OpenAI analytics, local logs and pytest |
| 2026-12-19 | Fresh SMS after resume (CST) | Twilio grew from 17 to 19 records. One inbound at 00:51:02 and one outbound at 00:51:03 matched both local IDs. MHM handled the inbound once and recorded one accepted attempt. Carrier delivery at 00:51:05, local receipt at 00:51:06, owner confirmed receipt. Nine local deliveries, no duplicate observed, no unresolved attempts or inbound reviews. SMS enabled. | Owner, Twilio and local receipts |
| 2026-12-19 | Discord delivery and SMS resume (CST) | Owner screenshot shows a 00:49 Discord help DM and a visible bot reply with five topic buttons. Twilio still showed 17 records before resume. Owner authorized SMS resume, independently verified at 00:50:20 with one enrollment, eight deliveries and zero outstanding attempts or reviews. The subsequent SMS result is recorded above. | Owner, Twilio and SMS snapshot |
| 2026-12-19 | Controlled desktop restart (CST) | Host reported a new UI process pair and no headless service. Backend, gateway and SMS initialized by 00:46:50, Discord ready by 00:46:52. SMS remained paused with eight deliveries and no pending, uncertain or review items. Twilio remained at 17 records, latest Dec 18 04:32:28. One recurring non-v2 history warning skipped a recent-message read. Fresh Discord delivery, authorized SMS resume and delivery checks remain open. | Owner, local logs, SMS snapshot and Twilio |
| 2026-12-19 | Desktop whole-service stop (CST) | Host info and parent IDs showed one UI launcher/worker pair before Stop Service and zero services afterward. UI shutdown began at 00:45:06, gateway stopped immediately, Discord and email stopped at 00:45:16 and backend and scheduler finished at 00:45:17. Twilio still showed 17 records with no new inbound or outbound traffic. Eight local deliveries and zero pending, uncertain or review items remained unchanged from 00:44:45. Enabled the persistent SMS pause and verified it independently at 00:46:13. Controlled restart and fresh delivery checks pending. | Owner, component logs, Twilio and SMS snapshot |
| 2026-12-19 | Twilio reconciliation, CST | Matched all eight inbound IDs (seven handled, one reviewed without replay) and eight of nine delivered outbound IDs. The provider-only record was the Nov 20 20:16:36 API send, one segment, USD 0.00830. Delivery confirmed, detailed steps expired, origin and missing receipt unexplained. Do not resend or synthesize a receipt. No newer traffic visible after Dec 18 04:32:28. Twilio fetched TwiML for the 04:32:27 inbound and recorded carrier delivery at 04:32:29. Recipient confirmation for this exchange remains separate. | Twilio message logs and local receipt hashes |
| 2026-12-19 | Recovery and service visibility | A fresh in-memory recovery image passed integrity checks, retained both attempts and all eight inbound records, and had SMS paused with no enrollments, challenges or reply contexts. Live SMS pause was off with no pending, submitting, unconfirmed or review items. The service logged 1200 minutes of uptime at 00:20:43 and scheduler activity followed at 00:21:26. The restricted launcher reported stopped but only three processes were visible and Task Scheduler was inaccessible. Treat host status as unknown until checked outside this shell. No stop, restart or send performed. | Local logs and storage review |
| 2026-12-18 | Stopped-host review at `f70084d1` with local changes | Headless service already stopped. At 19:29 CST SMS pause was off with zero pending receipts, unresolved attempts or inbound reviews. Both December attempts matched delivered receipts. Six November 20 receipts predate the November 25 attempt table commit (`60be0a8c`). The seventh delivery in the earlier Twilio count remains unexplained. API connection failed and console required sign-in. No replay or live restart. | Read-only local review |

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

**Independent provider controls**

Use desktop Stop Service first. Check both UI and headless processes with
`run_headless_service.py info` on the host. Record the active account, affected
services and previous permissions before changing anything. The options below
were reviewed on December 19, 2026. None was activated during the drill.

- [Twilio Messaging Geo Permissions](https://www.twilio.com/docs/messaging/guides/sms-geo-permissions) - clear affected destination regions in Messaging Geo Permissions, save and confirm. Check Canada and the US separately. Other enabled routes can still send. Verify account scope and inheritance. Restore only previously approved destinations after checking missed STOPs and outstanding receipts.
- [OpenAI project API keys](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform) - identify the MHM key under the correct project, edit permissions to Read Only and save to block model writes. Check for shared use and other keys. Restore prior permissions only after reconciliation.
- [Gmail app passwords](https://support.google.com/accounts/answer/185833) - if the SMTP sender uses a dedicated app password, remove that entry for emergency containment. Replacement requires a new password. Check IMAP dependencies. Review Sent in the SMTP account, separate from support mail.
- [Discord Developer Portal](https://support-dev.discord.com/hc/en-us/articles/6470840524311) - for emergency credential replacement, open the MHM application, Bot, Reset Token. Replace the deployment secret before restarting. Verify disconnect and check other webhook senders separately. This is disruptive, as is Gmail revocation.

**Remaining live checks**

- Keep the test destination pointing at production disabled. The sandbox API schedule passed. Verify customer-initiated scheduling through the Stripe portal separately. Test delayed and duplicate provider redelivery against an isolated receiver. Existing replay coverage uses local fixtures.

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
Record only the dated result and a redacted evidence reference above.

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

- [x] Core cross-user context, account-boundary, and concurrent-job regression batch passed (234 tests, 2026-12-01); complete the remaining isolated/manual scenarios in [AI isolation spec](../specs/ai-user-context-isolation.md) before release.

- [ ] Verify signup, login, recovery, session expiry, linking, unlinking, and recycled-number recovery.

- [x] Add private-memory inspection, correction, disablement, and deletion with derived-data cleanup; see [AI isolation spec](../specs/ai-user-context-isolation.md).

- [ ] Define retention, provider disclosures, administrator access, and redacted logging.

- [ ] Validate durable dispatch, idempotency, expiry, uncertain-send review, and provider spending procedures.

- [ ] Test consent, STOP/START, plan denial, failed payment, and cancellation at dispatch.

- [x] Encrypt newly created full and per-user backup artifacts with a separate Fernet key; `.env` remains excluded. Existing plaintext backups were not deleted or rewritten.

- [x] Configure `BACKUP_ENCRYPTION_KEY` and save an independent recovery copy; owner confirmation recorded 2026-12-03.

- [x] Isolated synthetic backup drill passed 2026-12-03: full `.mhmenc` artifact authenticated, contained no plaintext marker, and restored the matching marker to an isolated destination; per-user `.zip.enc` decrypted to a valid ZIP with matching user metadata and content. Temporary drill data was removed.

- [ ] Retrieve the key from the password manager in a fresh process and repeat the restore drill; decide how to migrate or expire historical plaintext backups.

- [x] Validate the selected backup and require a valid pre-restore safety backup; 44 backup behavior/helper tests passed, including fail-closed handling for invalid source, failed safety-backup creation, and invalid safety backup.

- [x] Run isolated restore drill: 55 files restored and verified in a temporary destination, then the destination was removed.

- [x] Rehearse restored account discovery and two backend service start, request and shutdown cycles with external workers mocked.
- [ ] Verify restored application startup with the actual scheduler, channel workers and gateway in an isolated deployment.

**M1 evidence and closure (updated 2026-12-03):** The owner reports the full
audit now passes. The targeted M1 isolation/recovery batch (234 tests) and
cache/retention/account behavior batch (45 tests) passed. After the backup
changes, 44 backup behavior/helper tests, targeted Ruff, Pyright, and a repeated
isolated restore drill passed. The drill verified 55 files. An AI-assisted
internal review of authentication/origin
checks, account scoping, memory revisions, cache invalidation, and deletion found
no cross-account exposure in those paths. It identified plaintext backups and
`.env` inclusion; new backups now exclude `.env`, but historical artifacts may
still contain secrets. The owner configured the backup key and saved a recovery
copy. A synthetic encrypted full-backup restore and per-user ZIP integrity check
passed on 2026-12-03 using the configured key. The owner then explicitly closed
M1, accepting as exceptions: retrieval from the independent recovery copy,
legacy plaintext backup migration or expiry, remaining manual isolation and
service-recovery scenarios, and a recorded owner privacy/security review. These
items remain visible and unverified; closure records the owner's risk decision,
not passing evidence.

**Backup encryption implementation (2026-12-03):** New full backups are
versioned Fernet-encrypted ZIP artifacts (`.mhmenc`); new per-user backups use
`.zip.enc`. Both use `BACKUP_ENCRYPTION_KEY`, separate from the optional Google
Health token key. The key remains the operator's responsibility to place in the
secret store and a password manager. The isolated synthetic encrypted restore
drill passed using the configured key; key recovery from the separately stored
copy remains unverified. Existing plaintext directories and `.zip` artifacts remain untouched;
a migration or expiry decision is still required.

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
