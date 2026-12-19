# config.py
"""
Configuration management for MHM.
Handles environment variables, validation, and system settings.
"""

import os
import contextlib
import logging
from pathlib import Path
from typing import Any

from dotenv import dotenv_values, load_dotenv

from core.error_handling import handle_configuration_error, handle_errors
from core.resource_paths import shipped_resource_path


class ConfigValidationError(Exception):
    """Custom exception for configuration validation errors with detailed information."""

    @handle_errors("initializing config error", default_return=None)
    def __init__(
        self,
        message: str,
        missing_configs: list[str] | None = None,
        warnings: list[str] | None = None,
    ):
        """Initialize the object."""
        super().__init__(message)
        self.missing_configs = missing_configs or []
        self.warnings = warnings or []


# Load environment variables (tolerant mode)
with contextlib.suppress(Exception):
    # do not raise on parsing issues; warnings are logged by python-dotenv itself
    load_dotenv(override=False, verbose=False)

# Browser account gateway. Production requests arrive through the website Worker.
WEB_PUBLIC_ORIGIN = os.getenv("WEB_PUBLIC_ORIGIN", "http://localhost:8080").rstrip("/")
WEB_PROXY_SECRET = os.getenv("WEB_PROXY_SECRET", "")
WEB_GATEWAY_ENABLED = os.getenv("WEB_GATEWAY_ENABLED", "true").lower() in {"1", "true", "yes"}
WEB_GATEWAY_HOST = os.getenv("WEB_GATEWAY_HOST", "127.0.0.1")
WEB_GATEWAY_PORT = int(os.getenv("WEB_GATEWAY_PORT", "8080"))
# Stripe-hosted monthly tiers. These values stay server-side;
# only hosted session URLs are returned to the browser.
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_DISCORD_PRICE_ID = os.getenv("STRIPE_DISCORD_PRICE_ID", "")
STRIPE_WHATSAPP_PRICE_ID = os.getenv("STRIPE_WHATSAPP_PRICE_ID", "")
STRIPE_PHONE_PRICE_ID = os.getenv("STRIPE_PHONE_PRICE_ID", "")
STRIPE_PORTAL_CONFIGURATION_ID = os.getenv("STRIPE_PORTAL_CONFIGURATION_ID", "")
BILLING_PLANS = {
    "discord": {"name": "Discord", "amount": 1000, "currency": "cad"},
    "phone": {"name": "Discord + SMS", "amount": 2000, "currency": "cad"},
    "whatsapp": {"name": "WhatsApp", "amount": 2000, "currency": "cad"},
}
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")
BILLING_GRACE_PERIOD_DAYS = int(os.getenv("BILLING_GRACE_PERIOD_DAYS", "3"))
# Optional browser sign-in providers. Redirect URIs default to the matching
# callback below WEB_PUBLIC_ORIGIN when left blank.
GOOGLE_OAUTH_CLIENT_ID = os.getenv("GOOGLE_OAUTH_CLIENT_ID", "")
GOOGLE_OAUTH_CLIENT_SECRET = os.getenv("GOOGLE_OAUTH_CLIENT_SECRET", "")
GOOGLE_OAUTH_REDIRECT_URI = os.getenv("GOOGLE_OAUTH_REDIRECT_URI", "")
FACEBOOK_OAUTH_CLIENT_ID = os.getenv("FACEBOOK_OAUTH_CLIENT_ID", "")
FACEBOOK_OAUTH_CLIENT_SECRET = os.getenv("FACEBOOK_OAUTH_CLIENT_SECRET", "")
FACEBOOK_OAUTH_REDIRECT_URI = os.getenv("FACEBOOK_OAUTH_REDIRECT_URI", "")


@handle_errors("normalizing path", default_return=None)
def _normalize_path(value: str) -> str:
    """Normalize path strings from environment to avoid Windows escape issues.
    - Removes CR/LF control chars
    - Strips surrounding quotes
    - Normalizes separators to OS-specific
    """
    try:
        if value is None:
            return value
        cleaned = (
            value.replace("\r", "").replace("\n", "").strip().strip('"').strip("'")
        )
        cleaned = cleaned.replace("/", os.sep).replace("\\", os.sep)
        return os.path.normpath(cleaned)
    except Exception as e:
        logging.getLogger("mhm.config").error(
            f"Error normalizing path {value!r}: {e}"
        )
        return value  # Return original value on error


# Base data directory (preserve env value formatting to satisfy tests)
# During tests, redirect to TEST_DATA_DIR (defaults to tests/data) for
# complete isolation from real user data. This ensures all test
# artifacts are created under the project tree instead of system temp
# directories.
if os.getenv("MHM_TESTING") == "1":
    BASE_DATA_DIR = os.getenv("TEST_DATA_DIR", "tests/data")
else:
    BASE_DATA_DIR = os.getenv("BASE_DATA_DIR", "data")

# Required to create or restore encrypted backup artifacts. Keep this key in
# the deployment secret store and in an independently recoverable password vault.
BACKUP_ENCRYPTION_KEY = os.getenv("BACKUP_ENCRYPTION_KEY", "").strip()

# Paths - Updated for better organization
USER_INFO_DIR_PATH = _normalize_path(
    os.getenv("USER_INFO_DIR_PATH", str(Path(BASE_DATA_DIR) / "users"))
)
# Fix: Use forward slashes for cross-platform compatibility and avoid path normalization issues
DEFAULT_MESSAGES_DIR_PATH = os.getenv(
    "DEFAULT_MESSAGES_DIR_PATH", str(shipped_resource_path("default_messages"))
)
if os.getenv("MHM_TESTING") == "1":
    # Force default messages dir during tests to avoid absolute path/env variance
    DEFAULT_MESSAGES_DIR_PATH = str(shipped_resource_path("default_messages"))

# OpenAI API configuration (server-side only; never expose the key to the website).
@handle_errors("resolving the OpenAI API key", default_return="")
def _resolve_openai_api_key() -> str:
    """Prefer the local project key over stale keys inherited from desktop apps.

    An explicitly empty local key disables the inherited credential. Deployments
    without a local key continue to use the process environment.
    """
    local_values = dotenv_values(interpolate=False)
    if "OPENAI_API_KEY" in local_values:
        return (local_values["OPENAI_API_KEY"] or "").strip()
    return os.getenv("OPENAI_API_KEY", "").strip()


OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
OPENAI_API_KEY = _resolve_openai_api_key()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.4-mini").strip()
# App input budget, deliberately smaller than the model context window.
AI_CONTEXT_TOKENS = int(os.getenv("AI_CONTEXT_TOKENS", "16384"))

# AI System Prompt Configuration
AI_SYSTEM_PROMPT_PATH = os.getenv(
    "AI_SYSTEM_PROMPT_PATH",
    str(shipped_resource_path("prompts", "assistant_system_prompt.txt")),
)
AI_USE_CUSTOM_PROMPT = os.getenv("AI_USE_CUSTOM_PROMPT", "true").lower() == "true"


# AI Performance Configuration
AI_TIMEOUT_SECONDS = int(
    os.getenv("AI_TIMEOUT_SECONDS", "30")
)  # Increased timeout for resource-constrained systems
AI_BATCH_SIZE = int(os.getenv("AI_BATCH_SIZE", "4"))  # For batch processing
AI_CUDA_WARMUP = (
    os.getenv("AI_CUDA_WARMUP", "false").lower() == "true"
)  # Disabled for OpenAI
AI_CACHE_RESPONSES = os.getenv("AI_CACHE_RESPONSES", "true").lower() == "true"

# AI Usage Policy Configuration
# ``automatic`` preserves current behavior; ``manual`` allows explicit task
# breakdown only. ``off`` prevents model requests while keeping core behavior.
AI_USAGE_MODE = os.getenv("AI_USAGE_MODE", "automatic").strip().lower()
AI_DISABLED_FEATURES = os.getenv("AI_DISABLED_FEATURES", "")

# OpenAI AI Model Configuration - Centralized Timeouts and Confidence Thresholds
AI_CONNECTION_TEST_TIMEOUT = int(
    os.getenv("AI_CONNECTION_TEST_TIMEOUT", "15")
)  # Timeout for testing OpenAI connection
AI_API_CALL_TIMEOUT = int(
    os.getenv("AI_API_CALL_TIMEOUT", "15")
)  # Default timeout for OpenAI API calls
AI_COMMAND_PARSING_TIMEOUT = int(
    os.getenv("AI_COMMAND_PARSING_TIMEOUT", "15")
)  # Timeout for AI-enhanced command parsing
AI_PERSONALIZED_MESSAGE_TIMEOUT = int(
    os.getenv("AI_PERSONALIZED_MESSAGE_TIMEOUT", "40")
)  # Longer timeout for personalized messages
AI_CONTEXTUAL_RESPONSE_TIMEOUT = int(
    os.getenv("AI_CONTEXTUAL_RESPONSE_TIMEOUT", "35")
)  # Timeout for contextual responses
AI_QUICK_RESPONSE_TIMEOUT = int(
    os.getenv("AI_QUICK_RESPONSE_TIMEOUT", "8")
)  # Shorter timeout for real-time interactions

# Command Parsing Confidence Thresholds
AI_RULE_BASED_HIGH_CONFIDENCE_THRESHOLD = float(
    os.getenv("AI_RULE_BASED_HIGH_CONFIDENCE_THRESHOLD", "0.8")
)  # Threshold for high-confidence rule-based parsing
AI_AI_ENHANCED_CONFIDENCE_THRESHOLD = float(
    os.getenv("AI_AI_ENHANCED_CONFIDENCE_THRESHOLD", "0.6")
)  # Threshold for using AI-enhanced parsing results
AI_RULE_BASED_FALLBACK_THRESHOLD = float(
    os.getenv("AI_RULE_BASED_FALLBACK_THRESHOLD", "0.3")
)  # Threshold for fallback to rule-based parsing
AI_AI_PARSING_BASE_CONFIDENCE = float(
    os.getenv("AI_AI_PARSING_BASE_CONFIDENCE", "0.7")
)  # Base confidence for successful AI parsing
AI_AI_PARSING_PARTIAL_CONFIDENCE = float(
    os.getenv("AI_AI_PARSING_PARTIAL_CONFIDENCE", "0.6")
)
AI_ACTION_PLANNER_ENABLED = (
    os.getenv("AI_ACTION_PLANNER_ENABLED", "true").lower() == "true"
)
AI_ACTION_PLAN_MIN_CONFIDENCE = float(
    os.getenv("AI_ACTION_PLAN_MIN_CONFIDENCE", "0.6")
)  # Confidence for partial AI parsing results

# AI Response Length Configuration - Centralized limits for AI chatbot responses only
# Note: These limits apply ONLY to AI chatbot responses, not system-generated messages
AI_MAX_RESPONSE_LENGTH = int(
    os.getenv("AI_MAX_RESPONSE_LENGTH", "1200")
)  # Maximum character length for AI-generated responses
AI_MAX_RESPONSE_WORDS = (
    int(os.getenv("AI_MAX_RESPONSE_WORDS", "0")) or None
)  # Optional word limit (0 = disabled)
AI_MAX_RESPONSE_TOKENS = int(
    os.getenv("AI_MAX_RESPONSE_TOKENS", "300")
)  # Maximum tokens for AI responses
AI_MIN_RESPONSE_LENGTH = int(
    os.getenv("AI_MIN_RESPONSE_LENGTH", "50")
)  # Minimum character length to avoid too-short responses

# AI Temperature Configuration - Controls response randomness for different modes
AI_CHAT_TEMPERATURE = float(
    os.getenv("AI_CHAT_TEMPERATURE", "0.7")
)  # Chat mode: conversational and varied
AI_COMMAND_TEMPERATURE = float(
    os.getenv("AI_COMMAND_TEMPERATURE", "0.0")
)  # Command parsing: deterministic classification
AI_CLARIFICATION_TEMPERATURE = float(
    os.getenv("AI_CLARIFICATION_TEMPERATURE", "0.1")
)  # Clarification: consistent clarification requests

# User Context Caching
CONTEXT_CACHE_TTL = int(os.getenv("CONTEXT_CACHE_TTL", "300"))  # 5 minutes
CONTEXT_CACHE_MAX_SIZE = int(os.getenv("CONTEXT_CACHE_MAX_SIZE", "100"))

# AI Response Cache Configuration
AI_RESPONSE_CACHE_TTL = int(os.getenv("AI_RESPONSE_CACHE_TTL", "300"))  # 5 minutes

