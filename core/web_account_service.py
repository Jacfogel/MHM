"""Email-verified browser access to the existing MHM account store.

Run one gateway process beside MHM. Challenges and sessions are intentionally
ephemeral: restarting the gateway signs browsers out, without changing accounts.
"""

import asyncio
import base64
import hashlib
import json
import re
import secrets
import smtplib
import ssl
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import timedelta
from email.message import EmailMessage
from pathlib import Path
from weakref import WeakValueDictionary
from urllib.parse import urlencode, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import aiohttp
from aiohttp import web

from core import config
from core.billing import (
    StripeAPIError,
    StripeBillingClient,
    StripeWebhookError,
    account_billing_summary,
    local_status_for_stripe,
    subscription_price_plan,
)
from core.error_handling import (
    CommunicationError,
    ConfigurationError,
    DataError,
    ValidationError,
    handle_errors,
)
from core.logger import get_component_logger
from core.resource_paths import shipped_website_path
from core.time_utilities import (
    TIMESTAMP_FULL,
    format_timestamp,
    now_datetime_full,
    parse_timestamp_full,
)
from core.web_assets import register_asset_routes
from core.web_chat import register_chat_routes
from core.web_checkins import register_checkin_routes
from core.web_health import register_health_routes
from core.web_messages import register_message_routes
from core.web_notes import note_view, register_notes_routes
from core.web_privacy import register_privacy_routes
from core.web_settings import register_settings_routes
from core.web_tasks import register_task_routes, task_view
from core.web_user_settings import SettingsSaveResult, remember_setup_complete

logger = get_component_logger("main")
COOKIE = "mhm_session"
CODE_TTL = 600
SESSION_TTL = 12 * 60 * 60
DISCORD_STATE_TTL = 600
DISCORD_AUTHORIZE_URL = "https://discord.com/oauth2/authorize"
DISCORD_TOKEN_URL = "https://discord.com/api/oauth2/token"  # nosec B105
DISCORD_USER_URL = "https://discord.com/api/users/@me"
PASSWORD_MIN_LENGTH = 12
PASSWORD_MAX_LENGTH = 128
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
OAUTH_STATE_TTL = 600
OAUTH_PROVIDERS = ("google", "facebook")
MAX_BILLING_EVENT_IDS = 100
OAUTH_AUTHORIZE_URLS = {
    "google": "https://accounts.google.com/o/oauth2/v2/auth",
    "facebook": "https://www.facebook.com/dialog/oauth",
}
OAUTH_TOKEN_URLS = {
    "google": "https://oauth2.googleapis.com/token",
    "facebook": "https://graph.facebook.com/oauth/access_token",
}
MAX_WEB_REQUEST_BYTES = 128 * 1024


# ERROR_HANDLING_EXCLUDE: Pure bounded crypto helper; callers own user-facing errors.
def _password_hash(password: str, *, salt: bytes | None = None) -> str:
    """Hash a password with scrypt and a per-password random salt."""
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=32,
    )
    encoded_salt = base64.urlsafe_b64encode(salt).decode().rstrip("=")
    encoded_digest = base64.urlsafe_b64encode(digest).decode().rstrip("=")
    return (
        f"$mhm$scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}"
        f"${encoded_salt}${encoded_digest}"
    )


def _password_matches(password: str, encoded: str) -> bool:
    """Verify an MHM scrypt hash without exposing parsing failures."""
    try:
        marker, product, algorithm, n, r, p, salt, expected = encoded.split("$")
        if marker or product != "mhm" or algorithm != "scrypt":
            return False
        parameters = (int(n), int(r), int(p))
        if parameters != (SCRYPT_N, SCRYPT_R, SCRYPT_P):
            return False
        salt_bytes = base64.urlsafe_b64decode(salt + "=" * (-len(salt) % 4))
        expected_bytes = base64.urlsafe_b64decode(
            expected + "=" * (-len(expected) % 4)
        )
        actual = hashlib.scrypt(
            password.encode("utf-8"),
            salt=salt_bytes,
            n=parameters[0],
            r=parameters[1],
            p=parameters[2],
            dklen=len(expected_bytes),
        )
        return len(expected_bytes) == 32 and secrets.compare_digest(
            actual, expected_bytes
        )
    except (ValueError, TypeError, UnicodeError):
        return False


# Unknown accounts take the same expensive password path as known accounts.
_DUMMY_PASSWORD_HASH = _password_hash("MHM dummy password used only for timing")


class MHMAccounts:
    """Use product persistence; never maintain a separate website account database."""

    @handle_errors("listing website accounts", user_friendly=False, default_return=[])
    def all(self):
        """Return account documents paired with their canonical user IDs."""
        from core import get_all_user_ids, get_user_data

        return [
            (uid, get_user_data(uid, "account").get("account") or {})
            for uid in get_all_user_ids()
        ]

    @handle_errors("finding website account by email", user_friendly=False)
    def by_email(self, email):
        """Return the unique account matching an email address, if one exists."""
        matches = [
            (uid, account)
            for uid, account in self.all()
            if account.get("email", "").strip().casefold() == email.casefold()
        ]
        # Email addresses must identify exactly one account.
        return matches[0] if len(matches) == 1 else None

    @handle_errors("checking website account email", user_friendly=False, default_return=False)
    def email_exists(self, email):
        """Return whether any account already uses an email address."""
        return any(
            account.get("email", "").casefold() == email.casefold()
            for _, account in self.all()
        )

    @handle_errors("loading website account", user_friendly=False, default_return={})
    def get(self, uid):
        """Load one account document by canonical user ID."""
        from core import get_user_data

        return get_user_data(uid, "account").get("account") or {}

    @handle_errors("finding website billing account", user_friendly=False)
    def by_billing_reference(self, customer_id="", subscription_id=""):
        """Return the unique account matching a Stripe object identifier."""
        matches = [
            (uid, account)
            for uid, account in self.all()
            if (customer_id and account.get("stripe_customer_id") == customer_id)
            or (
                subscription_id
                and account.get("stripe_subscription_id") == subscription_id
            )
        ]
        return matches[0] if len(matches) == 1 else None


    @handle_errors(
        "saving website billing state", user_friendly=False, default_return=False
    )
    def update_billing(self, uid, updates):
        """Persist only the allow-listed Stripe subscription fields."""
        from core import update_user_account

        allowed = {
            "trial_ends_at",
            "subscription_status",
            "subscription_plan",
            "stripe_price_id",
            "billing_livemode",
            "stripe_customer_id",
            "stripe_subscription_id",
            "billing_grace_ends_at",
            "billing_processed_event_ids",
            "billing_notice_keys",
        }
        patch = {key: value for key, value in updates.items() if key in allowed}
        return bool(patch) and bool(update_user_account(uid, patch, auto_create=False))


    @handle_errors("finding website OAuth account", user_friendly=False)
    def by_oauth(self, provider, subject):
        """Return the unique account linked to one provider subject."""
        matches = [
            (uid, account)
            for uid, account in self.all()
            if (account.get("oauth_identities") or {}).get(provider) == subject
        ]
        return matches[0] if len(matches) == 1 else None

    @handle_errors("saving website password", user_friendly=False, default_return=False)
    def set_password(self, uid, password_hash):
        """Store a password hash in the canonical account document."""
        from core import update_user_account

        return update_user_account(
            uid, {"password_hash": password_hash}, auto_create=False
        )

    @handle_errors("linking website OAuth account", user_friendly=False, default_return="failed")
    def link_oauth(self, uid, provider, subject):
        """Link a provider subject once, without storing provider tokens."""
        from core import update_user_account

        current = self.get(uid)
        identities = dict(current.get("oauth_identities") or {})
        current_subject = identities.get(provider)
        if current_subject and current_subject != subject:
            return "different_linked"
        for other_uid, other in self.all():
            if other_uid != uid and (other.get("oauth_identities") or {}).get(
                provider
            ) == subject:
                return "already_linked"
        identities[provider] = subject
        return (
            "linked"
            if update_user_account(
                uid, {"oauth_identities": identities}, auto_create=False
            )
            else "failed"
        )

    @handle_errors("unlinking website OAuth account", user_friendly=False, default_return=False)
    def unlink_oauth(self, uid, provider):
        """Remove one social sign-in identity from an account."""
        from core import update_user_account

        current = self.get(uid)
        identities = dict(current.get("oauth_identities") or {})
        if provider not in identities:
            return True
        identities.pop(provider)
        return bool(
            update_user_account(
                uid, {"oauth_identities": identities}, auto_create=False
            )
        )

    @handle_errors("loading website account documents", user_friendly=False, re_raise=True)
    def documents(self, uid):
        """Load the account documents exposed through self-service settings."""
        from core import get_user_data

        return get_user_data(uid, ["account", "preferences", "context", "schedules"])

    @handle_errors("loading website settings options", user_friendly=False, re_raise=True)
    def settings_options(self, uid):
        """Load the allowed settings choices for one account."""
        from core.web_user_settings import settings_options

        return settings_options(uid)

    @handle_errors("saving website account settings", user_friendly=False, default_return=SettingsSaveResult(False))
    def save_settings(self, uid, updates):
        """Persist validated self-service settings updates for one account."""
        from core.web_user_settings import save_settings

        return save_settings(uid, updates)

    @handle_errors("recording website setup completion", user_friendly=False, default_return=False)
    def mark_setup_complete(self, uid):
        """Remember that this account has finished website first-run setup."""
        from core import update_user_account

        current = self.get(uid)
        if not isinstance(current, dict):
            return False
        if _setup_completed(current):
            return True
        metadata = dict(current.get("metadata") or {})
        metadata["website_setup_completed"] = True
        return bool(
            update_user_account(uid, {"metadata": metadata}, auto_create=False)
        )

    @handle_errors("linking website Discord account", user_friendly=False, default_return="failed")
    def link_discord(self, uid, discord_user_id, discord_username):
        """Link a unique Discord identity to an existing MHM account."""
        from core import get_all_user_ids, get_user_data, update_user_account

        current = get_user_data(uid, "account").get("account") or {}
        current_discord_id = str(current.get("discord_user_id", ""))
        if current_discord_id and current_discord_id != discord_user_id:
            return "different_linked"
        for other_uid in get_all_user_ids():
            if other_uid == uid:
                continue
            other = get_user_data(other_uid, "account").get("account") or {}
            if str(other.get("discord_user_id", "")) == discord_user_id:
                return "already_linked"
        return (
            "linked"
            if update_user_account(
                uid,
                {
                    "discord_user_id": discord_user_id,
                    "discord_username": discord_username,
                },
                auto_create=False,
            )
            else "failed"
        )

    @handle_errors("unlinking website Discord account", user_friendly=False, default_return=False)
    def unlink_discord(self, uid):
        """Remove Discord without opting the user into another delivery channel."""
        from core import save_user_data_transaction

        documents = self.documents(uid)
        account = dict(documents.get("account") or {})
        preferences = dict(documents.get("preferences") or {})
        account.update(
            {
                "discord_user_id": "",
                "discord_username": "",
            }
        )
        if (preferences.get("channel") or {}).get("type") == "discord":
            account["chat_id"] = ""
        return bool(
            save_user_data_transaction(
                uid,
                {"account": account, "preferences": preferences},
                auto_create=False,
            )
        )

    @handle_errors("creating website account", user_friendly=False)
    def create(self, email, preferred_name, timezone, password_hash):
        """Create an MHM account after website email verification succeeds."""
        from core import create_new_user

        return create_new_user(
            {
                "email": email,
                "chat_id": "",
                "timezone": timezone,
                "preferred_name": preferred_name,
                "password_hash": password_hash,
                "channel": {"type": "email"},
                "categories": [],
                "messages_enabled": False,
                "task_settings": {"enabled": False},
                "checkin_settings": {"enabled": False},
            }
        )


