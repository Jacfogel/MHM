# SMS: Twilio pilot and simulator


> **File**: `communication/communication_channels/sms/SMS_GUIDE.md`
> **Audience**: Developers and pilot operators
> **Purpose**: Configure, operate, and validate SMS simulation and the Twilio owner pilot

For shared delivery boundaries, see [COMMUNICATION_GUIDE.md](../../COMMUNICATION_GUIDE.md). Browser/gateway deployment is covered by [WEBSITE_GUIDE.md](../../../website/WEBSITE_GUIDE.md), and health OAuth/sync setup by [GOOGLE_HEALTH_GUIDE.md](../../../integrations/google_health/GOOGLE_HEALTH_GUIDE.md).

Participants need verified enrollment, consent and an active paid Discord + SMS plan.

For owner testing only, set `SMS_OWNER_USER_ID` in the service's local `.env` to the
internal ID of the active comped owner. Clear it to revoke access. Restart after
either change. This allows normal SMS commands and scheduled deliveries as well
as tests. Twilio fees, phone verification, STOP and pause controls still apply.
The exception does not change subscription status or enable WhatsApp.
The phone tier is $20 CAD/month and includes Discord; the $10 Discord tier does not include SMS. Test-mode Stripe subscriptions cannot unlock real SMS. Trial accounts can use Email or Discord. Complimentary, past-due, canceled, and trial accounts
cannot send SMS, even if an SMS preference was saved earlier.

## 1. Connect SMS

### 1.1. Operator configuration

Install the declared Twilio dependency in the project environment. Configure these
private `.env` fields, then restart MHM:

- `SMS_SIMULATION_ENABLED=false`
- `SMS_TWILIO_ENABLED=true`
- `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_PHONE_NUMBER`
- `SMS_PUBLIC_BASE_URL`: public HTTPS origin, with no path or query
- `SMS_WEBHOOK_PORT=8082`

Forward `/sms/incoming` and `/sms/status` on that origin to `http://127.0.0.1:8082`.
In Twilio's number configuration, set **A message comes in** to **POST**
`https://your-host/sms/incoming`. MHM supplies the status callback on each send.
Complete applicable Twilio sender/destination registration before enrolling users.
MHM and the HTTPS tunnel must remain running.

The former global pilot-account, pilot-phone, and pilot-consent settings are retired.
The existing owner's previously verified and approved phone/consent were migrated
into the account enrollment table. Billing eligibility is checked separately; migration
does not mark a complimentary account as paid.

### 1.2. Account connection

Website users can connect SMS in the first-run delivery step or Account > Delivery.
Desktop administrators can create new accounts with Email or Discord and use Channel Settings later.
After an active paid Discord + SMS plan is recorded, SMS becomes available in management
and in any unfinished website setup.

1. Enter the recipient's international mobile number and record explicit consent.
2. Select **Get connection code**.
3. From that phone, text the displayed `LINK <code>` to the MHM Twilio number.
4. Select **verify phone**. Website verification saves the enrollment immediately;
   desktop verification stages it until Channel Settings is saved.
5. Select SMS delivery and save. Connection alone does not redirect scheduled messages.

The code expires in 15 minutes, is phone/account-bound, and cannot be reused after
connection. Wait one minute before requesting another code. The server stores its
hash rather than the displayed secret. One phone can belong to only one account.
Disconnect SMS to revoke consent; opt-out and receipt history are retained. A stopped
number must send START to resume, even after reconnection.

## 2. Using SMS

- Send `sms status` to confirm the connection.
- A task reminder accepts `done`, `snooze`, `skip`, and the shared task-reply options.
- A check-in accepts its answers, including numeric answers.
- When multiple reminder contexts are open, a short reply takes no action. Use
  `complete task <task name or ID>` or `checkin <answer>` to make the target explicit.