# File Organization Settings
AUTO_CREATE_USER_DIRS = os.getenv("AUTO_CREATE_USER_DIRS", "true").lower() == "true"

# Service and Flag Files Configuration
MHM_FLAGS_DIR = os.getenv(
    "MHM_FLAGS_DIR"
)  # Directory for service flag files (defaults to project root)

# Test Environment Configuration
TEST_LOGS_DIR = os.getenv(
    "TEST_LOGS_DIR"
)  # Test logs directory (defaults to tests/logs)
TEST_DATA_DIR = os.getenv(
    "TEST_DATA_DIR"
)  # Test data directory (defaults to tests/data)

# Logging Configuration
LOG_LEVEL = os.getenv(
    "LOG_LEVEL", "WARNING"
).upper()  # Default to WARNING for quiet operation
LOG_MAX_BYTES = int(os.getenv("LOG_MAX_BYTES", "5242880"))  # 5MB default
LOG_BACKUP_COUNT = int(
    os.getenv("LOG_BACKUP_COUNT", "7")
)  # Keep 7 backup files (standardized for consistency)
LOG_COMPRESS_BACKUPS = (
    os.getenv("LOG_COMPRESS_BACKUPS", "false").lower() == "true"
)  # Compress old logs

# New organized logging structure
# In test mode, route all logs to tests/logs/ instead of logs/
if os.getenv("MHM_TESTING") == "1":
    _default_logs_dir = os.getenv("LOGS_DIR") or str(Path("tests") / "logs")
else:
    _default_logs_dir = "logs"
LOGS_DIR = _normalize_path(
    os.getenv("LOGS_DIR", _default_logs_dir)
)  # Main logs directory
LOG_BACKUP_DIR = _normalize_path(
    os.getenv("LOG_BACKUP_DIR", str(Path(LOGS_DIR) / "backups"))
)  # Backup directory for rotated logs
LOG_ARCHIVE_DIR = _normalize_path(
    os.getenv("LOG_ARCHIVE_DIR", str(Path(LOGS_DIR) / "archive"))
)  # Archive directory for old logs

# Component-specific log files
LOG_MAIN_FILE = _normalize_path(
    os.getenv("LOG_MAIN_FILE", str(Path(LOGS_DIR) / "app.log"))
)  # Main application log
LOG_DISCORD_FILE = _normalize_path(
    os.getenv("LOG_DISCORD_FILE", str(Path(LOGS_DIR) / "discord.log"))
)  # Discord bot log
LOG_AI_FILE = _normalize_path(
    os.getenv("LOG_AI_FILE", str(Path(LOGS_DIR) / "ai.log"))
)  # AI interactions log
LOG_USER_ACTIVITY_FILE = _normalize_path(
    os.getenv("LOG_USER_ACTIVITY_FILE", str(Path(LOGS_DIR) / "user_activity.log"))
)  # User activity log
LOG_ERRORS_FILE = _normalize_path(
    os.getenv("LOG_ERRORS_FILE", str(Path(LOGS_DIR) / "errors.log"))
)  # Errors only log
LOG_COMMUNICATION_MANAGER_FILE = _normalize_path(
    os.getenv(
        "LOG_COMMUNICATION_MANAGER_FILE",
        str(Path(LOGS_DIR) / "communication_manager.log"),
    )
)  # Communication manager log
LOG_EMAIL_FILE = _normalize_path(
    os.getenv("LOG_EMAIL_FILE", str(Path(LOGS_DIR) / "email.log"))
)  # Email channel log
LOG_UI_FILE = _normalize_path(
    os.getenv("LOG_UI_FILE", str(Path(LOGS_DIR) / "ui.log"))
)  # UI interactions log
LOG_FILE_OPS_FILE = _normalize_path(
    os.getenv("LOG_FILE_OPS_FILE", str(Path(LOGS_DIR) / "file_ops.log"))
)  # File operations log
LOG_SCHEDULER_FILE = _normalize_path(
    os.getenv("LOG_SCHEDULER_FILE", str(Path(LOGS_DIR) / "scheduler.log"))
)  # Scheduler log
LOG_GOOGLE_HEALTH_FILE = _normalize_path(
    os.getenv("LOG_GOOGLE_HEALTH_FILE", str(Path(LOGS_DIR) / "google_health.log"))
)  # Google Health integration log
LOG_AI_DEV_TOOLS_FILE = _normalize_path(
    os.getenv("LOG_AI_DEV_TOOLS_FILE", str(Path(LOGS_DIR) / "ai_dev_tools.log"))
)  # AI development tools log

# Stdlib logger avoids importing core.logger while config constants are initialized
# (get_component_logger pulls paths from this module; bootstrap order matters).
logger = logging.getLogger("mhm.main")

# Communication Channel Configurations (non-blocking)


EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER")
EMAIL_IMAP_SERVER = os.getenv("EMAIL_IMAP_SERVER")
EMAIL_SMTP_USERNAME = os.getenv("EMAIL_SMTP_USERNAME")
EMAIL_SMTP_PASSWORD = os.getenv("EMAIL_SMTP_PASSWORD")
if not all(
    [EMAIL_SMTP_SERVER, EMAIL_IMAP_SERVER, EMAIL_SMTP_USERNAME, EMAIL_SMTP_PASSWORD]
):
    logger.warning("Email configuration incomplete - Email channel will be disabled")

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
# Optional: Discord application ID for slash command sync
_app_id_env = os.getenv("DISCORD_APPLICATION_ID")
DISCORD_APPLICATION_ID = (
    int(_app_id_env) if _app_id_env and _app_id_env.isdigit() else None
)
# Optional Discord OAuth2 credentials used by the website account connector.
DISCORD_CLIENT_SECRET = os.getenv("DISCORD_CLIENT_SECRET", "")
DISCORD_OAUTH_REDIRECT_URI = os.getenv("DISCORD_OAUTH_REDIRECT_URI", "")
# Discord webhook configuration for installation events
DISCORD_PUBLIC_KEY = os.getenv(
    "DISCORD_PUBLIC_KEY", ""
)  # Public key for webhook signature verification
DISCORD_WEBHOOK_PORT = int(
    os.getenv("DISCORD_WEBHOOK_PORT", "8080")
)  # Port for webhook server
# Auto-launch ngrok for webhook tunneling (development only)
DISCORD_AUTO_NGROK = os.getenv("DISCORD_AUTO_NGROK", "false").lower() in (
    "true",
    "1",
    "yes",
)
if not DISCORD_BOT_TOKEN:
    logger.warning("DISCORD_BOT_TOKEN not found - Discord channel will be disabled")


