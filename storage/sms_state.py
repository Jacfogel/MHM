"""Transactional SMS receipts and opt-outs. No message bodies or credentials."""

import sqlite3
import hashlib
import os
import secrets
from datetime import timedelta

from core.error_handling import DataError, handle_errors
from contextlib import closing, contextmanager

from storage.runtime_state_storage import get_runtime_state_path
from core.time_utilities import DATE_ONLY, now_timestamp_full, now_datetime_full, format_timestamp, TIMESTAMP_FULL


def sms_daily_activity(path=None) -> list[dict[str, int | str]] | None:
    """Summarize the previous 14 complete local days without persisting analytics."""
    try:
        source = get_runtime_state_path(path or "sms_state.sqlite3").resolve()
        if not source.is_file():
            return None
        end = now_datetime_full().replace(hour=0, minute=0, second=0, microsecond=0)
        start = end - timedelta(days=14)
        bounds = (format_timestamp(start, TIMESTAMP_FULL), format_timestamp(end, TIMESTAMP_FULL))
        # Group by submission day even when provider callbacks arrive later.
        with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
            db.row_factory = sqlite3.Row
            rows = db.execute("""
                SELECT substr(a.created, 1, 10) AS day,
                       COUNT(*) AS attempts,
                       COUNT(DISTINCT a.user_id) AS accounts,
                       SUM(a.state='accepted') AS accepted,
                       SUM(a.state='rejected') AS rejected,
                       SUM(a.state IN ('submitting', 'unconfirmed')) AS unresolved,
                       COUNT(DISTINCT CASE WHEN o.status='delivered' THEN o.sid END) AS delivered,
                       COUNT(DISTINCT CASE WHEN o.status IN ('failed','undelivered','canceled')
                                           THEN o.sid END) AS failed
                FROM delivery_attempts a
                LEFT JOIN outbound o ON a.provider_id <> '' AND a.provider_id=o.sid
                WHERE a.created >= ? AND a.created < ?
                GROUP BY substr(a.created, 1, 10)
            """, bounds)
            by_day = {row["day"]: dict(row) for row in rows}
        result = []
        for offset in range(14):
            day = format_timestamp(start + timedelta(days=offset), DATE_ONLY)
            result.append(by_day.get(day, {"day": day, "attempts": 0}))
        return result
    except (OSError, sqlite3.Error):
        return None


_OPERATOR_TOTALS = """
SELECT EXISTS(SELECT 1 FROM outbound_pause WHERE id=1) AS paused,
  (SELECT COUNT(*) FROM enrollments) AS enrolled,
  (SELECT COUNT(*) FROM inbound WHERE state IN
    ('processing','needs_review','reply_unconfirmed')) AS inbound_review,
  (SELECT COUNT(*) FROM outbound WHERE status='delivered') AS delivered,
  (SELECT COUNT(*) FROM outbound WHERE status IN
    ('failed','undelivered','canceled')) AS failed,
  (SELECT COUNT(*) FROM outbound WHERE status NOT IN
    ('failed','undelivered','canceled','delivered')) AS pending,
  COUNT(CASE WHEN state='submitting' THEN 1 END) AS submitting,
  COUNT(CASE WHEN state='unconfirmed' THEN 1 END) AS unconfirmed,
  COUNT(CASE WHEN state='rejected' THEN 1 END) AS rejected
FROM delivery_attempts
"""


def sms_delivery_review(path=None) -> list[dict] | None:
    """Pair retained attempts and receipts without modifying state or exposing SIDs."""
    try:
        source = get_runtime_state_path(path or "sms_state.sqlite3").resolve()
        with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
            # Include both callback-only receipts and attempts lacking a callback.
            rows = db.execute("""
                SELECT a.created, a.state, o.updated, o.status,
                       COALESCE(o.sid, a.provider_id)
                FROM delivery_attempts a
                FULL OUTER JOIN outbound o ON a.provider_id = o.sid AND a.provider_id <> ''
                ORDER BY COALESCE(a.created, o.updated)
            """)
            return [
                {
                    "attempt_time": created,
                    "attempt": state,
                    "receipt_time": updated,
                    "receipt": status,
                    "reference": hashlib.sha256(sid.encode()).hexdigest()[:16] if sid else None,
                }
                for created, state, updated, status, sid in rows
            ]
    except (OSError, sqlite3.Error, AttributeError):
        return None