- Send `STOP` to stop SMS and `START` to resume. MHM persists the opt-out locally.
  MHM commits the signed STOP/START receipt and consent change together. A storage
  failure returns HTTP 503. Check the provider's callback history for redelivery.
  If a STOP is unresolved, pause outbound SMS until the latest consent state is
  reconciled. Do not assume automatic redelivery or replay an older START over a
  later STOP. This retry rule applies only to rolled-back consent changes.
  Twilio owns keyword confirmations, including `HELP`; MHM does not send duplicates.
  SMS stop words such as bare `CANCEL` belong to the provider. Use `cancel checkin`
  to cancel a check-in. [Twilio keyword behavior](https://www.twilio.com/docs/messaging/tutorials/advanced-opt-out)

All SMS is plain text. Twilio handles actual GSM-7/UCS-2 segmentation and billing;
MHM submits a message once rather than sending character chunks as separate texts.
Outbound messages above 1,600 characters are rejected before submission. Incoming
command responses are shortened to fit. Simulated chunks do not predict billing.

## 3. Delivery and recovery

### 3.1. Operator pause and uncertain-send recovery

In Admin > System Health Check choose **Pause or resume local SMS**. Confirm
the operation shown. No is the default. The control requires an existing
database. A concurrent database commit during resume confirmation cancels
the resume. Review current activity before trying again. This affects only
the local database. Follow the reconciliation steps below before resuming.
For replacement hosts, use the [offline recovery drill](../../../development_docs/BACKUP_GUIDE.md).

The SMS history tab shows the previous 14 complete local days, newest first.
Each account counts once per day with an attempt. Unresolved means submitting
or unconfirmed. Failed receipts include undelivered and canceled messages.
Late callbacks update the original attempt day. Historical counts reflect
retained data across all accounts, so they can decrease after deletion.
Use the System and SMS tab for current-day incidents and older unresolved work.

Open **Admin > System Health Check > System and SMS** in the desktop manager
started by `run_mhm.py`. Reopen to refresh. The SMS section reads the manager's
configured data directory. Confirm the service uses the same directory.
Submitting attempts may still be in flight. Attempts and receipts can describe
the same message, so do not add them together. A local pause indicator does
not confirm provider connectivity. If unavailable, verify the directory and
database access before drawing conclusions about pending work.

#### Local SMS-only pause

Run this in PowerShell from the project root with the service's environment and
data directory. Confirm the database path on the first status check. Use this
only after every sender sharing that database runs the updated transport.

```powershell
function Invoke-MhmSmsControl {
    param([ValidateSet('status','pause','resume')][string]$Action = 'status')
    @'
import json
import sys
from storage.runtime_state_storage import get_runtime_state_path
from storage.sms_state import SmsState

path = get_runtime_state_path("sms_state.sqlite3")
if not path.is_file():
    raise SystemExit("SMS database missing. Check the service data directory.")
state = SmsState(path)
action = sys.argv[1]
if action in ("pause", "resume"):
    state.set_outbound_paused(action == "pause")
print(path)
print(json.dumps(state.outbound_pause_status(), indent=2))
'@ | .\.venv\Scripts\python.exe - $Action
    if ($LASTEXITCODE -ne 0) { throw "SMS state unknown. Use the emergency procedure." }
}
Invoke-MhmSmsControl status
```

1. Run `Invoke-MhmSmsControl pause`, then `Invoke-MhmSmsControl status`. Record
   the time and confirm `paused` is true. The flag persists across restarts.
2. Previously admitted submissions can still reach Twilio. Recheck `submitting`
   and `unconfirmed`, follow the reconciliation steps below and verify provider
   history. Zero counts alone cannot prove that other deployments are stopped.
3. STOP, START, LINK and delivery callbacks remain active. New ordinary commands
   seen while paused are held for manual review without saving their text or
   running them. There is no automatic command replay. Check any command already
   in progress when the pause began. Discord and the website can remain online.
4. After reconciliation and authorization to resume, run
   `Invoke-MhmSmsControl resume`, then `Invoke-MhmSmsControl status`. Confirm
   `paused` is false. Review overdue reminders and verify one new authorized
   delivery. Resume leaves recipient opt-outs and unresolved attempts intact.

#### Owner timeout rehearsal

The rehearsal script is local and excluded from Git.

With approval for one paid text, leave the normal callback listener running.
Check the owner number and Twilio history for missed STOP requests first.
From the project root in the virtual environment run once:

```powershell
python -m scripts.run_sms_timeout --send-one-owner-sms
python -m storage.sms_state --summary
```

The standalone sender checks the configured owner, queue and Twilio sender.
It submits one text through the pilot transport, then simulates losing the
response. Expect an uncertainty warning. The operator process retains the
actual acknowledgement separately and reconciles that exact attempt by ID.
If the provider truly times out there is no receipt to apply. Do not rerun.
Check Twilio history, local receipts and the owner's phone independently.
Record simulated response loss separately from a real network outage.

#### Emergency whole-service pause

For the current single-process local deployment, stop outbound work by stopping
the whole headless service. From the project root, with the project environment
active, run:

```powershell
python run_headless_service.py status
python run_headless_service.py stop
python run_headless_service.py status
```

Record the local time when the stop was requested and when `status` confirms the
service is stopped. If the service cannot be confirmed stopped, treat outbound
delivery as still active. Stop any other MHM instance that shares the provider
account before considering the pause complete. This procedure also stops the
website gateway and Discord bot; it is an emergency whole-service pause, not a
per-channel switch. For a UI-managed service, use its Stop Service control and
confirm stopped state in the UI. Do not start a second service to investigate.

For a read-only review across all accounts on the service host, run:

```powershell
.\.venv\Scripts\python.exe -m storage.sms_state --summary
.\.venv\Scripts\python.exe -m storage.sms_state
```

Capture the timestamped summary before stopping, after shutdown and after
restart with SMS paused. Confirm `paused` is 1 before releasing any hold.
Compare pending, submitting, unconfirmed and inbound review counts separately.
An unmatched delivery callback cannot resolve a timeout by timing alone.
The summary proves only local storage state. Verify service shutdown and
provider activity independently. The second command shows individual records.

Unavailable evidence causes a nonzero exit. An empty list means no retained rows.
Compare each reference privately with the first 16 hexadecimal characters
of SHA-256 over the exact Twilio message SID (UTF-8). A missing reference
means no ID was recorded. Receipt times are local update times. A receipt
without an attempt can predate tracking or arrive before the send returns.
Check the provider account, sender, direction, time zone and retention window
before classifying a discrepancy. Never resend based on a missing match.

If the website is reachable before the pause, use Account > Delivery to note the
account's unresolved references. Once the whole service is stopped, inspect the
same account from the service host through the storage API. Use the same project
environment and data directory as the stopped service. Set `$mhmUserId` to the
internal ID of the account under review.

```powershell
$mhmUserId = 'INTERNAL_USER_ID'
@'
import json
import sys

from storage.runtime_state_storage import get_runtime_state_path
from storage.sms_state import SmsState

path = get_runtime_state_path("sms_state.sqlite3")
if not path.is_file():
    raise SystemExit("SMS state database unavailable. Check the service data directory.")
print(json.dumps(SmsState(path).delivery_health(sys.argv[1]), indent=2))
'@ | python - $mhmUserId
```

The summary shows counts and up to 20 references of each kind. Use the account's
authorized SMS export through `SmsState.export_user` if you need older attempts
or the provider ID. For each `submitting` or `unconfirmed` attempt, compare the
timestamp and any provider ID with provider message history, then inspect any
corresponding saved task or check-in. Leave an ambiguous outcome under review.
Use `finish_delivery_attempt` to record a confirmed acceptance or rejection.
This updates the stored attempt without submitting another message. Reconcile
the provider record and saved MHM state before repeating any action.

For a whole-service pause, resume only after the cause is understood, each unresolved attempt has a
recorded disposition or remains explicitly under review, and the operator has
confirmed which accounts and channels may send. Check for reminders that became
overdue while paused; the scheduler may deliver them late after recovery. Start
the existing service once with `python run_headless_service.py start`, then
confirm `status`; review the first subsequent delivery and provider receipt
before treating recovery as complete. Keep recipient STOP state intact.

This runbook documents the local host procedure only. Before a pilot, record and
exercise the exact provider-console outbound pause control for each enabled
provider, including alert recipients and any other running deployment. A
provider-side control is required if the local service cannot be stopped or its
state cannot be confirmed. Do not mark the M2 pause gate complete until the live
exercise is recorded in [MULTI_USER_ROADMAP.md](../../../development_docs/MULTI_USER_ROADMAP.md).

Provider acceptance is not handset delivery. Twilio IDs and signed status callbacks
are stored in `BASE_DATA_DIR/sms_state.sqlite3`. Terminal delivery states are not
replaced by late queued/sent events. [Twilio status definitions](https://www.twilio.com/docs/messaging/api/message-resource)

Inbound IDs are claimed transactionally before commands run. Duplicate or concurrent
webhook requests, including after restart, cannot run that command again. A crash
between claiming and finishing can leave an action unprocessed or unconfirmed:
check the task/check-in before retrying manually. Receipts marked `needs_review`,
`processing`, or `reply_unconfirmed` need operator review; they are never replayed
automatically. This favors preventing duplicate mutations over automatic recovery.

If an outgoing API call times out or returns a server error, acceptance is reported
as `unconfirmed`, suppressing automatic resend. Inspect Twilio message history before
sending another copy. A timeout without a returned message ID may require matching
by time and recipient in Twilio. Provider rejections show a safe numeric error code.

The state database retains receipt IDs, statuses, opt-outs, recipient numbers, and
prompt references; no message bodies or credentials are stored there. Existing
shared conversation/task storage still applies. Keep this file across restarts and
back it up with application data. Deleting it removes deduplication and stop history.
Terminal outgoing details and completed inbound account attribution expire after 90 days during activity, export, or maintenance; unresolved records remain for review. Unlinked inbound IDs retain replay protection. Website exports include attributed records, and account deletion clears enrollments, contexts and account associations. A stopped number retains only a suppression digest after deletion. Connection refresh shows account-scoped recovery counts. Do not run two
live MHM instances against separate databases for the same Twilio account/number.

Before each provider call, storage records a `delivery_attempts` entry with the
account, a random attempt ID, timestamps, state, and any returned provider ID.
It never stores message text, credentials, connection tokens or phone numbers.
`submitting` survives interruption; `unconfirmed` survives a timeout without a
provider ID. Neither is replayed automatically. Account > Delivery and setup
connection refresh show account-scoped review counts, STOP status, and up to 20
unresolved record references with state and update time. The user can share a
reference with support; the list excludes message content and phone numbers and
does not resolve or replay records. Several records may belong to one
interaction. Account exports include attempt details for operator
investigation; check the provider and saved task/check-in before repeating a
change. Through the storage API, an operator may mark an inspected
attempt `accepted` or `rejected` with `finish_delivery_attempt`; this only records
the finding and never sends a message. Do not guess an outcome from elapsed time.
Resolved attempts expire after 90 days; unresolved attempts remain for review.

If phone verification succeeds but its browser response is lost, refresh the
connection or repeat verification. An existing matching connection is reported
without refreshing consent timestamps. It still requires an active account and
eligible paid plan; disconnection and STOP cannot be bypassed by retrying.

### 3.2. Controlled recovery rehearsal

Use isolated account data, a fixture recipient, and mocked provider clients for
fault injection. Keep the same SMS state database across stop and resume.

1. Simulate provider acceptance followed by a timeout before MHM receives the
   provider ID. Confirm one provider submission and an `unconfirmed` reference.
   Stop the listener, confirm outbound is blocked, and verify the account's
   references using the offline command above. Reconcile an inspected outcome,
   restart, and confirm the original submission stays out of the send path.
2. Send the same signed inbound ID twice and again after restart. Confirm one
   command execution. For a separate explicit send, deliver its signed
   `delivered` callback before `queued` and confirm the terminal status remains.
   Check that STOP blocks outbound and START clears opt-out.
3. Advance past email and SMS code expiry. Check that the old codes fail and
   newly issued codes allow sign-in and verified connection to resume.
4. Reconcile signed billing updates with the provider's current subscription.
   Check late failure after recovery, late payment after cancellation, and a
   paid downgrade from Discord + SMS to Discord. Confirm the canceled or
   downgraded account cannot send SMS.

Record the version, environment, observed send counts, recovery references,
and any outstanding records in the [M2 checklist](../../../development_docs/MULTI_USER_ROADMAP.md#11-m2-live-operational-checklist).
For the provider-console exercise, record the alert threshold, whether it is
alert-only or enforced, recipients, review cadence, and the exact outbound pause
control. Confirm the pause blocks new submissions and verify the first receipt
after controlled resume.

## 4. Simulation

Set `SMS_TWILIO_ENABLED=false`, `SMS_SIMULATION_ENABLED=true`, and restart.
Simulator tests explicitly disable live Twilio mode regardless of the host `.env`;
they must never start the live listener or contact the provider. The
`SmsBot` development API supports `await bot.initialize()`,
`await bot.send_message(number, text)`, and `await bot.simulate_incoming(number, text)`.
Captured messages are in `bot.outbox`; they are volatile and never delivered.
Simulated inbound commands **can save real changes**, so use isolated test accounts.
Local simulated input is rejected when live transport is attached.

## 5. Validation and expansion

Automated tests use the real signature validator, SQLite state, shared task completion,
and a loopback HTTP listener with mocked paid API calls. They do not establish live
carrier delivery. Before enabling regular reminders, verify one outbound text, a task
reply, a check-in, STOP/START, and the Twilio delivery callback from your own phone.

Owner pilot evidence (2026-11-20): the connection test and `sms status` response
were delivered to the owner's phone. MHM accepted the signed inbound reply and
stored the signed delivery callbacks through the HTTPS tunnel. Scheduled reminders
remain on Discord. A later live task reminder accepted `done`, completed the labeled
test task, and cleared its reply context. STOP persisted the opt-out and blocked a
production-transport test before any Twilio API submission; START cleared it and
a final text received a delivered callback. The owner confirmed both provider
keyword confirmations. `start checkin` correctly refused a second completed
check-in that day, preserving history. A full SMS question/answer/save exchange
remains unverified until the next eligible check-in.

Before enrolling additional people, validate provider registration and live delivery for their destinations. Automated multi-account tests do not establish carrier delivery.

Run with the project environment active:

```powershell
python -m pytest tests/behavior/test_twilio_sms.py tests/behavior/test_sms_simulation.py -q
```