SMS_SIMULATION_ENABLED = os.getenv("SMS_SIMULATION_ENABLED", "false").lower() in (
    "true", "1", "yes",
)
SMS_OWNER_USER_ID = os.getenv("SMS_OWNER_USER_ID", "").strip()
SMS_TWILIO_ENABLED = os.getenv("SMS_TWILIO_ENABLED", "false").lower() in ("true", "1", "yes")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "")
SMS_PUBLIC_BASE_URL = os.getenv("SMS_PUBLIC_BASE_URL", "").rstrip("/")
SMS_WEBHOOK_PORT = int(os.getenv("SMS_WEBHOOK_PORT", "8082"))


# Direct Meta Cloud API; credentials are never exposed to the browser.
WHATSAPP_ENABLED = os.getenv("WHATSAPP_ENABLED", "false").lower() in {"true", "1", "yes"}
WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN", "")
WHATSAPP_APP_SECRET = os.getenv("WHATSAPP_APP_SECRET", "")
WHATSAPP_VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "")
WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "")
WHATSAPP_BUSINESS_ACCOUNT_ID = os.getenv("WHATSAPP_BUSINESS_ACCOUNT_ID", "")
WHATSAPP_PHONE_NUMBER = os.getenv("WHATSAPP_PHONE_NUMBER", "")
WHATSAPP_API_VERSION = os.getenv("WHATSAPP_API_VERSION", "v27.0")
WHATSAPP_WEBHOOK_PORT = int(os.getenv("WHATSAPP_WEBHOOK_PORT", "8083"))
WHATSAPP_NOTIFICATION_TEMPLATE = os.getenv("WHATSAPP_NOTIFICATION_TEMPLATE", "")
WHATSAPP_TEMPLATE_LANGUAGE = os.getenv("WHATSAPP_TEMPLATE_LANGUAGE", "en_US")


@handle_errors("getting available channels", default_return=[])
def get_available_channels() -> list[str]:
    """
    Get list of available communication channels based on configuration.

    Returns:
        List[str]: List of available channel names that can be used with ChannelFactory
    """
    try:
        available_channels = []

        # Check email configuration
        if all(
            [
                EMAIL_SMTP_SERVER,
                EMAIL_IMAP_SERVER,
                EMAIL_SMTP_USERNAME,
                EMAIL_SMTP_PASSWORD,
            ]
        ):
            available_channels.append("email")

        # Check Discord configuration
        if DISCORD_BOT_TOKEN:
            available_channels.append("discord")

        if SMS_SIMULATION_ENABLED or SMS_TWILIO_ENABLED:
            available_channels.append("sms")
        if WHATSAPP_ENABLED:
            available_channels.append("whatsapp")
        available_channels.append("website")

        return available_channels
    except Exception as e:
        logger.error(f"Error getting available channels: {e}")
        return []


@handle_errors("getting channel class mapping", default_return={})
def get_channel_class_mapping() -> dict[str, str]:
    """
    Get mapping of channel names to their class names for dynamic imports.

    Returns:
        Dict[str, str]: Mapping of channel name to fully qualified class name
    """
    try:
        return {
            "email": "communication.communication_channels.email.bot.EmailBot",
            "discord": "communication.communication_channels.discord.bot.DiscordBot",
            "website": "communication.communication_channels.website.bot.WebsiteBot",
            "sms": "communication.communication_channels.sms.bot.SmsBot",
            "whatsapp": "communication.communication_channels.whatsapp.bot.WhatsAppBot",
        }
    except Exception as e:
        logger.error(f"Error getting channel class mapping: {e}")
        return {}


# Scheduler Configuration
SCHEDULER_INTERVAL = int(os.getenv("SCHEDULER_INTERVAL", "60"))

# Google Health API (read-only wellness integration)
@handle_errors("checking google health enabled flag", default_return=False)
def is_google_health_enabled() -> bool:
    """Return whether Google Health integration is enabled (reads env at call time)."""
    return os.getenv("GOOGLE_HEALTH_ENABLED", "false").lower() in (
        "true",
        "1",
        "yes",
    )


GOOGLE_HEALTH_ENABLED = is_google_health_enabled()
GOOGLE_HEALTH_CLIENT_ID = os.getenv("GOOGLE_HEALTH_CLIENT_ID", "")
GOOGLE_HEALTH_CLIENT_SECRET = os.getenv("GOOGLE_HEALTH_CLIENT_SECRET", "")
GOOGLE_HEALTH_REDIRECT_URI = os.getenv(
    "GOOGLE_HEALTH_REDIRECT_URI",
    "http://127.0.0.1:8765/oauth/google-health/callback",
)
_GOOGLE_HEALTH_SCOPE_PREFIX = "https://www.googleapis.com/auth/"
_DEFAULT_GOOGLE_HEALTH_SCOPES = ",".join(
    [
        f"{_GOOGLE_HEALTH_SCOPE_PREFIX}googlehealth.sleep.readonly",
        f"{_GOOGLE_HEALTH_SCOPE_PREFIX}googlehealth.activity_and_fitness.readonly",
        f"{_GOOGLE_HEALTH_SCOPE_PREFIX}googlehealth.health_metrics_and_measurements.readonly",
    ]
)
GOOGLE_HEALTH_SCOPES = os.getenv(
    "GOOGLE_HEALTH_SCOPES", _DEFAULT_GOOGLE_HEALTH_SCOPES
).strip()
GOOGLE_HEALTH_SYNC_TIMES = os.getenv("GOOGLE_HEALTH_SYNC_TIMES", "06:30,18:00")
GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES = int(
    os.getenv("GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES", "10")
)
GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS = int(
    os.getenv("GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS", "3")
)
GOOGLE_HEALTH_BASELINE_WINDOW_DAYS = int(
    os.getenv("GOOGLE_HEALTH_BASELINE_WINDOW_DAYS", "14")
)
GOOGLE_HEALTH_API_BASE_URL = os.getenv(
    "GOOGLE_HEALTH_API_BASE_URL", "https://health.googleapis.com/v4"
)
GOOGLE_HEALTH_OAUTH_CALLBACK_PORT = int(
    os.getenv("GOOGLE_HEALTH_OAUTH_CALLBACK_PORT", "8765")
)
GOOGLE_HEALTH_SYNC_FAILURE_PAUSE_THRESHOLD = int(
    os.getenv("GOOGLE_HEALTH_SYNC_FAILURE_PAUSE_THRESHOLD", "5")
)
GOOGLE_HEALTH_OAUTH_CALLBACK_TIMEOUT_SECONDS = int(
    os.getenv("GOOGLE_HEALTH_OAUTH_CALLBACK_TIMEOUT_SECONDS", "300")
)
GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY = os.getenv(
    "GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY", ""
).strip()

