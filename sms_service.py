import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from base64 import b64encode

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
except ImportError:
    pass


def normalize_phone_number(phone: str, default_country_code: str = "+91") -> tuple[str, str]:
    """
    Returns (digits_only_10_or_more, e164_number) for a resident phone number.
    """
    raw = str(phone or "").strip()
    digits = re.sub(r"\D", "", raw)
    if not digits:
        return "", ""
    if raw.startswith("+"):
        return digits[-10:] if len(digits) >= 10 else digits, f"+{digits}"
    if len(digits) == 10:
        return digits, f"{default_country_code}{digits}"
    return digits[-10:], f"+{digits}"


def send_sms_alert(phone: str, message: str, event_type: str = "collection_update") -> dict:
    """
    Dispatches an SMS alert using a configured gateway (Fast2SMS, Twilio, or Webhook).
    Falls back gracefully to local dashboard/log simulation when no gateway key is
    configured or when offline, so the application workflow never blocks or crashes.
    """
    return {
        "sent": False,
        "provider": "none",
        "status": "sms_disabled",
        "recipient": str(phone or ""),
        "detail": "SMS delivery is disabled; use platform notifications."
    }