def sms_operator_snapshot(path=None) -> dict[str, int] | None:
    """Read retained totals without initializing, migrating or pruning SMS state."""
    try:
        source = get_runtime_state_path(path or "sms_state.sqlite3").resolve()
        if not source.is_file():
            return None
        # One statement gives consistent totals even as callbacks arrive.
        with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
            db.row_factory = sqlite3.Row
            return dict(db.execute(_OPERATOR_TOTALS).fetchone())
    except (OSError, sqlite3.Error):
        # Never present an inaccessible or outdated database as a clean queue.
        return None


@handle_errors("confirming local SMS control", default_return="unavailable", retry_after_recovery=False)
def change_sms_pause(confirm) -> str:
    """Ask for authorization without a write lock and reject stale resume decisions."""
    source = get_runtime_state_path("sms_state.sqlite3")
    if source.is_symlink() or not source.is_file():
        return "unavailable"
    original = source.stat()
    # mode=rw will not create a new database if the service directory is wrong.
    with closing(sqlite3.connect(source.resolve().as_uri() + "?mode=rw", uri=True, timeout=1)) as db:
        db.row_factory = sqlite3.Row
        version = db.execute("PRAGMA data_version").fetchone()[0]
        totals = dict(db.execute(_OPERATOR_TOTALS).fetchone())
        resuming = bool(totals["paused"])
        if confirm(totals) is not True:
            return "canceled"
        with db:
            db.execute("BEGIN IMMEDIATE")
            if not os.path.samestat(original, source.stat()):
                return "unavailable"
            if resuming:
                if db.execute("PRAGMA data_version").fetchone()[0] != version:
                    return "changed"
                db.execute("DELETE FROM outbound_pause WHERE id=1")
                return "resumed"
            # New traffic while confirming an emergency pause must not block it.
            db.execute("INSERT OR IGNORE INTO outbound_pause VALUES (1, ?)", (now_timestamp_full(),))
            return "paused"


_SMS_SCHEMA = """
CREATE TABLE IF NOT EXISTS enrollments (
    phone TEXT PRIMARY KEY, user_id TEXT UNIQUE NOT NULL,
    consent_at TEXT NOT NULL, verified_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS enrollment_challenges (
    digest TEXT PRIMARY KEY, phone TEXT NOT NULL, owner TEXT NOT NULL,
    created TEXT NOT NULL, expires TEXT NOT NULL, verified INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS inbound (
    sid TEXT PRIMARY KEY, state TEXT NOT NULL, updated TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS optouts (
    phone TEXT PRIMARY KEY, stopped INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS suppression_keys (digest TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS outbound (
    sid TEXT PRIMARY KEY, status TEXT NOT NULL, error TEXT NOT NULL,
    updated TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS receipt_owners (
    sid TEXT NOT NULL, direction TEXT NOT NULL, user_id TEXT NOT NULL,
    PRIMARY KEY(sid, direction));
CREATE TABLE IF NOT EXISTS user_phones (
    user_id TEXT NOT NULL, phone TEXT NOT NULL, PRIMARY KEY(user_id, phone));
CREATE TABLE IF NOT EXISTS contexts (
    phone TEXT NOT NULL, kind TEXT NOT NULL, task_id TEXT NOT NULL,
    PRIMARY KEY(phone, kind, task_id));
CREATE TABLE IF NOT EXISTS outbound_pause (
    id INTEGER PRIMARY KEY CHECK (id = 1), paused_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS delivery_attempts (
    id TEXT PRIMARY KEY, user_id TEXT NOT NULL, state TEXT NOT NULL,
    provider_id TEXT NOT NULL DEFAULT '', created TEXT NOT NULL,
    updated TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS delivery_attempts_user_state
    ON delivery_attempts(user_id, state);
"""