if GOOGLE_HEALTH_ENABLED and not all(
    [GOOGLE_HEALTH_CLIENT_ID, GOOGLE_HEALTH_CLIENT_SECRET]
):
    logger.warning(
        "Google Health enabled but client credentials incomplete — integration will be inert"
    )


# Configuration Validation Functions
@handle_errors("validating core paths", user_friendly=False)
def validate_core_paths() -> tuple[bool, list[str], list[str]]:
    """Validate that all core paths are accessible and can be created if needed."""
    errors = []
    warnings = []

    paths_to_check = [
        ("BASE_DATA_DIR", BASE_DATA_DIR),
        ("USER_INFO_DIR_PATH", USER_INFO_DIR_PATH),
        ("DEFAULT_MESSAGES_DIR_PATH", DEFAULT_MESSAGES_DIR_PATH),
    ]

    for name, path in paths_to_check:
        try:
            path_obj = Path(path)
            if not path_obj.exists():
                # Try to create the directory
                try:
                    # Create directory
                    path_obj.mkdir(parents=True, exist_ok=True)
                    warnings.append(f"Created missing directory: {name} ({path})")
                except Exception as e:
                    error_msg = f"Cannot create directory {name} ({path}): {e}"
                    errors.append(error_msg)
                    handle_configuration_error(e, name, f"creating directory {path}")
            elif not path_obj.is_dir():
                error_msg = f"Path {name} exists but is not a directory: {path}"
                errors.append(error_msg)
            elif not os.access(path, os.W_OK):
                error_msg = f"No write access to directory {name}: {path}"
                errors.append(error_msg)
        except Exception as e:
            error_msg = f"Error validating path {name} ({path}): {e}"
            errors.append(error_msg)
            # Use our error handling for this specific error
            handle_configuration_error(e, name, f"validating path {path}")

    return len(errors) == 0, errors, warnings


@handle_errors(
    "validating AI configuration", default_return=(False, ["Validation failed"], [])
)
def validate_ai_configuration() -> tuple[bool, list[str], list[str]]:
    """Validate AI-related configuration settings."""
    try:
        errors = []
        warnings = []

        from core.ai_usage_configuration import AI_FEATURE_LABELS, read_ai_usage_override

        ai_controls = read_ai_usage_override(BASE_DATA_DIR)
        if ai_controls is None:
            ai_controls = {
                "mode": AI_USAGE_MODE,
                "disabled_features": [
                    part.strip().lower().replace("-", "_").replace(" ", "_")
                    for part in AI_DISABLED_FEATURES.split(",") if part.strip()
                ],
                "source": "environment",
            }
        valid_usage_modes = {"automatic", "manual", "off"}
        if ai_controls["source"] == "invalid":
            errors.append(
                "Desktop AI controls could not be loaded. "
                "Open Admin > AI Controls and save valid settings."
            )
        if ai_controls["mode"] not in valid_usage_modes:
            errors.append(
                "AI_USAGE_MODE must be one of: automatic, manual, off"
            )

        valid_usage_features = set(AI_FEATURE_LABELS)
        configured_disabled_features = set(ai_controls["disabled_features"])
        unknown_disabled_features = sorted(
            configured_disabled_features - valid_usage_features
        )
        if unknown_disabled_features:
            warnings.append(
                "AI_DISABLED_FEATURES contains unknown names: "
                + ", ".join(unknown_disabled_features)
            )

        # Core deterministic features still start without an API key.
        if ai_controls["mode"] != "off":
            if not OPENAI_BASE_URL:
                errors.append("OPENAI_BASE_URL is not configured")
            elif not OPENAI_BASE_URL.startswith("https://"):
                errors.append("OPENAI_BASE_URL must use https://")
            if not OPENAI_API_KEY:
                warnings.append("OPENAI_API_KEY is not configured; AI features use local fallbacks")
            if not OPENAI_MODEL:
                errors.append("OPENAI_MODEL is not configured")
        if AI_CONTEXT_TOKENS < 1024:
            errors.append("AI_CONTEXT_TOKENS must be at least 1024")

        # Check AI performance settings
        if AI_TIMEOUT_SECONDS < 5:
            warnings.append(
                "AI_TIMEOUT_SECONDS is very low (< 5 seconds), may cause timeouts"
            )
        elif AI_TIMEOUT_SECONDS > 300:
            warnings.append(
                "AI_TIMEOUT_SECONDS is very high (> 5 minutes), may cause long waits"
            )

        if AI_BATCH_SIZE < 1:
            errors.append("AI_BATCH_SIZE must be at least 1")
        elif AI_BATCH_SIZE > 20:
            warnings.append(
                "AI_BATCH_SIZE is very high (> 20), may cause memory issues"
            )

        # Check cache settings
        if CONTEXT_CACHE_TTL < 60:
            warnings.append(
                "CONTEXT_CACHE_TTL is very low (< 1 minute), may cause frequent cache misses"
            )
        elif CONTEXT_CACHE_TTL > 3600:
            warnings.append(
                "CONTEXT_CACHE_TTL is very high (> 1 hour), may use excessive memory"
            )

        if CONTEXT_CACHE_MAX_SIZE < 10:
            warnings.append(
                "CONTEXT_CACHE_MAX_SIZE is very low (< 10), may cause frequent cache evictions"
            )
        elif CONTEXT_CACHE_MAX_SIZE > 1000:
            warnings.append(
                "CONTEXT_CACHE_MAX_SIZE is very high (> 1000), may use excessive memory"
            )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating AI configuration: {e}")
        return False, [f"AI configuration validation failed: {e}"], []


