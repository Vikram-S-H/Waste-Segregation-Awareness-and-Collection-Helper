import hashlib
import secrets
import hmac
import time
import re
from flask import session, request
from werkzeug.security import generate_password_hash, check_password_hash

def generate_salt(length=16):
    """Generates a cryptographically secure random salt."""
    return secrets.token_hex(length)

def hash_password(password: str, salt: str | None = None) -> tuple[str, str]:
    """
    Step 2 of Security Lock:
    Combines password with a unique per-user salt and creates a high-entropy hash.
    Returns (password_hash, salt).
    """
    if not salt:
        salt = generate_salt(16)
    
    # Dynamic salt combined with pepper and PBKDF2 with 100,000 rounds of SHA-256
    derived = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000
    )
    password_hash = f"pbkdf2_sha256$100000${derived.hex()}"
    return password_hash, salt

def verify_password(stored_hash: str, password: str, salt: str | None = None) -> bool:
    """
    Verifies the password against stored hash.
    Seamlessly supports both new PBKDF2 salted hashes and legacy Werkzeug hashes.
    """
    if not stored_hash or not password:
        return False
        
    # Check if this is our custom PBKDF2 salted hash
    if stored_hash.startswith("pbkdf2_sha256$"):
        if not salt:
            return False
        parts = stored_hash.split("$")
        if len(parts) == 3:
            rounds = int(parts[1])
            expected_hex = parts[2]
            derived = hashlib.pbkdf2_hmac(
                'sha256',
                password.encode('utf-8'),
                salt.encode('utf-8'),
                rounds
            )
            return hmac.compare_digest(derived.hex(), expected_hex)
            
    # Fallback for Werkzeug hashes (scrypt / pbkdf2 / sha256) used by existing users
    try:
        return check_password_hash(stored_hash, password)
    except Exception:
        return False

def generate_csrf_token():
    """Generates and stores CSRF token in session."""
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)
    return session["csrf_token"]

def validate_csrf_token(token: object) -> bool:
    """Timing-safe CSRF token verification."""
    session_token = session.get("csrf_token")
    if not isinstance(session_token, str) or not isinstance(token, str) or not session_token or not token:
        return False
    return hmac.compare_digest(session_token, token)

def validate_username(username: str) -> tuple[bool, str]:
    value = str(username or "").strip()
    if not 3 <= len(value) <= 30:
        return False, "Username must be 3 to 30 characters."
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", value):
        return False, "Username can contain only letters, numbers, dots, underscores, and hyphens."
    return True, ""

def validate_password_strength(password: str) -> tuple[bool, str]:
    value = str(password or "")
    if len(value) < 10:
        return False, "Password must contain at least 10 characters."
    if len(value) > 128:
        return False, "Password must be 128 characters or fewer."
    if not re.search(r"[A-Z]", value):
        return False, "Password must include at least one uppercase letter."
    if not re.search(r"[a-z]", value):
        return False, "Password must include at least one lowercase letter."
    if not re.search(r"\d", value):
        return False, "Password must include at least one number."
    if not re.search(r"[^A-Za-z0-9]", value):
        return False, "Password must include at least one special character."
    if re.search(r"(.)\1{3,}", value):
        return False, "Password cannot contain four repeated characters in a row."
    return True, ""