def send_code(email, code):
    """Use MHM's configured SMTP account, with TLS and no code logging."""
    smtp_server = config.EMAIL_SMTP_SERVER
    smtp_username = config.EMAIL_SMTP_USERNAME
    smtp_password = config.EMAIL_SMTP_PASSWORD
    if (
        not isinstance(smtp_server, str)
        or not smtp_server
        or not isinstance(smtp_username, str)
        or not smtp_username
        or not isinstance(smtp_password, str)
        or not smtp_password
    ):
        raise ConfigurationError("Website email delivery is not configured")
    message = EmailMessage()
    message["From"] = smtp_username
    message["To"] = email
    message["Subject"] = "Your MHM verification code"
    message.set_content(
        f"Your MHM verification code is: {code}\n\nIt expires in 10 minutes.\nIf you did not request this, ignore this email."
    )
    try:
        with smtplib.SMTP_SSL(
            smtp_server, 465, timeout=10, context=ssl.create_default_context()
        ) as smtp:
            smtp.login(smtp_username, smtp_password)
            smtp.send_message(message)
    except (smtplib.SMTPException, OSError) as exc:
        raise CommunicationError("Website verification email delivery failed") from exc


@dataclass
class Challenge:
    digest: str
    expires: float
    email: str
    mode: str
    preferred_name: str
    timezone: str
    user_id: str | None
    eligible: bool
    attempts: int = 0


@dataclass(frozen=True)
class OAuthIdentity:
    """Minimal verified identity returned by an external sign-in provider."""

    subject: str
    email: str
    email_verified: bool
    display_name: str = ""


_DEFAULT_SETUP_FLAGS = {
    "messages_enabled": False,
    "tasks_enabled": False,
    "checkins_enabled": False,
    "needs_setup": True,
}


@handle_errors("reading account feature flags", user_friendly=False, default_return={})
def _account_features(account):
    """Return the feature-flag map from an account envelope or nested document."""
    if not isinstance(account, dict):
        return {}
    features = account.get("features")
    if isinstance(features, dict):
        return features
    nested = account.get("account")
    if isinstance(nested, dict) and nested is not account:
        nested_features = nested.get("features")
        if isinstance(nested_features, dict):
            return nested_features
    return {}


@handle_errors("checking OAuth email confirmation", user_friendly=False, default_return=False)
def _oauth_email_verified(provider, identity):
    """Return whether this provider identity includes an email MHM can trust."""
    if not isinstance(identity, dict):
        return False
    if provider == "google":
        return identity.get("email_verified") in {True, "true"}
    if provider == "facebook":
        email = identity.get("email", "")
        return isinstance(email, str) and bool(email.strip())
    return False


@handle_errors("checking website account email", user_friendly=False, default_return=False)
def _valid_account_email(email):
    """Return whether an address can be stored as an MHM account email."""
    return (
        isinstance(email, str)
        and len(email) <= 254
        and re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email)
        is not None
    )


@handle_errors("checking website support feature", user_friendly=False, default_return=False)
def _feature_enabled(features, key):
    """True when a support feature is stored as enabled."""
    if not isinstance(features, dict):
        return False
    value = features.get(key)
    if value is True:
        return True
    return isinstance(value, str) and value.strip().lower() == "enabled"


@handle_errors(
    "computing website first-run flags",
    user_friendly=False,
    default_return=_DEFAULT_SETUP_FLAGS,
)
def _setup_completed(account):
    """True after the website first-run has been finished."""
    if not isinstance(account, dict):
        return False
    metadata = account.get("metadata")
    return isinstance(metadata, dict) and metadata.get("website_setup_completed") is True


@handle_errors(
    "reading website first-run flags",
    user_friendly=False,
    default_return=_DEFAULT_SETUP_FLAGS,
)
def _setup_flags(account):
    """Return website first-run flags from one account document."""
    features = _account_features(account)
    messages_enabled = _feature_enabled(features, "automated_messages")
    tasks_enabled = _feature_enabled(features, "task_management")
    checkins_enabled = _feature_enabled(features, "checkins")
    return {
        "messages_enabled": messages_enabled,
        "tasks_enabled": tasks_enabled,
        "checkins_enabled": checkins_enabled,
        "needs_setup": not _setup_completed(account)
        and not (messages_enabled or tasks_enabled or checkins_enabled),
    }


@handle_errors("choosing signed-in website path", user_friendly=False, default_return="/home.html")
def _signed_in_path(account, *, linking=False):
    """Return Home, setup, or Account after a successful website sign-in."""
    if linking:
        return "/app.html"
    return "/setup.html" if _setup_flags(account).get("needs_setup") else "/home.html"


async def _fetch_oauth_identity(
    provider,
    code,
    *,
    client_id,
    client_secret,
    redirect_uri,
):
    """Exchange an authorization code and read a verified provider identity."""
    try:
        timeout = aiohttp.ClientTimeout(total=12)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(
                OAUTH_TOKEN_URLS[provider],
                data={
                    "client_id": client_id,
                    "client_secret": client_secret,
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": redirect_uri,
                },
            ) as response:
                if response.status != 200:
                    raise CommunicationError(
                        f"{provider.title()} authorization could not be completed"
                    )
                token = await response.json(content_type=None)
            if not isinstance(token, dict):
                raise DataError("OAuth token response was invalid")
            access_token = token.get("access_token")
            if not isinstance(access_token, str) or not access_token:
                raise DataError("OAuth authorization returned no access token")
            identity_url = (
                "https://openidconnect.googleapis.com/v1/userinfo"
                if provider == "google"
                else "https://graph.facebook.com/me?fields=id,name,email"
            )
            async with session.get(
                identity_url,
                headers={"Authorization": f"Bearer {access_token}"},
            ) as response:
                if response.status != 200:
                    raise CommunicationError(
                        f"{provider.title()} identity could not be read"
                    )
                identity = await response.json(content_type=None)
    except (CommunicationError, DataError, ValidationError):
        raise
    except (aiohttp.ClientError, asyncio.TimeoutError, ValueError, KeyError) as exc:
        raise CommunicationError("OAuth identity request failed") from exc
    if not isinstance(identity, dict):
        raise ValidationError("OAuth identity was invalid")
    subject = identity.get("sub") if provider == "google" else identity.get("id")
    email = identity.get("email", "")
    if not isinstance(subject, str) or not 1 <= len(subject) <= 255:
        raise ValidationError("OAuth identity was invalid")
    if not isinstance(email, str):
        email = ""
    # Google exposes an explicit email_verified claim. Facebook returns email
    # only after the person grants it and Facebook has a valid primary address,
    # so a present email is the confirmation MHM can use.
    verified = _oauth_email_verified(provider, identity)
    display_name = identity.get("name", "")
    return OAuthIdentity(
        subject,
        email.casefold(),
        verified,
        display_name if isinstance(display_name, str) else "",
    )