@handle_errors(
    "validating communication channels",
    default_return=(False, ["Validation failed"], []),
)
def validate_communication_channels() -> tuple[bool, list[str], list[str]]:
    """Validate communication channel configurations."""
    try:
        errors = []
        warnings = []
        available_channels = []

        # Check email configuration dynamically from environment
        email_config = {
            "EMAIL_SMTP_SERVER": os.getenv("EMAIL_SMTP_SERVER"),
            "EMAIL_IMAP_SERVER": os.getenv("EMAIL_IMAP_SERVER"),
            "EMAIL_SMTP_USERNAME": os.getenv("EMAIL_SMTP_USERNAME"),
            "EMAIL_SMTP_PASSWORD": os.getenv("EMAIL_SMTP_PASSWORD"),
        }

        email_missing = [key for key, value in email_config.items() if not value]
        if email_missing:
            warnings.append(
                f"Email channel disabled - missing: {', '.join(email_missing)}"
            )
        else:
            available_channels.append("email")
            # Validate email format
            email_user = email_config["EMAIL_SMTP_USERNAME"]
            if email_user and "@" not in email_user:
                warnings.append(
                    "EMAIL_SMTP_USERNAME doesn't appear to be a valid email address"
                )

        # Check Discord configuration dynamically from environment
        discord_token = os.getenv("DISCORD_BOT_TOKEN")
        if not discord_token:
            warnings.append(
                "Discord channel disabled - DISCORD_BOT_TOKEN not configured"
            )
        else:
            available_channels.append("discord")
            # Basic Discord token validation (should start with specific pattern)
            if not discord_token.startswith(("MT", "OT", "NT")):
                warnings.append(
                    "DISCORD_BOT_TOKEN doesn't match expected Discord bot token format"
                )

        # If no channels are configured, treat as warning for flexibility
        if not available_channels:
            warnings.append(
                "No communication channels are properly configured. At least one channel (Email or Discord) should be configured."
            )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating communication channels: {e}")
        return False, [f"Communication channels validation failed: {e}"], []


@handle_errors(
    "validating Google Health configuration",
    default_return=(False, ["Validation failed"], []),
)
def validate_google_health_configuration() -> tuple[bool, list[str], list[str]]:
    """Validate Google Health integration settings."""
    errors: list[str] = []
    warnings: list[str] = []

    if not GOOGLE_HEALTH_ENABLED:
        return True, errors, warnings

    if not GOOGLE_HEALTH_CLIENT_ID:
        errors.append("GOOGLE_HEALTH_CLIENT_ID is required when GOOGLE_HEALTH_ENABLED=true")
    if not GOOGLE_HEALTH_CLIENT_SECRET:
        errors.append(
            "GOOGLE_HEALTH_CLIENT_SECRET is required when GOOGLE_HEALTH_ENABLED=true"
        )
    if not GOOGLE_HEALTH_REDIRECT_URI.startswith(("http://", "https://")):
        errors.append("GOOGLE_HEALTH_REDIRECT_URI must be a valid http(s) URL")

    for time_str in parse_google_health_sync_times():
        parts = time_str.split(":")
        if len(parts) != 2:
            errors.append(f"Invalid GOOGLE_HEALTH_SYNC_TIMES entry: {time_str}")
            continue
        try:
            hour, minute = int(parts[0]), int(parts[1])
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                errors.append(f"Invalid sync time out of range: {time_str}")
        except ValueError:
            errors.append(f"Invalid sync time format: {time_str}")

    if GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS < 1:
        errors.append("GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS must be at least 1")
    elif GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS > 30:
        warnings.append("GOOGLE_HEALTH_SYNC_LOOKBACK_DAYS is very high (> 30)")

    if not 7 <= GOOGLE_HEALTH_BASELINE_WINDOW_DAYS <= 90:
        errors.append("GOOGLE_HEALTH_BASELINE_WINDOW_DAYS must be between 7 and 90")

    if GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES < 1:
        errors.append("GOOGLE_HEALTH_TOKEN_REFRESH_MARGIN_MINUTES must be at least 1")

    if "include_granted_scopes" in GOOGLE_HEALTH_SCOPES.lower():
        warnings.append(
            "Do not embed include_granted_scopes in GOOGLE_HEALTH_SCOPES — "
            "it must not be sent to Google Health OAuth"
        )

    if GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY:
        from integrations.google_health.token_crypto import is_valid_fernet_key

        if not is_valid_fernet_key(GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY):
            errors.append(
                "GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY is not a valid Fernet key "
                "(generate with: python -c \"from cryptography.fernet import Fernet; "
                "print(Fernet.generate_key().decode())\")"
            )
    elif GOOGLE_HEALTH_ENABLED:
        warnings.append(
            "GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY is not set — "
            "OAuth tokens are stored in plaintext under data/users/*/health/"
        )

    return len(errors) == 0, errors, warnings


@handle_errors("parsing Google Health sync times", default_return=["06:30", "18:00"])
def parse_google_health_sync_times() -> list[str]:
    """Parse comma-separated HH:MM sync schedule times."""
    raw = GOOGLE_HEALTH_SYNC_TIMES.strip()
    if not raw:
        return ["06:30", "18:00"]
    return [part.strip() for part in raw.split(",") if part.strip()]


@handle_errors("getting Google Health OAuth scopes", default_return=[])
def get_google_health_oauth_scopes() -> list[str]:
    """Return normalized full-scope URLs for OAuth."""
    scopes: list[str] = []
    for part in GOOGLE_HEALTH_SCOPES.split(","):
        token = part.strip()
        if not token:
            continue
        if token.startswith("http"):
            scopes.append(token)
        else:
            scopes.append(f"{_GOOGLE_HEALTH_SCOPE_PREFIX}{token}")
    return scopes


