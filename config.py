import os
import secrets

# Load .env file automatically if present (without overriding existing OS environment variables)
_env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
if os.path.isfile(_env_path):
    with open(_env_path, "r", encoding="utf-8") as _ef:
        for _line in _ef:
            _line = _line.strip()
            if not _line or _line.startswith("#") or "=" not in _line:
                continue
            _k, _v = _line.split("=", 1)
            _k = _k.strip()
            _v = _v.strip().strip('"').strip("'")
            if _k and _k not in os.environ:
                os.environ[_k] = _v

ENVIRONMENT = os.environ.get("APP_ENV", "development").strip().lower()

# Never commit secrets. Development-only ephemeral values prevent accidental fixed credentials;
# production startup must set both variables explicitly.
SECRET_KEY = os.environ.get("SECRET_KEY") or (secrets.token_hex(32) if ENVIRONMENT != "production" else "")
ADMIN_SESSION_SECRET = os.environ.get("ADMIN_SESSION_SECRET") or (secrets.token_hex(32) if ENVIRONMENT != "production" else "")

# Single designated administrator. ADMIN_PASSWORD_HASH is required in production.
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD_HASH = os.environ.get("ADMIN_PASSWORD_HASH", "")

if ENVIRONMENT == "production":
    missing_secrets = []
    if not SECRET_KEY:
        missing_secrets.append("SECRET_KEY")
    if not ADMIN_SESSION_SECRET:
        missing_secrets.append("ADMIN_SESSION_SECRET")
    if not ADMIN_PASSWORD_HASH:
        missing_secrets.append("ADMIN_PASSWORD_HASH")
    if missing_secrets:
        raise RuntimeError(
            "Missing required production environment variables: " + ", ".join(missing_secrets)
        )

# Four-Step Security Settings
MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_DURATION_SECONDS = 300  # 5 minutes lockout after 5 failed attempts
PASSWORD_MIN_LENGTH = 8
SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "false").strip().lower() in ("1", "true", "yes")
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = os.environ.get("SESSION_COOKIE_SAMESITE", "Lax")

# Local-First AI Integration Settings
AI_PROVIDER = os.environ.get("AI_PROVIDER", "local")  # local (default offline-first + Ollama), hybrid, gemini, openai, claude
LOCAL_AI_URL = os.environ.get("LOCAL_AI_URL", "http://127.0.0.1:11434")
LOCAL_AI_MODEL = os.environ.get("LOCAL_AI_MODEL", "")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY", "")

# Optional Google Maps JavaScript API Key (interactive map works out-of-the-box without a key too)
GOOGLE_MAPS_API_KEY = os.environ.get("GOOGLE_MAPS_API_KEY", "")