@handle_errors("preparing SMS recovery data", user_friendly=False, re_raise=True, retry_after_recovery=False)
def sms_recovery_snapshot() -> bytes | None:
    """Build a paused, consent-free database in memory from one committed read."""
    source = get_runtime_state_path("sms_state.sqlite3")
    if source.is_symlink():
        raise DataError("SMS recovery requires a local database file.")
    try:
        source.stat()
    except FileNotFoundError:
        return None
    uri = source.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True, timeout=3)) as live, closing(
        sqlite3.connect(":memory:")
    ) as copy:
        live.execute("BEGIN")
        if live.execute("PRAGMA quick_check").fetchall() != [("ok",)]:
            raise DataError("SMS database integrity check failed.")
        copy.executescript(_SMS_SCHEMA)
        # Copy only replay protection and recovery records. No challenge, reply
        # context, active routing, raw phone or previous START authorizes a send.
        copy.executemany(
            "INSERT INTO inbound (sid,state,updated) VALUES (?,?,?)",
            live.execute("SELECT sid,state,updated FROM inbound"),
        )
        copy.executemany(
            "INSERT INTO outbound (sid,status,error,updated) VALUES (?,?,?,?)",
            live.execute("SELECT sid,status,error,updated FROM outbound"),
        )
        copy.executemany(
            "INSERT INTO receipt_owners (sid,direction,user_id) VALUES (?,?,?)",
            live.execute("SELECT sid,direction,user_id FROM receipt_owners"),
        )
        copy.executemany(
            "INSERT INTO delivery_attempts (id,user_id,state,provider_id,created,updated) "
            "VALUES (?,?,?,?,?,?)",
            live.execute("SELECT id,user_id,state,provider_id,created,updated FROM delivery_attempts"),
        )
        copy.executemany(
            "INSERT INTO suppression_keys (digest) VALUES (?)",
            live.execute("SELECT digest FROM suppression_keys"),
        )
        # Suppress every known number, including those active at snapshot time.
        # Provider events newer than this backup must be reconciled separately.
        phones = live.execute("""
            SELECT phone FROM enrollments UNION SELECT phone FROM optouts
            UNION SELECT phone FROM user_phones
        """)
        copy.executemany(
            "INSERT OR IGNORE INTO suppression_keys VALUES (?)",
            ((hashlib.sha256(phone.encode()).hexdigest(),) for (phone,) in phones),
        )
        copy.execute("INSERT INTO outbound_pause VALUES (1, ?)", (now_timestamp_full(),))
        copy.commit()
        # Reject an unsafe image before the archive is written. Restore still
        # validates the stored bytes independently.
        payload = copy.serialize()
        if not valid_sms_recovery_snapshot(payload):
            raise DataError("SMS recovery snapshot failed validation.")
        return payload


def valid_sms_recovery_snapshot(payload: bytes) -> bool:
    """Reject corrupt snapshots and any image capable of restoring active consent."""
    try:
        with closing(sqlite3.connect(":memory:")) as db:
            db.deserialize(payload)
            db.execute("PRAGMA trusted_schema=OFF")
            db.execute("PRAGMA query_only=ON")
            if db.execute("PRAGMA quick_check").fetchall() != [("ok",)]:
                return False
            with closing(sqlite3.connect(":memory:")) as expected:
                expected.executescript(_SMS_SCHEMA)
                schema = "SELECT type,name,sql FROM sqlite_schema ORDER BY type,name"
                if db.execute(schema).fetchall() != expected.execute(schema).fetchall():
                    return False
            return bool(db.execute("""
                SELECT EXISTS(SELECT 1 FROM outbound_pause WHERE id=1)
                  AND NOT EXISTS(SELECT 1 FROM enrollments)
                  AND NOT EXISTS(SELECT 1 FROM enrollment_challenges)
                  AND NOT EXISTS(SELECT 1 FROM contexts)
                  AND NOT EXISTS(SELECT 1 FROM user_phones)
                  AND NOT EXISTS(SELECT 1 FROM optouts)
            """).fetchone()[0])
    except (sqlite3.Error, ValueError, MemoryError):
        return False