@handle_errors(
    "validating logging configuration",
    default_return=(False, ["Validation failed"], []),
)
def validate_logging_configuration() -> tuple[bool, list[str], list[str]]:
    """Validate logging configuration."""
    try:
        errors = []
        warnings = []

        # Check log level
        valid_log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if LOG_LEVEL not in valid_log_levels:
            errors.append(
                f"Invalid LOG_LEVEL '{LOG_LEVEL}'. Must be one of: {', '.join(valid_log_levels)}"
            )

        # Check log file path
        try:
            log_path = Path(LOG_MAIN_FILE)
            log_dir = log_path.parent
            if log_dir.exists() and not os.access(log_dir, os.W_OK):
                errors.append(f"Cannot write to log directory: {log_dir}")
            elif not log_dir.exists():
                try:
                    log_dir.mkdir(parents=True, exist_ok=True)
                    warnings.append(f"Created log directory: {log_dir}")
                except Exception as e:
                    errors.append(f"Cannot create log directory {log_dir}: {e}")
        except Exception as e:
            errors.append(f"Error validating log file path {LOG_MAIN_FILE}: {e}")

        # Validate log rotation settings
        if LOG_MAX_BYTES < 1024 * 1024:  # Less than 1MB
            warnings.append(
                f"LOG_MAX_BYTES ({LOG_MAX_BYTES}) is very small, consider increasing"
            )

        if LOG_BACKUP_COUNT < 1:
            errors.append("LOG_BACKUP_COUNT must be at least 1")
        elif LOG_BACKUP_COUNT > 20:
            warnings.append(
                f"LOG_BACKUP_COUNT ({LOG_BACKUP_COUNT}) is very high, consider reducing"
            )

        # Check current log file size if it exists
        if os.path.exists(LOG_MAIN_FILE):
            current_size = os.path.getsize(LOG_MAIN_FILE)
            current_size_mb = current_size / (1024 * 1024)
            if current_size_mb > 10:  # More than 10MB
                warnings.append(
                    f"Current log file is {current_size_mb:.1f}MB, consider reducing LOG_LEVEL or increasing LOG_MAX_BYTES"
                )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating logging configuration: {e}")
        return False, [f"Logging configuration validation failed: {e}"], []


@handle_errors(
    "validating scheduler configuration",
    default_return=(False, ["Validation failed"], []),
)
def validate_scheduler_configuration() -> tuple[bool, list[str], list[str]]:
    """Validate scheduler configuration."""
    try:
        errors = []
        warnings = []

        if SCHEDULER_INTERVAL < 10:
            errors.append("SCHEDULER_INTERVAL must be at least 10 seconds")
        elif SCHEDULER_INTERVAL < 30:
            warnings.append(
                "SCHEDULER_INTERVAL is very low (< 30 seconds), may cause high CPU usage"
            )
        elif SCHEDULER_INTERVAL > 3600:
            warnings.append(
                "SCHEDULER_INTERVAL is very high (> 1 hour), may cause delayed responses"
            )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating scheduler configuration: {e}")
        return False, [f"Scheduler configuration validation failed: {e}"], []


@handle_errors(
    "validating file organization settings",
    default_return=(False, ["Validation failed"], []),
)
def validate_file_organization_settings() -> tuple[bool, list[str], list[str]]:
    """Validate file organization settings."""
    try:
        errors = []
        warnings = []

        if not isinstance(AUTO_CREATE_USER_DIRS, bool):
            errors.append("AUTO_CREATE_USER_DIRS must be a boolean value")

        # Check for potential conflicts
        if AUTO_CREATE_USER_DIRS:
            warnings.append(
                "AUTO_CREATE_USER_DIRS is enabled - user directories will be created automatically"
            )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating file organization settings: {e}")
        return False, [f"File organization settings validation failed: {e}"], []


@handle_errors(
    "validating environment variables",
    default_return=(False, ["Validation failed"], []),
)
def validate_environment_variables() -> tuple[bool, list[str], list[str]]:
    """Check for common environment variable issues."""
    try:
        errors = []
        warnings = []

        # Check if .env file exists
        env_file = Path(".env")
        if not env_file.exists():
            warnings.append("No .env file found - using default configuration values")

        # Check for potentially problematic environment variables
        problematic_vars = []
        for key, value in os.environ.items():
            if key.startswith("MHM_") and not value:
                problematic_vars.append(key)

        if problematic_vars:
            warnings.append(
                f"Empty environment variables found: {', '.join(problematic_vars)}"
            )

        return len(errors) == 0, errors, warnings
    except Exception as e:
        logger.error(f"Error validating environment variables: {e}")
        return False, [f"Environment variables validation failed: {e}"], []


@handle_errors(
    "validating all configuration",
    default_return={
        "valid": False,
        "errors": ["Validation failed"],
        "warnings": [],
        "available_channels": [],
        "summary": "Configuration validation failed",
    },
)
def validate_all_configuration() -> dict[str, Any]:
    """Comprehensive configuration validation that checks all aspects of the configuration.

    Returns:
        Dict containing validation results with the following structure:
        {
            'valid': bool,
            'errors': List[str],
            'warnings': List[str],
            'available_channels': List[str],
            'summary': str
        }
    """
    try:
        all_errors = []
        all_warnings = []

        # Run all validation functions
        validators = [
            ("Core Paths", validate_core_paths),
            ("AI Configuration", validate_ai_configuration),
            ("Communication Channels", validate_communication_channels),
            ("Google Health Configuration", validate_google_health_configuration),
            ("Logging Configuration", validate_logging_configuration),
            ("Scheduler Configuration", validate_scheduler_configuration),
            ("File Organization Settings", validate_file_organization_settings),
            ("Environment Variables", validate_environment_variables),
        ]

        for name, validator in validators:
            try:
                is_valid, errors, warnings = validator()
                if errors:
                    all_errors.extend([f"{name}: {error}" for error in errors])
                if warnings:
                    all_warnings.extend([f"{name}: {warning}" for warning in warnings])
            except Exception as e:
                all_errors.append(f"{name}: Validation failed with exception: {e}")

        # Get available channels
        available_channels = get_available_channels()

        # Create summary
        if all_errors:
            summary = f"Configuration validation failed with {len(all_errors)} error(s) and {len(all_warnings)} warning(s)"
        elif all_warnings:
            summary = (
                f"Configuration validation passed with {len(all_warnings)} warning(s)"
            )
        else:
            summary = "Configuration validation passed successfully"

        if available_channels:
            summary += f" - Available channels: {', '.join(available_channels)}"
        else:
            summary += " - No communication channels available"

        return {
            "valid": len(all_errors) == 0,
            "errors": all_errors,
            "warnings": all_warnings,
            "available_channels": available_channels,
            "summary": summary,
        }
    except Exception as e:
        logger.error(f"Error validating all configuration: {e}")
        return {
            "valid": False,
            "errors": [f"Configuration validation failed: {e}"],
            "warnings": [],
            "available_channels": [],
            "summary": "Configuration validation failed",
        }


