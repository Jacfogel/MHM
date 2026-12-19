# Twilio SMS account enrollment


> **File**: `specs/sms-twilio-pilot.md`
> **Implementation**: `communication/communication_channels/sms/`, `storage/sms_state.py`, `communication/reminders/reminder_dispatcher.py`, `communication/reminders/checkin_prompt_dispatcher.py`
> **Automated tests**: `tests/behavior/test_twilio_sms.py`, `tests/behavior/test_sms_simulation.py`
> **Setup**: [SMS_GUIDE.md](../communication/communication_channels/sms/SMS_GUIDE.md)

## Requirements

- Refreshing SMS connection status SHALL NOT grant consent on behalf of the user. A pending LINK instruction SHALL survive refresh while still eligible and awaiting verification for the same number. Changing the number or disconnecting SHALL clear pending verification and require fresh consent.

- Opening desktop controls SHALL NOT create SMS state. An explicit confirmation SHALL be required to pause or resume. A commit by another connection during resume confirmation SHALL leave the operator's resume unapplied. Neither action SHALL reset STOP or replay a command.
- Encrypted user backups SHALL preserve a paused recovery image when SMS storage exists. Recovery SHALL require an explicit request and a new directory. It SHALL retain duplicate protection and unresolved attempts, suppress known numbers and omit active enrollment, verification challenges and reply contexts. Ordinary restores SHALL NOT overwrite live SMS state.

- Desktop SMS history SHALL group retained attempts by creation day for the previous 14 complete local days. Daily distinct accounts count attempted recipients. Only receipts linked by provider ID contribute to delivered and failed totals. History SHALL reflect subsequent callbacks and deletion without a separate participant dataset.

- Desktop System Health SHALL show a read-only aggregate of local SMS pause state, enrollments, attempts, inbound review and provider receipts. Missing or unreadable state SHALL appear unavailable. Opening the report SHALL NOT initialize SMS storage or expose account or receipt identifiers in the SMS summary.

- Live mode SHALL require explicit enablement, Twilio credentials, a sending number, and an HTTPS origin. Simulation and live mode SHALL be mutually exclusive.
- Except for the configured pilot owner, SMS SHALL require the $20 CAD/month Discord + SMS tier (`subscription_status=active`, `subscription_plan=phone`, `billing_livemode=true`). The $10 CAD/month Discord tier SHALL NOT grant SMS. The phone tier SHALL include Discord. Trial accounts MAY use Email or Discord. Other complimentary, past-due, canceled, and trial accounts SHALL NOT send or invoke SMS business commands. Settings and delivery SHALL both enforce this rule.
- Only the active, explicitly comped account matching `SMS_OWNER_USER_ID` by trusted lookup ID MAY use SMS without payment. An empty setting SHALL disable this exception. Enrollment, consent, STOP, pause and account checks SHALL still apply. Billing and WhatsApp access SHALL remain unchanged.
- Website first-run setup and account delivery settings, and desktop channel management SHALL expose SMS with its paid-plan requirement. New accounts can select Email or Discord during the trial; SMS can be connected after an active paid phone-tier subscription is recorded. Selecting SMS SHALL NOT change subscription state.
- Each SMS account SHALL have an explicitly consenting, verified phone. Connection requires the owner to send a random, single-use LINK code from that phone through a signed webhook. Codes SHALL expire in 15 minutes, be stored only as hashes, and be scoped to the initiating authenticated account. The connection UI SHALL NOT send unsolicited verification texts.
- Enrollment SHALL enforce one phone per account and one account per phone. The saved account phone and active account status SHALL be rechecked for every operation. Outbound user IDs SHALL match the phone's enrolled account. Switching or disconnecting an enrollment SHALL clear its obsolete reply contexts and preserve opt-out and delivery-receipt history.
- STOP/START SHALL remain processable for enrolled numbers after paid access ends. Reconnection SHALL NOT clear a STOP opt-out. A downgraded account's saved SMS preference SHALL NOT bypass delivery enforcement.
- Webhooks SHALL validate the official Auth Token signature against the configured public URL, the account, and the receiving number before mutations. Invalid signatures SHALL return 403.
- A valid inbound message ID SHALL be claimed durably before business handling. Duplicate and concurrent deliveries SHALL NOT rerun the command, including after restart. Unconfirmed processing SHALL require manual inspection rather than replay.
- STOP/START SHALL commit the receipt, owner and local stop state in one transaction. A failed transaction SHALL return HTTP 503 and allow redelivery of the same ID. After commit, provider keyword confirmations SHALL NOT be duplicated. Stopped numbers SHALL NOT receive application texts.
- LINK proof verification and its receipt SHALL commit together. A failed write SHALL return 503 and leave the receipt retryable without extending the proof lifetime.
- A local SMS pause SHALL survive restart and block admission of new submissions without adding prompt contexts. Already admitted attempts MAY complete. Consent, LINK and delivery callbacks SHALL remain available. Eligible ordinary commands observed during pause SHALL be marked for review without execution or automatic replay. Resume SHALL preserve opt-outs and unresolved attempts.
- Task and check-in mutations SHALL use existing shared handlers. A single linked prompt MAY accept a short reply. Multiple or missing prompt contexts SHALL require an explicit target and SHALL NOT guess a task.
- Outbound submission SHALL return acceptance separately from delivery. Timeouts/server errors SHALL be unconfirmed and SHALL NOT trigger automatic resending. Signed callbacks SHALL record delivery states without late events regressing a terminal result.
- Authenticated SMS connection refresh SHALL return the signed-in account's unresolved outbound and inbound review counts plus up to 20 account-scoped submission summaries and 20 reply summaries with opaque reference, state, and last-updated timestamp. It SHALL NOT return message content, phone numbers, credentials, or records owned by another account. The website SHALL display those summaries as support references and SHALL NOT offer replay or self-resolution.
- The listener SHALL bind only to loopback, reject oversized/non-form requests and duplicate form fields, and avoid logging request bodies or credentials.