async def _fetch_discord_identity(code, *, client_id, client_secret, redirect_uri):
    """Exchange a Discord OAuth code and return the verified user identity."""
    try:
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(
                DISCORD_TOKEN_URL,
                data={
                    "client_id": str(client_id),
                    "client_secret": client_secret,
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": redirect_uri,
                },
            ) as response:
                if response.status != 200:
                    raise CommunicationError(
                        "Discord authorization could not be completed"
                    )
                token = await response.json()
            access_token = (
                token.get("access_token") if isinstance(token, dict) else None
            )
            if not isinstance(access_token, str) or not access_token:
                raise DataError(
                    "Discord authorization did not return an access token"
                )
            async with session.get(
                DISCORD_USER_URL,
                headers={"Authorization": f"Bearer {access_token}"},
            ) as response:
                if response.status != 200:
                    raise CommunicationError("Discord identity could not be read")
                identity = await response.json()
    except (CommunicationError, DataError, ValidationError):
        raise
    except (aiohttp.ClientError, asyncio.TimeoutError, ValueError) as exc:
        raise CommunicationError("Discord identity request failed") from exc
    if not isinstance(identity, dict):
        raise ValidationError("Discord identity was invalid")
    discord_user_id = str(identity.get("id", ""))
    if not re.fullmatch(r"\d{1,30}", discord_user_id):
        raise ValidationError("Discord identity was invalid")
    username = identity.get("global_name") or identity.get("username") or ""
    if not isinstance(username, str):
        username = ""
    return discord_user_id, username[:100]