class SmsState:
    """Durable claim-before-mutation receipts; a crash never replays a command."""

    @handle_errors("SMS state __init__", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def __init__(self, path=None):
        """Open the SMS state database and create its receipt tables."""
        self.path = get_runtime_state_path(path or "sms_state.sqlite3")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as db:
            db.executescript(_SMS_SCHEMA)
            db.execute("INSERT OR IGNORE INTO user_phones SELECT user_id, phone FROM enrollments")

    @contextmanager
    # error_handling_exclude: generator transaction errors propagate to decorated storage operations; never swallow rollback failures.
    def connection(self):
        """Commit a successful transaction, roll back failures, and always close the connection."""
        db = sqlite3.connect(self.path, timeout=10)
        try:
            with db:
                yield db
        finally:
            db.close()

    @handle_errors("SMS state claim", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def claim(self, sid, user_id="", *, consent_change: tuple[str, bool] | None = None):
        """Claim an ID once, committing any STOP/START change with its receipt."""
        self.cleanup_retention()
        with self.connection() as db:
            # Consent is entirely local. A failed write must leave the ID retryable.
            status = "handled" if consent_change is not None else "processing"
            result = db.execute("INSERT OR IGNORE INTO inbound VALUES (?, ?, ?)", (sid, status, now_timestamp_full()))
            if result.rowcount != 1:
                return False
            if user_id:
                db.execute("INSERT OR IGNORE INTO receipt_owners VALUES (?, 'inbound', ?)", (sid, user_id))
            if consent_change is not None:
                self._write_stopped(db, *consent_change)
            return True

    @handle_errors("SMS state finish", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def finish(self, sid, state):
        """Record the final handling outcome without allowing a command replay."""
        with self.connection() as db:
            db.execute("UPDATE inbound SET state=?, updated=? WHERE sid=?", (state, now_timestamp_full(), sid))

    @handle_errors("SMS state stopped", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def stopped(self, phone):
        """Return the durable opt-out flag; propagate storage failures to block sending."""
        with self.connection() as db:
            row = db.execute("SELECT stopped FROM optouts WHERE phone=?", (phone,)).fetchone()
            suppressed = db.execute("SELECT 1 FROM suppression_keys WHERE digest=?", (hashlib.sha256(phone.encode()).hexdigest(),)).fetchone()
            return bool((row and row[0]) or suppressed)

    @handle_errors("SMS state set_stopped", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def set_stopped(self, phone, stopped):
        """Persist the recipient opt-out state before further messages are allowed."""
        with self.connection() as db:
            self._write_stopped(db, phone, stopped)

    @staticmethod
    @handle_errors("writing SMS opt-out", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def _write_stopped(db, phone, stopped):
        """Update the phone and its suppression key in the caller's transaction."""
        db.execute("INSERT OR REPLACE INTO optouts VALUES (?, ?)", (phone, int(stopped)))
        if not stopped:
            db.execute("DELETE FROM suppression_keys WHERE digest=?", (hashlib.sha256(phone.encode()).hexdigest(),))

    @handle_errors("SMS state record_outbound", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def record_outbound(self, sid, status, error="", user_id=""):
        """Record provider acceptance without overwriting an earlier status callback."""
        self.cleanup_retention()
        with self.connection() as db:
            db.execute("INSERT OR IGNORE INTO outbound VALUES (?, ?, ?, ?)", (sid, status, error, now_timestamp_full()))
            if user_id:
                db.execute("INSERT OR IGNORE INTO receipt_owners VALUES (?, 'outbound', ?)", (sid, user_id))

    @handle_errors("SMS state update_status", user_friendly=False, re_raise=True, retry_after_recovery=False)
    # devtools: intentional[duplicate-functions]: provider-delivery-state-progression
    def update_status(self, sid, status, error=""):
        """Apply a known delivery state without regressing a terminal status."""
        ranks = {"accepted": 0, "queued": 1, "sending": 2, "sent": 3,
                 "delivered": 4, "undelivered": 4, "failed": 4, "canceled": 4}
        if status not in ranks:
            return False
        with self.connection() as db:
            # Serialize the read and write across independent callback workers.
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT status FROM outbound WHERE sid=?", (sid,)).fetchone()
            if not row:
                db.execute("INSERT INTO outbound VALUES (?, ?, ?, ?)", (sid, status, error, now_timestamp_full()))
                return True
            if ranks.get(row[0], 0) >= 4 or ranks[status] < ranks.get(row[0], 0):
                return False
            db.execute("UPDATE outbound SET status=?, error=?, updated=? WHERE sid=?", (status, error, now_timestamp_full(), sid))
            return True

    @handle_errors("changing outbound pause", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def set_outbound_paused(self, paused: bool):
        """Block new submissions in this channel database without touching consent."""
        if not isinstance(paused, bool):
            raise DataError("Pause state must be a boolean.")
        with self.connection() as db:
            if paused:
                db.execute("INSERT OR IGNORE INTO outbound_pause VALUES (1, ?)", (now_timestamp_full(),))
            else:
                db.execute("DELETE FROM outbound_pause WHERE id=1")

    @handle_errors("reading outbound pause", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def outbound_pause_status(self):
        """Return the pause timestamp and unresolved counts without exposing accounts."""
        with self.connection() as db:
            paused_at, submitting, unconfirmed = db.execute("""
                SELECT (SELECT paused_at FROM outbound_pause WHERE id=1),
                       COUNT(CASE WHEN state='submitting' THEN 1 END),
                       COUNT(CASE WHEN state='unconfirmed' THEN 1 END)
                FROM delivery_attempts
            """).fetchone()
            return {"paused": paused_at is not None, "paused_at": paused_at,
                    "submitting": submitting, "unconfirmed": unconfirmed}

    @handle_errors("recording phone submission attempt", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def begin_delivery_attempt(self, user_id):
        """Persist uncertainty before the provider call, including across restart."""
        if not user_id:
            raise DataError("A phone submission requires an account identity.")
        identifier = secrets.token_hex(16)
        stamp = now_timestamp_full()
        with self.connection() as db:
            # Admission and pause are ordered by SQLite, including across processes.
            result = db.execute("""
                INSERT INTO delivery_attempts
                SELECT ?, ?, 'submitting', '', ?, ?
                WHERE NOT EXISTS (SELECT 1 FROM outbound_pause)
            """, (identifier, user_id, stamp, stamp))
            if result.rowcount != 1:
                return None
        return identifier

    @handle_errors("finishing phone submission attempt", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def finish_delivery_attempt(self, identifier, state, provider_id=""):
        """Record submission outcome; this never authorizes a resend."""
        if state not in {"accepted", "rejected", "unconfirmed"}:
            raise DataError("Unknown phone submission outcome.")
        with self.connection() as db:
            db.execute("UPDATE delivery_attempts SET state=?, provider_id=?, updated=? WHERE id=?", (state, provider_id, now_timestamp_full(), identifier))

    @handle_errors("reading account phone delivery health", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def delivery_health(self, user_id):
        """Return account-scoped review counts and safe references, never message content."""
        with self.connection() as db:
            attempts = db.execute("SELECT COUNT(*) FROM delivery_attempts WHERE user_id=? AND state IN ('submitting','unconfirmed')", (user_id,)).fetchone()[0]
            inbound = db.execute("SELECT COUNT(*) FROM inbound i JOIN receipt_owners o ON o.sid=i.sid AND o.direction='inbound' WHERE o.user_id=? AND i.state IN ('processing','needs_review','reply_unconfirmed')", (user_id,)).fetchone()[0]
            attempt_rows = db.execute(
                "SELECT id, state, updated FROM delivery_attempts "
                "WHERE user_id=? AND state IN ('submitting','unconfirmed') "
                "ORDER BY updated DESC LIMIT 20",
                (user_id,),
            ).fetchall()
            inbound_rows = db.execute(
                "SELECT i.sid, i.state, i.updated FROM inbound i "
                "JOIN receipt_owners o ON o.sid=i.sid AND o.direction='inbound' "
                "WHERE o.user_id=? AND i.state IN ('processing','needs_review','reply_unconfirmed') "
                "ORDER BY i.updated DESC LIMIT 20",
                (user_id,),
            ).fetchall()
        return {
            "unresolved_attempts": attempts,
            "inbound_needing_review": inbound,
            "attempt_reviews": [
                {"reference": row[0], "state": row[1], "updated": row[2]}
                for row in attempt_rows
            ],
            "inbound_reviews": [
                {"reference": row[0], "state": row[1], "updated": row[2]}
                for row in inbound_rows
            ],
        }

    @handle_errors("SMS state add_context", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def add_context(self, phone, kind, task_id=""):
        """Remember a possible task or check-in target before submitting its prompt."""
        with self.connection() as db:
            db.execute("INSERT OR IGNORE INTO contexts VALUES (?, ?, ?)", (phone, kind, task_id))

    @handle_errors("SMS state contexts", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def contexts(self, phone):
        """Read the possible prompt targets; never treat read failures as an empty list."""
        with self.connection() as db:
            return db.execute("SELECT kind, task_id FROM contexts WHERE phone=?", (phone,)).fetchall()

    @handle_errors("SMS state clear_context", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def clear_context(self, phone, kind, task_id):
        """Remove only the prompt context whose completion was confirmed."""
        with self.connection() as db:
            db.execute("DELETE FROM contexts WHERE phone=? AND kind=? AND task_id=?", (phone, kind, task_id))

    @handle_errors("starting SMS enrollment", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def begin_enrollment(self, phone, owner=""):
        """Issue a short-lived random connection secret without sending an SMS."""
        from core.error_handling import ValidationError
        now = now_datetime_full()
        stamp = format_timestamp(now, TIMESTAMP_FULL)
        cutoff = format_timestamp(now - timedelta(seconds=60), TIMESTAMP_FULL)
        token = secrets.token_hex(16)
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("DELETE FROM enrollment_challenges WHERE expires<=?", (stamp,))
            if db.execute("SELECT 1 FROM enrollment_challenges WHERE (phone=? OR (owner<>'' AND owner=?)) AND created>?", (phone, owner, cutoff)).fetchone():
                raise ValidationError("Wait one minute before requesting another connection code.")
            db.execute("DELETE FROM enrollment_challenges WHERE phone=? AND owner=?", (phone, owner))
            db.execute("INSERT INTO enrollment_challenges VALUES (?, ?, ?, ?, ?, 0)", (
                hashlib.sha256(token.encode()).hexdigest(), phone, owner, stamp,
                format_timestamp(now + timedelta(minutes=15), TIMESTAMP_FULL),
            ))
        return token

    @handle_errors("verifying SMS enrollment", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def verify_enrollment(self, phone, token, *, sid=None):
        """Accept proof only from a signature-validated incoming phone number."""
        digest = hashlib.sha256(token.encode()).hexdigest()
        if sid is not None:
            self.cleanup_retention()
        with self.connection() as db:
            # An interrupted LINK must roll back its receipt with the proof.
            if sid is not None:
                receipt = db.execute("INSERT OR IGNORE INTO inbound VALUES (?, 'handled', ?)", (sid, now_timestamp_full()))
                if receipt.rowcount != 1:
                    return False
            result = db.execute("UPDATE enrollment_challenges SET verified=1 WHERE digest=? AND phone=? AND expires>?", (digest, phone, now_timestamp_full()))
            return result.rowcount == 1

    @handle_errors("checking SMS enrollment proof", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def enrollment_verified(self, phone, token, owner=""):
        """Check a phone-bound proof without consuming it."""
        with self.connection() as db:
            return bool(db.execute("SELECT 1 FROM enrollment_challenges WHERE digest=? AND phone=? AND owner=? AND verified=1 AND expires>?", (hashlib.sha256(token.encode()).hexdigest(), phone, owner, now_timestamp_full())).fetchone())

    @handle_errors("saving SMS enrollment", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def bind_enrollment(self, user_id, phone, token, owner=""):
        """Atomically consume a proof and bind one phone to one consenting account."""
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            digest = hashlib.sha256(token.encode()).hexdigest()
            if not db.execute("SELECT 1 FROM enrollment_challenges WHERE digest=? AND phone=? AND owner=? AND verified=1 AND expires>?", (digest, phone, owner, now_timestamp_full())).fetchone():
                return False
            other = db.execute("SELECT user_id FROM enrollments WHERE phone=?", (phone,)).fetchone()
            if other and other[0] != user_id:
                return False
            previous = db.execute("SELECT phone FROM enrollments WHERE user_id=?", (user_id,)).fetchone()
            if previous and previous[0] != phone:
                db.execute("DELETE FROM contexts WHERE phone=?", (previous[0],))
            db.execute("DELETE FROM enrollments WHERE user_id=?", (user_id,))
            db.execute("INSERT INTO enrollments VALUES (?, ?, ?, ?)", (phone, user_id, now_timestamp_full(), now_timestamp_full()))
            db.execute("DELETE FROM user_phones WHERE phone=? AND user_id<>?", (phone, user_id))
            db.execute("INSERT OR IGNORE INTO user_phones VALUES (?, ?)", (user_id, phone))
            db.execute("DELETE FROM enrollment_challenges WHERE digest=?", (digest,))
            return True

    @handle_errors("finding SMS enrollment", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def enrolled_user(self, phone):
        """Return the consenting account bound to a verified number."""
        with self.connection() as db:
            row = db.execute("SELECT user_id FROM enrollments WHERE phone=?", (phone,)).fetchone()
            return row[0] if row else None

    @handle_errors("disconnecting SMS enrollment", user_friendly=False, re_raise=True, retry_after_recovery=False)
    def disconnect_enrollment(self, user_id):
        """Revoke account enrollment while retaining phone opt-out and receipt history."""
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            rows = db.execute("SELECT phone FROM enrollments WHERE user_id=?", (user_id,)).fetchall()
            for row in rows:
                db.execute("DELETE FROM contexts WHERE phone=?", (row[0],))
            db.execute("DELETE FROM enrollments WHERE user_id=?", (user_id,))
            db.execute("DELETE FROM enrollment_challenges WHERE owner=?", (user_id,))


    @handle_errors("exporting account phone records", re_raise=True, user_friendly=False)
    def export_user(self, user_id):
        """Export only attributed records, never another account's receipts or challenges."""
        self.cleanup_retention()
        with self.connection() as db:
            db.row_factory = sqlite3.Row
            result = {}
            for table, query in {
                "enrollments": "SELECT * FROM enrollments WHERE user_id=?",
                "verified_numbers": "SELECT phone FROM user_phones WHERE user_id=?",
                "inbound": "SELECT r.* FROM inbound r JOIN receipt_owners o ON o.sid=r.sid AND o.direction='inbound' WHERE o.user_id=?",
                "outbound": "SELECT r.* FROM outbound r JOIN receipt_owners o ON o.sid=r.sid AND o.direction='outbound' WHERE o.user_id=?",
                "delivery_attempts": "SELECT * FROM delivery_attempts WHERE user_id=?",
                "contexts": "SELECT c.* FROM contexts c JOIN enrollments e ON e.phone=c.phone WHERE e.user_id=?",
                "optouts": "SELECT o.* FROM optouts o JOIN enrollments e ON e.phone=o.phone WHERE e.user_id=?",
            }.items():
                result[table] = [dict(row) for row in db.execute(query, (user_id,))]
            return result

    @handle_errors("deleting account phone records", re_raise=True, user_friendly=False)
    def delete_user(self, user_id):
        """Remove attributed data; retain unlinked receipt IDs and opt-out suppression."""
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("DELETE FROM contexts WHERE phone IN (SELECT phone FROM enrollments WHERE user_id=?)", (user_id,))
            phones = db.execute("SELECT phone FROM user_phones WHERE user_id=? UNION SELECT phone FROM enrollments WHERE user_id=?", (user_id, user_id)).fetchall()
            for (phone,) in phones:
                other = db.execute("SELECT 1 FROM enrollments WHERE phone=? AND user_id<>?", (phone, user_id)).fetchone()
                if other:
                    continue
                if db.execute("SELECT 1 FROM optouts WHERE phone=? AND stopped=1", (phone,)).fetchone():
                    db.execute("INSERT OR IGNORE INTO suppression_keys VALUES (?)", (hashlib.sha256(phone.encode()).hexdigest(),))
                db.execute("DELETE FROM optouts WHERE phone=?", (phone,))
                db.execute("DELETE FROM contexts WHERE phone=?", (phone,))
            db.execute("DELETE FROM outbound WHERE sid IN (SELECT sid FROM receipt_owners WHERE user_id=? AND direction='outbound')", (user_id,))
            db.execute("DELETE FROM receipt_owners WHERE user_id=?", (user_id,))
            db.execute("DELETE FROM delivery_attempts WHERE user_id=?", (user_id,))
            db.execute("DELETE FROM enrollment_challenges WHERE owner=?", (user_id,))
            db.execute("DELETE FROM enrollments WHERE user_id=?", (user_id,))
            db.execute("DELETE FROM user_phones WHERE user_id=?", (user_id,))

    @handle_errors("cleaning phone delivery retention", re_raise=True, user_friendly=False)
    def cleanup_retention(self):
        """Expire terminal delivery details while retaining IDs that prevent replay."""
        from core.config import PHONE_DELIVERY_RETENTION_DAYS
        cutoff = format_timestamp(now_datetime_full() - timedelta(days=PHONE_DELIVERY_RETENTION_DAYS), TIMESTAMP_FULL)
        with self.connection() as db:
            db.execute("DELETE FROM outbound WHERE updated<? AND status IN ('delivered','read','failed','undelivered','canceled')", (cutoff,))
            db.execute("DELETE FROM delivery_attempts WHERE updated<? AND state IN ('accepted','rejected')", (cutoff,))
            db.execute("DELETE FROM receipt_owners WHERE direction='outbound' AND sid NOT IN (SELECT sid FROM outbound)")
            db.execute("DELETE FROM receipt_owners WHERE direction='inbound' AND sid IN (SELECT sid FROM inbound WHERE updated<? AND state IN ('handled','unsupported'))", (cutoff,))
            db.execute("DELETE FROM enrollment_challenges WHERE expires<?", (now_timestamp_full(),))


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Read local SMS evidence without changing delivery state.")
    parser.add_argument("--summary", action="store_true", help="Show pause and review counts without message references")
    args = parser.parse_args()
    if args.summary:
        totals = sms_operator_snapshot()
        if totals is None:
            raise SystemExit("SMS operator evidence unavailable.")
        print(json.dumps({"observed_local": now_timestamp_full(), **totals}))
        raise SystemExit(0)

    # Read-only operator review. Missing evidence must never look like zero attempts.
    review = sms_delivery_review()
    if review is None:
        raise SystemExit("SMS delivery evidence unavailable.")
    print(review)