Operator review SHALL preserve unmatched submissions and callback-only receipts,
use read-only access and omit raw provider IDs, destinations and message content.
Unavailable evidence SHALL remain distinguishable from an empty history.

## Billing tier reconciliation

- Checkout SHALL accept only the named `discord` or `phone` plan and resolve its Price on the server. Prices SHALL be $10 and $20 CAD per month respectively.
- Before account lookup, Stripe snapshot events SHALL pass signature verification and carry a boolean `livemode` matching the configured live or test API key. Missing or unknown key modes and missing, malformed or mismatched event modes SHALL fail with HTTP 400.
- Signed billing events SHALL retrieve the current subscription and map its actual single-item Price to `subscription_plan`; requested metadata SHALL NOT grant SMS.
- Test-mode Stripe subscriptions SHALL NOT unlock real SMS. Public test-mode Checkout and Portal actions SHALL be disabled; local/provider test validation may still run.
- Unknown prices and malformed/multiple-item subscriptions SHALL NOT grant the phone tier. Subscription status SHALL still gate SMS delivery; trials remain ineligible for SMS even if a future phone plan is selected.
- Plan-specific Checkout idempotency keys SHALL prevent a Discord checkout request from returning a cached phone checkout, or vice versa.
- The dedicated hosted portal SHALL offer the two plans with prorated upgrades and period-end downgrades. Existing subscriptions SHALL NOT be changed automatically by catalog setup.

## Scenarios and evidence

- **Automated**: signed incoming `done` completes a test task, while replay does not run it twice.
- **Automated**: invalid signature/account/recipient does not run commands; actual loopback HTTP signature validation and lifecycle are tested.
- **Automated**: concurrent/restarted receipts, processing failures, STOP/START/HELP, late callbacks, uncertain sends, ambiguous targets, and check-in response routing.
- **Automated**: dispatch after entitlement loss and recovery, including replay of a previously processed START after a newer STOP (`test_sms_dispatch_requires_both_restored_access_and_fresh_start`).
- **Automated**: phone-bound, expiring, single-use enrollment proofs, account ownership conflicts, paid-plan enforcement, multi-account routing, revocation, and STOP after downgrade (`tests/behavior/test_sms_enrollment.py`).
- **Automated**: Authenticated connection refresh returns only the signed-in account's limited review summaries with no extra data (`test_authenticated_website_connection_and_trial_rejection` in `tests/behavior/test_sms_enrollment.py`). Storage isolation/cap and browser rendering have separate focused coverage.
- **Manual**: live carrier delivery, provider registration, a real check-in exchange, STOP/START on a phone, and HTTPS reverse-proxy configuration.

## Limits

Phone retention and account data controls follow [the messaging policy spec](messaging-quiet-hours-and-data-controls.md). A dedicated operator delivery-status UI remains unimplemented. Crash recovery trades automatic replay
for avoiding duplicate mutations. Simulator character chunks are not SMS encoding.