class WebGateway:
    """Website routes for one gateway process.

    Session, challenge, and rate-limit state live here and are discarded when
    the process stops. ``create_web_app`` builds this object and registers
    its methods as routes.
    """

    # ERROR_HANDLING_EXCLUDE: Stores gateway state; route methods own request errors.
    def __init__(
        self,
        accounts,
        test_mailer,
        mailer: Callable[[str, str], None],
        origin,
        proxy_secret,
        clock,
        local,
        challenges,
        sessions,
        limits,
        verification_lock,
        settings_lock,
        health_lock,
        discord_link_lock,
        oauth_link_lock,
        billing_lock,
        discord_states,
        oauth_states,
        health_connecting,
        discord_identity,
        oauth_identity,
        billing,
    ):
        """Remember the account store and in-memory session state for this process."""
        self.accounts = accounts
        self.test_mailer = test_mailer
        self.mailer = mailer
        self.origin = origin
        self.proxy_secret = proxy_secret
        self.clock = clock
        self.local = local
        self.challenges = challenges
        self.sessions = sessions
        self.limits = limits
        self.verification_lock = verification_lock
        self.settings_lock = settings_lock
        self.health_lock = health_lock
        self.discord_link_lock = discord_link_lock
        self.oauth_link_lock = oauth_link_lock
        self.billing_lock = billing_lock
        # Only in-flight subscriptions need a lock. Unrelated provider reads can overlap.
        self.subscription_locks: WeakValueDictionary[str, asyncio.Lock] = WeakValueDictionary()
        self.discord_states = discord_states
        self.oauth_states = oauth_states
        self.health_connecting = health_connecting
        self.discord_identity = discord_identity
        self.oauth_identity = oauth_identity
        self.billing = billing
        self.root = shipped_website_path()

    # ERROR_HANDLING_EXCLUDE: Pure closure protected by the gateway middleware.
    def discord_redirect_uri(self):
        """Return the configured Discord callback URI or the website default."""
        configured = str(
            getattr(config, "DISCORD_OAUTH_REDIRECT_URI", "") or ""
        ).strip()
        return configured or f"{self.origin}/api/auth/discord/callback"

    # ERROR_HANDLING_EXCLUDE: Pure closure protected by the gateway middleware.
    def discord_available(self):
        """Return whether the Discord OAuth credentials are configured."""
        return bool(config.DISCORD_APPLICATION_ID and config.DISCORD_CLIENT_SECRET)

    # ERROR_HANDLING_EXCLUDE: Pure closure protected by the gateway middleware.
    def oauth_provider_config(self, provider):
        """Return provider credentials and callback settings from configuration."""
        if provider not in OAUTH_PROVIDERS:
            return None
        prefix = provider.upper()
        client_id = str(getattr(config, f"{prefix}_OAUTH_CLIENT_ID", "") or "").strip()
        client_secret = str(
            getattr(config, f"{prefix}_OAUTH_CLIENT_SECRET", "") or ""
        ).strip()
        redirect_uri = str(
            getattr(config, f"{prefix}_OAUTH_REDIRECT_URI", "") or ""
        ).strip() or f"{self.origin}/api/auth/oauth/{provider}/callback"
        if not client_id or not client_secret:
            return None
        return {
            "client_id": client_id,
            "client_secret": client_secret,
            "redirect_uri": redirect_uri,
        }

    # ERROR_HANDLING_EXCLUDE: Pure closure protected by the gateway middleware.
    def website_redirect(self, path, **params):
        """Build a same-origin website redirect with encoded query parameters."""
        query = urlencode(params)
        return f"{self.origin}{path}{('?' + query) if query else ''}"

    # ERROR_HANDLING_EXCLUDE: In-memory cleanup runs inside the gateway middleware.
    def prune(self):
        """Remove expired challenges, sessions, rate limits, and OAuth states."""
        now = self.clock()
        for key in [key for key, value in self.challenges.items() if value.expires <= now]:
            del self.challenges[key]
        for key in [key for key, value in self.sessions.items() if value[1] <= now]:
            del self.sessions[key]
        for key in [key for key, value in self.limits.items() if value[1] <= now]:
            del self.limits[key]
        for key in [key for key, value in self.discord_states.items() if value[1] <= now]:
            del self.discord_states[key]
        for key in [key for key, value in self.oauth_states.items() if value["expires"] <= now]:
            del self.oauth_states[key]

    # ERROR_HANDLING_EXCLUDE: Validation helper raises HTTP errors for the middleware.
    def throttle(self, key, maximum, window):
        """Count a rate-limit key and reject requests beyond its active window."""
        count, expires = self.limits.get(key, (0, self.clock() + window))
        if count >= maximum:
            raise web.HTTPTooManyRequests(
                text="Too many attempts. Please wait before trying again."
            )
        if len(self.limits) >= 10000 and key not in self.limits:
            raise web.HTTPTooManyRequests(
                text="MHM has reached its request or session limit and could not finish this request. Keep your entries and wait a few minutes; check account status before resubmitting a change."
            )
        self.limits[key] = (count + 1, expires)

    # ERROR_HANDLING_EXCLUDE: This is the central request error boundary by design.
    @web.middleware
    async def guard(self, request, handler):
        """Enforce proxy, origin, JSON, security-header, and safe-error policies."""
        try:
            if request.path.startswith("/api/"):
                self.prune()
                if self.proxy_secret and not secrets.compare_digest(
                    request.headers.get("X-MHM-Proxy-Secret", ""), self.proxy_secret
                ):
                    raise web.HTTPForbidden(text="This request cannot be accepted.")
                is_stripe_webhook = request.path == "/api/billing/webhook"
                if request.method != "GET" and not is_stripe_webhook:
                    if request.headers.get("Origin") != self.origin:
                        raise web.HTTPForbidden(
                            text="Please sign in through the MHM website."
                        )
                    if request.content_type != "application/json":
                        raise web.HTTPUnsupportedMediaType(
                            text="A JSON request is required."
                        )
                # Trust the client address only after authenticating the Worker.
                client = (
                    request.headers.get("X-MHM-Client-IP", "unknown")
                    if self.proxy_secret
                    else request.remote
                )
                self.throttle(("ip", client), 240, 600)
            response = await handler(request)
        except web.HTTPException as exc:
            response = web.json_response({"error": exc.text}, status=exc.status)
        except Exception:
            logger.error("Website account request failed")
            response = web.json_response(
                {
                    "error": (
                        "MHM could not load this view. This request did not submit changes. "
                        "Check your connection, then reload; if this continues, contact your MHM administrator."
                        if request.method == "GET"
                        else "MHM could not confirm that this request finished. Some changes may already be saved. "
                        "Keep a copy of your entries, then reload the relevant view to check before retrying."
                    )
                },
                status=503,
            )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self'; font-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'"
        )
        if request.path.startswith("/api/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    # ERROR_HANDLING_EXCLUDE: Request parsing is protected by the gateway middleware.
    async def body(self, request):
        """Parse a request body as a JSON object or return a safe HTTP error."""
        try:
            data = await request.json()
        except (ValueError, UnicodeDecodeError):
            raise web.HTTPBadRequest(
                text="MHM could not read the submitted form, so this submission did not reach the account action. Keep your entries and try submitting again; if this continues, contact your MHM administrator."
            ) from None
        if not isinstance(data, dict):
            raise web.HTTPBadRequest(
                text="MHM could not read the submitted form, so this submission did not reach the account action. Keep your entries and try submitting again; if this continues, contact your MHM administrator."
            )
        return data

    # ERROR_HANDLING_EXCLUDE: Pure validation helper used inside guarded routes.
    def valid_password(self, value):
        """Accept long passphrases without brittle composition requirements."""
        return (
            isinstance(value, str)
            and PASSWORD_MIN_LENGTH <= len(value) <= PASSWORD_MAX_LENGTH
        )

    # ERROR_HANDLING_EXCLUDE: Session creation runs inside guarded routes.
    def start_session(self, uid, email, response, *, auth_method):
        """Attach a new opaque browser session to a response."""
        if len(self.sessions) >= 10000:
            raise web.HTTPServiceUnavailable(
                text="MHM has reached its request or session limit and could not finish this request. Keep your entries and wait a few minutes; check account status before resubmitting a change."
            )
        session = secrets.token_urlsafe(32)
        self.sessions[hashlib.sha256(session.encode()).hexdigest()] = (
            uid,
            self.clock() + SESSION_TTL,
            email.casefold(),
            auth_method,
        )
        response.set_cookie(
            COOKIE,
            session,
            httponly=True,
            secure=not self.local,
            samesite="Lax",
            max_age=SESSION_TTL,
            path="/api/",
        )
        return response

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def password_login(self, request):
        """Authenticate an active account with its saved password."""
        data = await self.body(request)
        email, password = data.get("email"), data.get("password")
        if (
            not isinstance(email, str)
            or len(email) > 254
            or not isinstance(password, str)
            or not self.valid_password(password)
        ):
            raise web.HTTPBadRequest(
                text=f"Enter your email and a password of {PASSWORD_MIN_LENGTH}–{PASSWORD_MAX_LENGTH} characters."
            )
        email = email.strip().casefold()
        self.throttle(("password", email), 8, 600)
        existing = await asyncio.to_thread(self.accounts.by_email, email)
        saved_hash = (
            existing[1].get("password_hash", "")
            if existing and existing[1].get("account_status") == "active"
            else ""
        )
        matches = await asyncio.to_thread(
            _password_matches, password, saved_hash or _DUMMY_PASSWORD_HASH
        )
        if not existing or not saved_hash or not matches:
            raise web.HTTPUnauthorized(
                text="That email or password did not work. You can use an emailed code instead."
            )
        response = web.json_response({"ok": True})
        return self.start_session(existing[0], email, response, auth_method="password")

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def password_setup(self, request):
        """Set or replace the password for the signed-in account."""
        uid, current = await self.authenticated_account(request)
        data = await self.body(request)
        password = data.get("password")
        if not isinstance(password, str) or not self.valid_password(password):
            raise web.HTTPBadRequest(
                text=f"Use a password of {PASSWORD_MIN_LENGTH}–{PASSWORD_MAX_LENGTH} characters."
            )
        saved_hash = current.get("password_hash", "")
        current_key = hashlib.sha256(
            request.cookies.get(COOKIE, "").encode()
        ).hexdigest()
        current_session = self.sessions.get(current_key)
        code_reauthenticated = bool(
            current_session
            and len(current_session) > 3
            and current_session[3] == "email_code"
        )
        if saved_hash and not code_reauthenticated:
            current_password = data.get("current_password")
            self.throttle(("password-change", current.get("email", "").casefold()), 8, 600)
            if not isinstance(current_password, str) or not await asyncio.to_thread(
                _password_matches, current_password, saved_hash
            ):
                raise web.HTTPUnauthorized(text="Your current password did not work.")
        encoded = await asyncio.to_thread(_password_hash, password)
        if not await asyncio.to_thread(self.accounts.set_password, uid, encoded):
            raise web.HTTPServiceUnavailable(
                text=(
                    "Your password was not changed. Please wait a moment and try "
                    "again."
                )
            )
        for key in [
            key
            for key, session in self.sessions.items()
            if session[0] == uid and key != current_key
        ]:
            self.sessions.pop(key, None)
        if current_session:
            self.sessions[current_key] = (
                current_session[0],
                current_session[1],
                current_session[2],
                "password",
            )
        return web.json_response(
            {"ok": True, "email": current.get("email", "")}
        )

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def request_code(self, request):
        """Validate a login or signup request and send an eligible email code."""
        data = await self.body(request)
        email = data.get("email")
        mode = data.get("mode")
        if (
            not isinstance(email, str)
            or len(email) > 254
            or not re.fullmatch(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email.strip()
            )
        ):
            raise web.HTTPBadRequest(text="Enter a valid email address.")
        email = email.strip().casefold()
        if mode not in {"login", "create", "reset"}:
            raise web.HTTPBadRequest(
                text="Choose log in, create account, or reset password."
            )
        preferred_name = data.get("preferred_name", data.get("username", ""))
        timezone = data.get("timezone", "America/Regina")
        if mode == "create":
            if not isinstance(preferred_name, str) or len(preferred_name) > 100:
                raise web.HTTPBadRequest(
                    text="Use a preferred name of at most 100 characters."
                )
            preferred_name = preferred_name.strip()
            try:
                ZoneInfo(timezone)
            except (ZoneInfoNotFoundError, ValueError, TypeError):
                raise web.HTTPBadRequest(
                    text="MHM could not recognize your device's time zone, so this request did not create an account. Check your device time-zone setting and try signup again; if this continues, ask your MHM administrator for help."
                ) from None
        else:
            preferred_name, timezone = "", "America/Regina"
        self.throttle(("email", email), 3, 600)
        if len(self.challenges) >= 10000:
            raise web.HTTPTooManyRequests(
                text="MHM has reached its request or session limit and could not finish this request. Keep your entries and wait a few minutes; check account status before resubmitting a change."
            )
        if not self.test_mailer and not all(
            [
                config.EMAIL_SMTP_SERVER,
                config.EMAIL_SMTP_USERNAME,
                config.EMAIL_SMTP_PASSWORD,
            ]
        ):
            raise web.HTTPServiceUnavailable(
                text="Email sign-in is not configured, so MHM could not send a sign-in code. Use a connected sign-in provider or ask your MHM administrator to enable email sign-in."
            )
        existing = await asyncio.to_thread(self.accounts.by_email, email)
        # Signup may already have verified the email before setup was abandoned.
        # Resume through email sign-in without replacing credentials or profile data.
        if mode == "create" and existing:
            mode = "login"
        eligible = (
            bool(existing and existing[1].get("account_status") == "active")
            if mode in {"login", "reset"}
            else not await asyncio.to_thread(self.accounts.email_exists, email)
        )
        code = f"{secrets.randbelow(1000000):06d}"
        token = secrets.token_urlsafe(32)
        if eligible:
            try:
                await asyncio.to_thread(self.mailer, email, code)
            except (CommunicationError, smtplib.SMTPException, OSError) as exc:
                logger.error(f"Website verification email failed: {type(exc).__name__}")
                raise web.HTTPServiceUnavailable(
                    text="We couldn't send your code. Please ask your MHM administrator to check email delivery."
                ) from None
            logger.info("Website verification email accepted by the mail sender")
        elif mode in {"login", "reset"}:
            logger.info(
                "Website account verification email skipped: no unique active account matched"
            )
        self.challenges[token] = Challenge(
            hashlib.sha256(code.encode()).hexdigest(),
            self.clock() + CODE_TTL,
            email,
            mode,
            preferred_name,
            timezone,
            existing[0] if existing else None,
            eligible,
        )
        return web.json_response({"challenge": token})

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def verify(self, request):
        """Verify a one-time code, create accounts when requested, and start a session."""
        data = await self.body(request)
        token, code = data.get("challenge"), data.get("code")
        if (
            not isinstance(token, str)
            or not isinstance(code, str)
            or not re.fullmatch(r"\d{6}", code)
        ):
            raise web.HTTPBadRequest(text="Enter the 6-digit code from your email.")
        async with self.verification_lock:
            challenge = self.challenges.get(token)
            if not challenge or challenge.expires <= self.clock() or challenge.attempts >= 5:
                self.challenges.pop(token, None)
                raise web.HTTPUnauthorized(
                    text="This code has expired. Please request a new one."
                )
            challenge.attempts += 1
            if not challenge.eligible or not secrets.compare_digest(
                challenge.digest, hashlib.sha256(code.encode()).hexdigest()
            ):
                raise web.HTTPUnauthorized(
                    text="That code did not work. Check it or request a new code. Existing users should choose Log in."
                )
            uid = challenge.user_id
            if challenge.mode == "create":
                password = data.get("password")
                if not isinstance(password, str) or not self.valid_password(password):
                    raise web.HTTPBadRequest(
                        text=f"Use a password of {PASSWORD_MIN_LENGTH}–{PASSWORD_MAX_LENGTH} characters."
                    )
                if await asyncio.to_thread(self.accounts.email_exists, challenge.email):
                    del self.challenges[token]
                    raise web.HTTPConflict(
                        text="An account already uses this email. Please log in."
                    )
                encoded = await asyncio.to_thread(_password_hash, password)
                uid = await asyncio.to_thread(
                    self.accounts.create,
                    challenge.email,
                    challenge.preferred_name,
                    challenge.timezone,
                    encoded,
                )
                if not uid:
                    raise web.HTTPServiceUnavailable(
                        text="MHM could not confirm your account was created. Try logging in with this email before signing up again."
                    )
            account = await asyncio.to_thread(self.accounts.get, uid)
            if (
                account.get("account_status") != "active"
                or account.get("email", "").casefold() != challenge.email
            ):
                del self.challenges[token]
                raise web.HTTPUnauthorized(
                    text="This account cannot sign in. Please contact your MHM administrator."
                )
            if challenge.mode == "reset":
                password = data.get("password")
                if not isinstance(password, str) or not self.valid_password(password):
                    raise web.HTTPBadRequest(
                        text=f"Use a password of {PASSWORD_MIN_LENGTH}–{PASSWORD_MAX_LENGTH} characters."
                    )
                encoded = await asyncio.to_thread(_password_hash, password)
                if not await asyncio.to_thread(self.accounts.set_password, uid, encoded):
                    raise web.HTTPServiceUnavailable(
                        text=(
                            "Your password was not changed. Please wait a moment and "
                            "try again."
                        )
                    )
                for key in [
                    key for key, session in self.sessions.items() if session[0] == uid
                ]:
                    self.sessions.pop(key, None)
            del self.challenges[token]
        response = web.json_response({"ok": True})
        auth_method = (
            "password" if challenge.mode in {"create", "reset"} else "email_code"
        )
        return self.start_session(uid, challenge.email, response, auth_method=auth_method)

    # ERROR_HANDLING_EXCLUDE: Authentication failures are HTTP responses by design.
    async def authenticated_account(self, request):
        """Resolve an active account from the request session cookie."""
        key = hashlib.sha256(request.cookies.get(COOKIE, "").encode()).hexdigest()
        session = self.sessions.get(key)
        if not session or session[1] <= self.clock():
            raise web.HTTPUnauthorized(text="Please log in to continue.")
        current = await asyncio.to_thread(self.accounts.get, session[0])
        if (
            current.get("account_status") != "active"
            or current.get("email", "").casefold() != session[2]
        ):
            self.sessions.pop(key, None)
            raise web.HTTPUnauthorized(text="Please log in to continue.")
        return session[0], current

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def account(self, request):
        """Return the signed-in account summary used by website pages."""
        uid, current = await self.authenticated_account(request)
        documents = await asyncio.to_thread(self.accounts.documents, uid)
        preferred_name = str(
            (documents.get("context") or {}).get("preferred_name", "")
        ).strip()
        session_key = hashlib.sha256(
            request.cookies.get(COOKIE, "").encode()
        ).hexdigest()
        current_session = self.sessions.get(session_key)
        code_reauthenticated = bool(
            current_session
            and len(current_session) > 3
            and current_session[3] == "email_code"
        )
        app_id = str(config.DISCORD_APPLICATION_ID or "")
        account_doc = documents.get("account")
        if not isinstance(account_doc, dict) or not _account_features(account_doc):
            account_doc = current
        flags = _setup_flags(account_doc)
        if not _setup_completed(account_doc) and (
            flags["messages_enabled"]
            or flags["tasks_enabled"]
            or flags["checkins_enabled"]
        ):
            remember_setup_complete(account_doc)
            mark = getattr(self.accounts, "mark_setup_complete", None)
            if mark is not None:
                await asyncio.to_thread(mark, uid)
            flags = _setup_flags(account_doc)
        return web.json_response(
            {
                "preferred_name": preferred_name,
                "email": current.get("email", ""),
                "timezone": current.get("timezone", ""),
                "discord_linked": bool(current.get("discord_user_id")),
                "discord_available": self.discord_available(),
                "password_set": bool(current.get("password_hash")),
                "password_change_requires_current": bool(current.get("password_hash"))
                and not code_reauthenticated,
                "needs_setup": flags["needs_setup"],
                "messages_enabled": flags["messages_enabled"],
                "tasks_enabled": flags["tasks_enabled"],
                "checkins_enabled": flags["checkins_enabled"],
                "billing": account_billing_summary(
                    current, configured=self.billing.checkout_configured() and (self.local or not self.billing.test_mode),
                    test_mode=self.billing.test_mode,
                ),
                "oauth": {
                    provider: {
                        "available": self.oauth_provider_config(provider) is not None,
                        "linked": bool(
                            (current.get("oauth_identities") or {}).get(provider)
                        ),
                    }
                    for provider in OAUTH_PROVIDERS
                },
                "discord_url": (
                    f"https://discord.com/users/{app_id}" if app_id.isdigit() else None
                ),
            }
        )

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def billing_checkout(self, request):
        """Create a Stripe-hosted monthly subscription Checkout Session."""
        uid, current = await self.authenticated_account(request)
        data = await self.body(request)
        if (
            set(data) not in ({"plan"}, {"plan", "setup_channel"})
            or not isinstance(data.get("plan"), str)
            or data["plan"] not in config.BILLING_PLANS
        ):
            raise web.HTTPBadRequest(text="Choose the Discord, Discord + SMS, or WhatsApp plan.")
        plan = data["plan"]
        setup_channel = data.get("setup_channel")
        if "setup_channel" in data and (
            not isinstance(setup_channel, str)
            or setup_channel not in {"sms", "whatsapp"}
            or plan != ("phone" if setup_channel == "sms" else "whatsapp")
        ):
            raise web.HTTPBadRequest(text="Choose the matching paid delivery plan.")
        if not self.local and self.billing.test_mode:
            raise web.HTTPServiceUnavailable(text="Billing is in test mode. Real subscriptions are not available yet; your existing access has not changed.")
        if not self.billing.checkout_configured(plan):
            raise web.HTTPServiceUnavailable(
                text="Subscriptions are not configured, so checkout has not started. Your existing access has not changed. Contact your MHM administrator for billing setup."
            )
        if str(current.get("subscription_status") or "comped") == "comped":
            raise web.HTTPConflict(
                text="This account already has complimentary access."
            )
        if current.get("stripe_subscription_id") and str(
            current.get("subscription_status")
        ) in {"trialing", "active", "past_due"}:
            raise web.HTTPConflict(
                text="This account already has a subscription. Use Manage billing instead."
            )
        trial_end = parse_timestamp_full(str(current.get("trial_ends_at") or ""))
        return_path = "/setup.html" if setup_channel else "/app.html"
        return_query = {"setup_channel": setup_channel} if setup_channel else {}
        try:
            session = await self.billing.create_checkout_session(
                user_id=uid,
                plan=plan,
                email=str(current.get("email") or ""),
                customer_id=str(current.get("stripe_customer_id") or ""),
                success_url=self.website_redirect(return_path, billing="success", **return_query),
                cancel_url=self.website_redirect(return_path, billing="cancelled", **return_query),
                trial_end=None if setup_channel else trial_end,
            )
        except StripeAPIError as exc:
            logger.error(f"Stripe Checkout session failed: {type(exc).__name__}")
            raise web.HTTPServiceUnavailable(
                text=(
                    "Secure checkout is temporarily unavailable. Your current access "
                    "has not changed. Please wait a moment and try again."
                )
            ) from None
        url = str(session.get("url") or "")
        if not url.startswith("https://"):
            raise web.HTTPServiceUnavailable(
                text=(
                    "Secure checkout is temporarily unavailable. Your current access "
                    "has not changed. Please wait a moment and try again."
                )
            )
        return web.json_response({"url": url})

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def billing_portal(self, request):
        """Open Stripe's hosted subscription-management portal."""
        _uid, current = await self.authenticated_account(request)
        if not self.local and self.billing.test_mode:
            raise web.HTTPServiceUnavailable(text="Billing is in test mode. Real subscription changes are not available yet.")
        await self.body(request)
        customer_id = str(current.get("stripe_customer_id") or "")
        if not customer_id:
            raise web.HTTPConflict(text="Start a subscription before managing billing.")
        try:
            session = await self.billing.create_portal_session(
                customer_id=customer_id,
                return_url=self.website_redirect("/app.html"),
            )
        except StripeAPIError as exc:
            logger.error(f"Stripe Portal session failed: {type(exc).__name__}")
            raise web.HTTPServiceUnavailable(
                text=(
                    "Billing management is temporarily unavailable. Your subscription "
                    "has not changed. Please wait a moment and try again."
                )
            ) from None
        url = str(session.get("url") or "")
        if not url.startswith("https://"):
            raise web.HTTPServiceUnavailable(
                text=(
                    "Billing management is temporarily unavailable. Your subscription "
                    "has not changed. Please wait a moment and try again."
                )
            )
        return web.json_response({"url": url})

    @handle_errors(
        "resolving Stripe webhook account", user_friendly=False, re_raise=True
    )
    async def _billing_target(self, event_type, payload, subscription=None):
        """Resolve a signed Stripe event to exactly one canonical MHM account."""
        if event_type == "checkout.session.completed":
            uid = str(payload.get("client_reference_id") or "")
            current = await asyncio.to_thread(self.accounts.get, uid) if uid else {}
            return (uid, current) if current else None
        subscription = subscription if isinstance(subscription, dict) else {}
        metadata = subscription.get("metadata") or payload.get("metadata") or {}
        uid = (
            str(metadata.get("mhm_user_id") or "") if isinstance(metadata, dict) else ""
        )
        if uid:
            current = await asyncio.to_thread(self.accounts.get, uid)
            if current:
                saved_customer = str(current.get("stripe_customer_id") or "")
                event_customer = str(
                    subscription.get("customer") or payload.get("customer") or ""
                )
                if (
                    not saved_customer
                    or not event_customer
                    or saved_customer == event_customer
                ):
                    return uid, current
        customer_id = str(
            subscription.get("customer") or payload.get("customer") or ""
        )
        subscription_value = payload.get("subscription")
        subscription_id = str(subscription.get("id") or "")
        if not subscription_id and isinstance(subscription_value, str):
            subscription_id = subscription_value
        if not subscription_id:
            subscription_id = (
                str(payload.get("id") or "")
                if event_type.startswith("customer.subscription.")
                else ""
            )
        finder = getattr(self.accounts, "by_billing_reference", None)
        if finder is None:
            return None
        return await asyncio.to_thread(finder, customer_id, subscription_id)

    @handle_errors(
        "extracting Stripe event subscription", user_friendly=False, default_return=""
    )
    def _billing_subscription_id(self, event_type, payload):
        """Return the Subscription identifier carried by a supported snapshot event."""
        if event_type.startswith("customer.subscription."):
            return str(payload.get("id") or "")
        direct = payload.get("subscription")
        if isinstance(direct, str):
            return direct
        parent = payload.get("parent")
        if isinstance(parent, dict):
            details = parent.get("subscription_details")
            if isinstance(details, dict) and isinstance(details.get("subscription"), str):
                return str(details["subscription"])
        return ""

    @handle_errors(
        "building reconciled Stripe billing update", user_friendly=False, re_raise=True
    )
    def _reconciled_billing_update(self, current, subscription):
        """Map Stripe's current Subscription object to one idempotent local patch."""
        status = local_status_for_stripe(str(subscription.get("status") or ""))
        plan, price_id = subscription_price_plan(subscription)
        updates = {
            "subscription_plan": plan,
            "stripe_price_id": price_id,
            "billing_livemode": subscription.get("livemode") is True,
            "stripe_customer_id": str(subscription.get("customer") or "")
            or str(current.get("stripe_customer_id") or ""),
            "stripe_subscription_id": str(subscription.get("id") or "")
            or str(current.get("stripe_subscription_id") or ""),
            "subscription_status": status,
        }
        if status in {"active", "trialing", "canceled"}:
            updates["billing_grace_ends_at"] = ""
        elif status == "past_due":
            existing_grace = str(current.get("billing_grace_ends_at") or "")
            updates["billing_grace_ends_at"] = existing_grace
            if not existing_grace:
                grace_days = max(0, int(config.BILLING_GRACE_PERIOD_DAYS))
                updates["billing_grace_ends_at"] = format_timestamp(
                    now_datetime_full() + timedelta(days=grace_days), TIMESTAMP_FULL
                )
        return updates

    # ERROR_HANDLING_EXCLUDE: Signature validation and guarded persistence are explicit.
    async def billing_webhook(self, request):
        """Apply authenticated Stripe subscription lifecycle events."""
        try:
            raw = await request.read()
            event = self.billing.verify_webhook(
                raw, request.headers.get("Stripe-Signature", "")
            )
        except StripeWebhookError:
            raise web.HTTPBadRequest(
                text="MHM could not verify the Stripe webhook. Check the signature and billing mode."
            ) from None
        event_type = str(event.get("type") or "")
        event_id = str(event.get("id") or "").strip()
        if not event_id:
            raise web.HTTPBadRequest(text="The Stripe webhook event is invalid.")
        payload = (event.get("data") or {}).get("object") or {}
        if not isinstance(payload, dict):
            raise web.HTTPBadRequest(text="The Stripe webhook payload is invalid.")
        handled = {
            "checkout.session.completed",
            "customer.subscription.created",
            "customer.subscription.updated",
            "customer.subscription.deleted",
            "invoice.paid",
            "invoice.payment_succeeded",
            "invoice.payment_failed",
        }
        if event_type not in handled:
            return web.json_response({"received": True})
        subscription_id = self._billing_subscription_id(event_type, payload)
        if not subscription_id:
            logger.warning(f"Stripe event {event_type} did not include a subscription")
            return web.json_response({"received": True})
        # Serialize the provider read as well as the write for each subscription.
        # Otherwise an older active snapshot can finish after a cancellation.
        async with self.subscription_locks.setdefault(subscription_id, asyncio.Lock()):
            try:
                return await self._apply_billing_event(event_type, event_id, payload, subscription_id)
            except StripeAPIError as exc:
                logger.error(
                    f"Stripe subscription reconciliation failed: {type(exc).__name__}"
                )
                raise web.HTTPServiceUnavailable(
                    text="Billing state could not be reconciled. Stripe will retry this event."
                ) from None

    # ERROR_HANDLING_EXCLUDE: billing_webhook maps provider errors to retryable responses.
    async def _apply_billing_event(self, event_type, event_id, payload, subscription_id):
        """Apply one current snapshot without reviving an obsolete subscription."""
        subscription = await self.billing.retrieve_subscription(subscription_id)
        if subscription.get("id") != subscription_id:
            raise StripeAPIError("Unexpected subscription reference")
        async with self.billing_lock:
            target = await self._billing_target(event_type, payload, subscription)
            if not target:
                logger.warning(f"Stripe event {event_type} did not match an MHM account")
                return web.json_response({"received": True})
            uid, current = target
            processed = [
                value
                for value in (current.get("billing_processed_event_ids") or [])
                if isinstance(value, str) and value
            ]
            if event_id in processed:
                return web.json_response({"received": True, "duplicate": True})
            saved_id = current.get("stripe_subscription_id")
            if saved_id and saved_id != subscription_id:
                # Event timestamps describe notifications, not subscription order.
                # Recheck the saved subscription only when identities differ.
                saved = await self.billing.retrieve_subscription(saved_id)
                old_time, new_time = saved.get("created"), subscription.get("created")
                if (
                    saved.get("id") != saved_id
                    or not saved.get("customer")
                    or saved["customer"] != subscription.get("customer")
                    or type(old_time) is not int
                    or type(new_time) is not int
                    or old_time == new_time
                ):
                    raise StripeAPIError("Cannot establish subscription order")
                if new_time < old_time:
                    return web.json_response({"received": True, "superseded": True})
            updates = self._reconciled_billing_update(current, subscription)
            updates["billing_processed_event_ids"] = [
                *processed[-(MAX_BILLING_EVENT_IDS - 1) :],
                event_id,
            ]
            updater = getattr(self.accounts, "update_billing", None)
            if updater is None or not await asyncio.to_thread(updater, uid, updates):
                raise web.HTTPServiceUnavailable(
                    text="Billing state could not be saved. Stripe will retry this event."
                )
        return web.json_response({"received": True})

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def account_connections(self, request):
        """Disconnect one optional sign-in or communication provider."""
        uid, current = await self.authenticated_account(request)
        data = await self.body(request)
        provider = data.get("provider")
        if set(data) != {"provider"} or provider not in {
            "discord",
            *OAUTH_PROVIDERS,
        }:
            raise web.HTTPBadRequest(text="Choose a connected account to disconnect.")
        password_set = bool(current.get("password_hash"))
        identities = current.get("oauth_identities") or {}
        if provider != "discord" and provider not in identities:
            return web.json_response({"ok": True, "provider": provider})
        other_oauth = (set(identities) & set(OAUTH_PROVIDERS)) - {provider}
        if provider != "discord" and not password_set and not other_oauth:
            raise web.HTTPBadRequest(
                text="Set a password before disconnecting your only social sign-in."
            )
        if provider == "discord":
            ok = await asyncio.to_thread(self.accounts.unlink_discord, uid)
        else:
            ok = await asyncio.to_thread(self.accounts.unlink_oauth, uid, provider)
        if not ok:
            raise web.HTTPServiceUnavailable(
                text=(
                    "That account is still connected. Please wait a moment and try "
                    "again."
                )
            )
        return web.json_response({"ok": True, "provider": provider})

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def account_export(self, request):
        """Download a JSON copy of the signed-in user's stored MHM data."""
        uid, current = await self.authenticated_account(request)
        from storage.user_data_operations import export_user_data

        exported = await asyncio.to_thread(export_user_data, uid, "json")
        if not exported:
            raise web.HTTPServiceUnavailable(
                text=(
                    "MHM could not prepare your data download. Your data was not "
                    "changed. Please wait a moment and try again."
                )
            )
        from tasks.task_service import load_active_tasks, load_completed_tasks
        from notebook.notebook_data_manager import list_recent

        active_tasks, completed_tasks, notebook_entries = await asyncio.gather(
            asyncio.to_thread(load_active_tasks, uid),
            asyncio.to_thread(load_completed_tasks, uid),
            asyncio.to_thread(list_recent, uid, n=10000, include_archived=True),
        )
        exported["tasks"] = {
            "active": [task_view(task) for task in active_tasks],
            "completed": [task_view(task) for task in completed_tasks],
        }
        exported["notebook"] = [note_view(entry) for entry in notebook_entries]

        @handle_errors(
            "removing secrets from website export",
            user_friendly=False,
            re_raise=True,
        )
        def remove_secrets(value):
            """Remove authentication secrets from an otherwise complete export."""
            if isinstance(value, dict):
                return {
                    key: remove_secrets(item)
                    for key, item in value.items()
                    if key not in {"password_hash"}
                }
            if isinstance(value, list):
                return [remove_secrets(item) for item in value]
            return value

        payload = json.dumps(remove_secrets(exported), indent=2, default=str)
        return web.Response(
            text=payload,
            content_type="application/json",
            headers={"Content-Disposition": 'attachment; filename="mhm-data.json"'},
        )

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def account_delete(self, request):
        """Permanently delete the signed-in account after an explicit confirmation."""
        uid, _current = await self.authenticated_account(request)
        data = await self.body(request)
        if set(data) != {"confirmation"} or data.get("confirmation") != "DELETE":
            raise web.HTTPBadRequest(
                text="Type DELETE to permanently delete your account."
            )
        from storage.user_data_backup import delete_user_completely

        deleted = await asyncio.to_thread(
            delete_user_completely, uid, create_backup=False
        )
        if deleted:
            from ai.context.lifecycle import clear_user_ai_state

            deleted = await asyncio.to_thread(clear_user_ai_state, uid)
        if not deleted:
            raise web.HTTPServiceUnavailable(
                text=(
                    "MHM could not confirm that account deletion finished. Some data may already have been removed. "
                    "Check account status before retrying; if this continues, contact your MHM administrator."
                )
            )
        for key, session in list(self.sessions.items()):
            if session and session[0] == uid:
                self.sessions.pop(key, None)
        response = web.json_response({"ok": True})
        response.del_cookie(COOKIE, path="/api/")
        return response

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def oauth_providers(self, request):
        """Report which optional social sign-in providers are configured."""
        return web.json_response(
            {
                "providers": {
                    provider: self.oauth_provider_config(provider) is not None
                    for provider in OAUTH_PROVIDERS
                }
            }
        )

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def oauth_start(self, request):
        """Create one-time state and return a provider authorization URL."""
        provider = request.match_info["provider"]
        provider_config = self.oauth_provider_config(provider)
        if not provider_config:
            raise web.HTTPServiceUnavailable(
                text=f"{provider.title()} sign-in is not configured yet."
            )
        if len(self.oauth_states) >= 10000:
            raise web.HTTPTooManyRequests(
                text="MHM has reached its request or session limit and could not finish this request. Keep your entries and wait a few minutes; check account status before resubmitting a change."
            )
        mode = request.query.get("mode", "login")
        if mode not in {"login", "create", "link"}:
            raise web.HTTPBadRequest(text="Choose login, create, or link for social sign-in.")
        session_key = hashlib.sha256(
            request.cookies.get(COOKIE, "").encode()
        ).hexdigest()
        active_session = self.sessions.get(session_key)
        linked_uid = (
            active_session[0]
            if mode == "link" and active_session and active_session[1] > self.clock()
            else None
        )
        if mode == "link" and not linked_uid:
            raise web.HTTPUnauthorized(text="Sign in again before connecting a social account.")
        state = secrets.token_urlsafe(32)
        timezone = str(request.query.get("timezone", "") or "").strip()
        try:
            ZoneInfo(timezone)
        except (ZoneInfoNotFoundError, ValueError, TypeError):
            timezone = "America/Regina"
        self.oauth_states[hashlib.sha256(state.encode()).hexdigest()] = {
            "provider": provider,
            "expires": self.clock() + OAUTH_STATE_TTL,
            "session_key": session_key if linked_uid else "",
            "linked_uid": linked_uid,
            "timezone": timezone,
        }
        query = {
            "client_id": provider_config["client_id"],
            "redirect_uri": provider_config["redirect_uri"],
            "response_type": "code",
            "state": state,
        }
        if provider == "google":
            query.update({"scope": "openid email profile", "prompt": "select_account"})
        else:
            query.update({"scope": "public_profile,email"})
        return web.json_response(
            {"url": f"{OAUTH_AUTHORIZE_URLS[provider]}?{urlencode(query)}"}
        )

    # ERROR_HANDLING_EXCLUDE: OAuth callback translates failures to safe redirects.
    async def _oauth_link_session(self, pending):
        """Resolve a still-active browser session before connecting an identity."""
        saved_session = self.sessions.get(pending["session_key"])
        if (
            not saved_session
            or saved_session[1] <= self.clock()
            or saved_session[0] != pending["linked_uid"]
        ):
            return None
        current = await asyncio.to_thread(self.accounts.get, saved_session[0])
        if (
            current.get("account_status") != "active"
            or current.get("email", "").casefold() != saved_session[2]
        ):
            return None
        return saved_session[0], current

    # ERROR_HANDLING_EXCLUDE: OAuth callback translates failures to safe redirects.
    async def _oauth_create_account(self, provider, identity, pending):
        """Recheck identity ownership and create an account while the caller holds the link lock."""
        linked_match = await asyncio.to_thread(
            self.accounts.by_oauth, provider, identity.subject
        )
        if linked_match and linked_match[1].get("account_status") == "active":
            return linked_match
        if not await asyncio.to_thread(self.accounts.email_exists, identity.email):
            uid = await asyncio.to_thread(
                self.accounts.create,
                identity.email,
                identity.display_name.strip()[:100],
                pending.get("timezone") or "America/Regina",
                "",
            )
            if not uid:
                raise DataError("OAuth account could not be created")
            created_account = await asyncio.to_thread(self.accounts.get, uid)
            result = await asyncio.to_thread(
                self.accounts.link_oauth,
                uid,
                provider,
                identity.subject,
            )
            if result not in {"linked", "already_linked"}:
                raise DataError("OAuth account could not be linked")
            return uid, created_account
        return None

    # ERROR_HANDLING_EXCLUDE: OAuth callback intentionally maps all failures to safe redirects.
    async def oauth_callback(self, request):
        """Validate a social callback, link its identity, and start a session."""
        provider = request.match_info["provider"]
        values = request.query
        state = values.get("state", "")
        state_key = hashlib.sha256(str(state).encode()).hexdigest()
        pending = self.oauth_states.pop(state_key, None)
        return_path = "/app.html" if pending and pending.get("linked_uid") else "/login.html"
        if (
            provider not in OAUTH_PROVIDERS
            or values.get("error")
            or not pending
            or pending["provider"] != provider
            or pending["expires"] <= self.clock()
        ):
            return web.HTTPFound(self.website_redirect(return_path, social="cancelled"))
        provider_config = self.oauth_provider_config(provider)
        code = values.get("code", "")
        if not provider_config or not isinstance(code, str) or not 1 <= len(code) <= 2048:
            return web.HTTPFound(self.website_redirect(return_path, social="unavailable"))
        oauth_stage = "identity_exchange"
        try:
            identity = await self.oauth_identity(
                provider,
                code,
                client_id=provider_config["client_id"],
                client_secret=provider_config["client_secret"],
                redirect_uri=provider_config["redirect_uri"],
            )
            if not isinstance(identity, OAuthIdentity):
                raise ValidationError("OAuth identity was invalid")
            oauth_stage = "account_resolution"
            linked_match = await asyncio.to_thread(
                self.accounts.by_oauth, provider, identity.subject
            )
            target = None
            if pending.get("linked_uid"):
                target = await self._oauth_link_session(pending)
                if target is None:
                    return web.HTTPFound(
                        self.website_redirect("/login.html", social="expired")
                    )
                if linked_match and linked_match[0] != target[0]:
                    return web.HTTPFound(
                        self.website_redirect("/app.html", social="in-use")
                    )
            elif linked_match:
                target = linked_match
            elif identity.email and identity.email_verified:
                target = await asyncio.to_thread(self.accounts.by_email, identity.email)
            if (
                not pending.get("linked_uid")
                and (not target or target[1].get("account_status") != "active")
                and provider in {"google", "facebook"}
                and identity.email_verified
                and _valid_account_email(identity.email)
                and not await asyncio.to_thread(self.accounts.email_exists, identity.email)
            ):
                async with self.oauth_link_lock:
                    oauth_stage = "account_creation"
                    created_target = await self._oauth_create_account(
                        provider, identity, pending
                    )
                    if created_target:
                        target = created_target
                        linked_match = target
            if (
                not target
                and provider == "facebook"
                and not identity.email
                and not pending.get("linked_uid")
            ):
                return web.HTTPFound(
                    self.website_redirect("/login.html", social="no-email")
                )
            if not target or target[1].get("account_status") != "active":
                return web.HTTPFound(
                    self.website_redirect("/login.html", social="not-linked")
                )
            if not linked_match:
                async with self.oauth_link_lock:
                    oauth_stage = "identity_link"
                    # Recheck uniqueness after provider I/O and before the write.
                    linked_match = await asyncio.to_thread(
                        self.accounts.by_oauth, provider, identity.subject
                    )
                    if linked_match and linked_match[0] != target[0]:
                        return web.HTTPFound(
                            self.website_redirect(return_path, social="in-use")
                        )
                    result = await asyncio.to_thread(
                        self.accounts.link_oauth,
                        target[0],
                        provider,
                        identity.subject,
                    )
                    if result not in {"linked", "already_linked"}:
                        raise DataError("OAuth account could not be linked")
            landing = _signed_in_path(
                target[1], linking=bool(pending.get("linked_uid"))
            )
            response = web.HTTPFound(
                self.website_redirect(landing, social=f"{provider}-connected")
            )
            oauth_stage = "session_start"
            return self.start_session(
                target[0],
                target[1].get("email", ""),
                response,
                auth_method="oauth",
            )
        except Exception as exc:
            logger.exception(
                "Website OAuth sign-in failed",
                provider=provider,
                stage=oauth_stage,
                correlation_id=state_key[:12],
                error_type=type(exc).__name__,
                redact_exception=True,
            )
            return web.HTTPFound(self.website_redirect(return_path, social="error"))

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def discord_start(self, request):
        """Create a short-lived Discord OAuth state and authorization URL."""
        await self.authenticated_account(request)
        if not self.discord_available():
            raise web.HTTPServiceUnavailable(
                text="Discord connection is not configured yet. Please ask your MHM administrator."
            )
        if len(self.discord_states) >= 10000:
            raise web.HTTPTooManyRequests(
                text="MHM has reached its request or session limit and could not finish this request. Keep your entries and wait a few minutes; check account status before resubmitting a change."
            )
        next_path = request.query.get("next", "/app.html")
        if next_path not in {"/app.html", "/setup.html"}:
            raise web.HTTPBadRequest(text="Choose a valid return page.")
        state = secrets.token_urlsafe(32)
        self.discord_states[hashlib.sha256(state.encode()).hexdigest()] = (
            hashlib.sha256(request.cookies.get(COOKIE, "").encode()).hexdigest(),
            self.clock() + DISCORD_STATE_TTL,
            next_path,
        )
        query = urlencode(
            {
                "client_id": str(config.DISCORD_APPLICATION_ID),
                "response_type": "code",
                "redirect_uri": self.discord_redirect_uri(),
                "scope": "identify",
                "state": state,
                "prompt": "consent",
            }
        )
        return web.json_response({"url": f"{DISCORD_AUTHORIZE_URL}?{query}"})

    # ERROR_HANDLING_EXCLUDE: OAuth callback intentionally maps all failures to safe redirects.
    async def discord_callback(self, request):
        """Validate the Discord callback and link the identity to the active account."""
        error = request.query.get("error")
        state = request.query.get("state", "")
        state_key = hashlib.sha256(state.encode()).hexdigest()
        pending = self.discord_states.pop(state_key, None)
        return_path = (
            pending[2]
            if pending and len(pending) > 2 and pending[2] in {"/app.html", "/setup.html"}
            else "/app.html"
        )
        if error or not pending or pending[1] <= self.clock():
            return web.HTTPFound(self.website_redirect(return_path, discord="cancelled"))
        if not self.discord_available():
            return web.HTTPFound(self.website_redirect(return_path, discord="unavailable"))
        code = request.query.get("code", "")
        if not code or len(code) > 2048:
            return web.HTTPFound(self.website_redirect(return_path, discord="error"))
        try:
            uid, _ = await self.authenticated_account(request)
            session_key = hashlib.sha256(
                request.cookies.get(COOKIE, "").encode()
            ).hexdigest()
            if not secrets.compare_digest(session_key, pending[0]):
                raise web.HTTPUnauthorized(text="Please log in to continue.")
            discord_user_id, discord_username = await self.discord_identity(
                code,
                client_id=config.DISCORD_APPLICATION_ID,
                client_secret=config.DISCORD_CLIENT_SECRET,
                redirect_uri=self.discord_redirect_uri(),
            )
            async with self.discord_link_lock:
                # Logout, expiry, or suspension during Discord's network request
                # must prevent the subsequent account write.
                await self.authenticated_account(request)
                result = await asyncio.to_thread(
                    self.accounts.link_discord, uid, discord_user_id, discord_username
                )
            if result == "already_linked":
                return web.HTTPFound(self.website_redirect(return_path, discord="in-use"))
            if result == "different_linked":
                return web.HTTPFound(
                    self.website_redirect(return_path, discord="account-linked")
                )
            if result != "linked":
                raise DataError("Discord account could not be linked")
        except web.HTTPUnauthorized:
            return web.HTTPFound(self.website_redirect("/login.html", discord="expired"))
        except Exception:
            logger.error("Website Discord connection failed", exc_info=True)
            return web.HTTPFound(self.website_redirect(return_path, discord="error"))
        return web.HTTPFound(self.website_redirect(return_path, discord="connected"))

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def request_action(self, request):
        """Queue an authenticated one-off delivery request for the MHM service."""
        uid, _ = await self.authenticated_account(request)
        data = await self.body(request)
        action = data.get("action")
        allowed_fields = {
            "test_message": {"action", "category"},
            "checkin_prompt": {"action"},
        }
        if action not in allowed_fields or set(data) != allowed_fields[action]:
            raise web.HTTPBadRequest(text="Choose a valid request action.")
        documents = await asyncio.to_thread(self.accounts.documents, uid)
        account_data = documents.get("account") or {}
        features = account_data.get("features") or {}
        preferences = documents.get("preferences") or {}
        channel = (preferences.get("channel") or {}).get("type")
        if channel not in {"email", "discord", "sms", "whatsapp"}:
            raise web.HTTPBadRequest(text="Choose a delivery channel in your settings first.")

        from core.service_utilities import get_flags_dir
        from core.time_utilities import now_timestamp_full
        from storage.service_flag_storage import write_service_flag_json

        if action == "test_message":
            category = data["category"]
            options = await asyncio.to_thread(self.accounts.settings_options, uid)
            if not isinstance(category, str) or category not in options.get("categories", []):
                raise web.HTTPBadRequest(text="Choose an available message category.")
            filename = f"test_message_request_{uid}_{category}.flag"
            payload = {
                "user_id": uid,
                "category": category,
                "timestamp": now_timestamp_full(),
                "source": "website",
            }
            message = "Your test message was queued for delivery."
        elif action == "checkin_prompt":
            if features.get("checkins") != "enabled":
                raise web.HTTPBadRequest(text="Enable check-ins before requesting one.")
            filename = f"checkin_prompt_request_{uid}.flag"
            payload = {
                "user_id": uid,
                "timestamp": now_timestamp_full(),
                "source": "website",
            }
            message = "Your check-in was queued for delivery."
        self.throttle(("request-action", uid), 10, 60)
        request_file = Path(get_flags_dir()) / filename
        if not await asyncio.to_thread(
            write_service_flag_json,
            request_file,
            payload,
            audit_reason="website_delivery_request",
            audit_extra={"user_id": uid, "action": action},
        ):
            raise web.HTTPServiceUnavailable(
                text="MHM could not confirm that the delivery request was queued. It may already be queued. Check your messages and service status before requesting another delivery."
            )
        return web.json_response({"ok": True, "message": message})

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def logout(self, request):
        """Revoke the current session cookie and clear it from the browser."""
        key = hashlib.sha256(request.cookies.get(COOKIE, "").encode()).hexdigest()
        session = self.sessions.pop(key, None)
        if session:
            uid = session[0]

            # ERROR_HANDLING_EXCLUDE: Logout cleanup runs inside the gateway route.
            def clear_open_checkin():
                """Drop an in-progress check-in so the next login starts fresh."""
                from communication.message_processing.conversation_flow_manager import (
                    conversation_manager,
                )
                from communication.message_processing.flows.flow_constants import (
                    FLOW_CHECKIN,
                )

                state = conversation_manager.user_states.get(uid)
                if isinstance(state, dict) and state.get("flow") == FLOW_CHECKIN:
                    conversation_manager._clear_flow_state(uid, mark_completion=False)

            await asyncio.to_thread(clear_open_checkin)
        response = web.json_response({"ok": True})
        response.del_cookie(COOKIE, path="/api/")
        return response

    # ERROR_HANDLING_EXCLUDE: Route failures are translated by the gateway middleware.
    async def setup_complete(self, request):
        """Record that website first-run setup is finished, even with no features on."""
        uid, _current = await self.authenticated_account(request)
        if not await asyncio.to_thread(self.accounts.mark_setup_complete, uid):
            raise web.HTTPServiceUnavailable(
                text="MHM could not confirm that setup was marked complete. Earlier setup steps remain saved. Reload setup to check progress before choosing Finish again."
            )
        return web.json_response({"needs_setup": False})


def create_web_app(
    *,
    accounts=None,
    mailer=None,
    origin=None,
    proxy_secret=None,
    clock=time.monotonic,
    discord_identity=None,
    oauth_identity=None,
    billing=None,
):
    """Construct an injectable gateway; tests use isolated account and email adapters."""
    accounts = accounts or MHMAccounts()
    test_mailer = mailer is not None
    mailer = mailer or send_code
    origin = origin or config.WEB_PUBLIC_ORIGIN
    proxy_secret = config.WEB_PROXY_SECRET if proxy_secret is None else proxy_secret
    try:
        parsed = urlsplit(origin)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError("WEB_PUBLIC_ORIGIN must be a valid URL origin") from exc
    local = parsed.scheme == "http" and parsed.hostname in {"localhost", "127.0.0.1"}
    if (
        parsed.path
        or parsed.query
        or parsed.fragment
        or not parsed.netloc
        or parsed.username
        or parsed.password
    ):
        raise ConfigurationError(
            "WEB_PUBLIC_ORIGIN must be an exact origin without a path"
        )
    if not local and (parsed.scheme != "https" or len(proxy_secret) < 32):
        raise ConfigurationError(
            "Production web access requires HTTPS and a WEB_PROXY_SECRET of at least 32 characters"
        )
    challenges = {}
    sessions = {}
    limits = {}
    verification_lock = asyncio.Lock()
    settings_lock = asyncio.Lock()
    health_lock = asyncio.Lock()
    discord_link_lock = asyncio.Lock()
    oauth_link_lock = asyncio.Lock()
    billing_lock = asyncio.Lock()
    discord_states = {}
    oauth_states = {}
    health_connecting = set()
    discord_identity = discord_identity or _fetch_discord_identity
    oauth_identity = oauth_identity or _fetch_oauth_identity
    billing = billing or StripeBillingClient.from_config()

    gateway = WebGateway(
        accounts=accounts,
        test_mailer=test_mailer,
        mailer=mailer,
        origin=origin,
        proxy_secret=proxy_secret,
        clock=clock,
        local=local,
        challenges=challenges,
        sessions=sessions,
        limits=limits,
        verification_lock=verification_lock,
        settings_lock=settings_lock,
        health_lock=health_lock,
        discord_link_lock=discord_link_lock,
        oauth_link_lock=oauth_link_lock,
        billing_lock=billing_lock,
        discord_states=discord_states,
        oauth_states=oauth_states,
        health_connecting=health_connecting,
        discord_identity=discord_identity,
        oauth_identity=oauth_identity,
        billing=billing,
    )
    app = web.Application(middlewares=[gateway.guard], client_max_size=MAX_WEB_REQUEST_BYTES)
    app.router.add_post("/api/auth/password", gateway.password_login)
    app.router.add_post("/api/auth/password/setup", gateway.password_setup)
    app.router.add_post("/api/auth/request-code", gateway.request_code)
    app.router.add_post("/api/auth/verify", gateway.verify)
    app.router.add_post("/api/auth/logout", gateway.logout)
    app.router.add_get("/api/auth/oauth/providers", gateway.oauth_providers)
    app.router.add_get("/api/auth/oauth/{provider}/start", gateway.oauth_start)
    app.router.add_get("/api/auth/oauth/{provider}/callback", gateway.oauth_callback)
    app.router.add_get("/api/auth/discord/start", gateway.discord_start)
    app.router.add_get("/api/auth/discord/callback", gateway.discord_callback)
    app.router.add_get("/api/account", gateway.account)
    app.router.add_post("/api/account/setup-complete", gateway.setup_complete)
    app.router.add_post("/api/account/connections", gateway.account_connections)
    app.router.add_get("/api/account/export", gateway.account_export)
    app.router.add_post("/api/account/delete", gateway.account_delete)
    app.router.add_post("/api/billing/checkout", gateway.billing_checkout)
    app.router.add_post("/api/billing/portal", gateway.billing_portal)
    app.router.add_post("/api/billing/webhook", gateway.billing_webhook)
    from core.web_sms import register_sms_routes

    register_sms_routes(app, gateway)
    from core.web_whatsapp import register_whatsapp_routes

    register_whatsapp_routes(app, gateway)
    register_settings_routes(app, gateway)
    register_privacy_routes(app, gateway)
    register_health_routes(app, gateway)

    register_task_routes(app, gateway)
    register_message_routes(app, gateway)
    app.router.add_post("/api/actions", gateway.request_action)

    register_checkin_routes(app, gateway)
    register_chat_routes(app, gateway)
    register_notes_routes(app, gateway)

    register_asset_routes(app, gateway)
    return app