# ERROR_HANDLING_EXCLUDE: This function intentionally raises ConfigValidationError exceptions
# that should propagate to callers for proper error handling, not be caught by decorator
def validate_and_raise_if_invalid() -> list[str]:
    """Validate configuration and raise ConfigValidationError if invalid.

    Note: This function intentionally does not use @handle_errors decorator
    because it is designed to raise ConfigValidationError exceptions, which
    should propagate to the caller for proper error handling.

    Returns:
        List of available communication channels if validation passes.

    Raises:
        ConfigValidationError: If configuration is invalid with detailed error information.
    """
    try:
        result = validate_all_configuration()

        if not result["valid"]:
            raise ConfigValidationError(
                f"Configuration validation failed: {result['summary']}",
                missing_configs=result["errors"],
                warnings=result["warnings"],
            )

        if result["warnings"]:
            logger.warning(f"Configuration warnings: {'; '.join(result['warnings'])}")

        logger.info(f"Configuration validation passed: {result['summary']}")
        return result["available_channels"]
    except ConfigValidationError:
        # Re-raise configuration errors as-is
        raise
    except Exception as e:
        logger.error(f"Error validating and raising if invalid: {e}")
        raise ConfigValidationError(
            f"Configuration validation failed: {e}",
            missing_configs=[str(e)],
            warnings=[],
        ) from e


@handle_errors("printing configuration report", default_return=False)
def print_configuration_report():
    """Print a detailed configuration report to the console."""
    try:
        result = validate_all_configuration()

        print("\n" + "=" * 60)
        print("MHM CONFIGURATION VALIDATION REPORT")
        print("=" * 60)

        print(f"\nSUMMARY: {result['summary']}")

        if result["available_channels"]:
            print(f"\nAVAILABLE CHANNELS: {', '.join(result['available_channels'])}")
        else:
            print("\nAVAILABLE CHANNELS: None")

        if result["errors"]:
            print(f"\nERRORS ({len(result['errors'])}):")
            for i, error in enumerate(result["errors"], 1):
                print(f"  {i}. {error}")

        if result["warnings"]:
            print(f"\nWARNINGS ({len(result['warnings'])}):")
            for i, warning in enumerate(result["warnings"], 1):
                print(f"  {i}. {warning}")

        # Print current configuration values
        print("\nCURRENT CONFIGURATION:")
        print(f"  Base Data Directory: {BASE_DATA_DIR}")
        print(f"  Log File: {LOG_MAIN_FILE}")
        print(f"  Log Level: {LOG_LEVEL}")
        print(f"  OpenAI URL: {OPENAI_BASE_URL}")
        print(f"  AI Usage Mode: {AI_USAGE_MODE}")
        print(f"  Disabled AI Features: {AI_DISABLED_FEATURES or 'None'}")
        print(f"  AI Timeout: {AI_TIMEOUT_SECONDS}s")
        print(f"  Scheduler Interval: {SCHEDULER_INTERVAL}s")
        print(f"  Auto Create User Dirs: {AUTO_CREATE_USER_DIRS}")

        print("\n" + "=" * 60)

        return result["valid"]
    except Exception as e:
        logger.error(f"Error printing configuration report: {e}")
        print(f"\nError generating configuration report: {e}")
        return False


# Data Management Functions
@handle_errors("getting user data directory", default_return="")
def get_user_data_dir(user_id: str) -> str:
    """Get the data directory for a specific user."""
    try:
        from storage.user_id import is_valid_user_id

        if not is_valid_user_id(user_id):
            logger.error(f"Invalid user_id: {user_id}")
            return ""
        users_root = Path(BASE_DATA_DIR) / "users"
        user_dir = users_root / user_id
        try:
            user_dir.resolve(strict=False).relative_to(users_root.resolve(strict=False))
        except ValueError:
            logger.error(f"User data path escapes users directory: {user_id}")
            return ""
        return str(user_dir)
    except Exception as e:
        logger.error(f"Error getting user data directory for user {user_id}: {e}")
        return ""


@handle_errors("getting backups directory", default_return="data/backups")
def get_backups_dir() -> str:
    """Get the backups directory, redirected under tests when MHM_TESTING=1.
    Returns tests/data/backups if testing, otherwise BASE_DATA_DIR/backups.
    """
    if os.getenv("MHM_TESTING") == "1":
        # Use configurable test data directory
        test_data_dir = os.getenv("TEST_DATA_DIR", str(Path("tests") / "data"))
        return str(Path(test_data_dir) / "backups")
    return str(Path(BASE_DATA_DIR) / "backups")


@handle_errors("getting user file path", default_return="")
def get_user_file_path(user_id: str, file_type: str) -> str:
    """Get the file path for a specific user file type."""
    user_dir = get_user_data_dir(user_id)

    # Prevent creating files in root directory
    if not user_dir or not user_dir.strip():
        logger.error(f"Invalid user_id: {user_id} - cannot create file path")
        return ""

    file_mapping = {
        # New structure
        "account": "account.json",
        "preferences": "preferences.json",
        "context": "user_context.json",
        "schedules": "schedules.json",
        # Other files
        "checkins": "checkins.json",
        "chat_interactions": "chat_interactions.json",
        "sent_messages": "messages/sent_messages.json",
        "website_inbox": "website_inbox.json",
        "conversation_history": "conversation_history.json",
        "tags": "tags.json",
    }
    file_path = Path(user_dir) / file_mapping.get(file_type, f"{file_type}.json")
    try:
        file_path.resolve(strict=False).relative_to(Path(user_dir).resolve(strict=False))
    except ValueError:
        logger.error(f"User file path escapes user directory: {file_type}")
        return ""
    return str(file_path)


@handle_errors("ensuring user directory exists", default_return=False)
def ensure_user_directory(user_id: str) -> bool:
    """Ensure user directory exists if using subdirectories."""
    if not AUTO_CREATE_USER_DIRS:
        return True

    user_dir = get_user_data_dir(user_id)
    try:
        os.makedirs(user_dir, exist_ok=True)
        return True
    except Exception as e:
        logger.error(f"Failed to create user directory {user_dir}: {e}")
        return False

# Phone transport records; message history is archived separately.
PHONE_DELIVERY_RETENTION_DAYS = 90
WHATSAPP_PENDING_RETENTION_HOURS = 24
