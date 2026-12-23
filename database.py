import hashlib
import os
import re
import sqlite3
from datetime import datetime, timedelta, date

# Get the project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Create database folder if it does not exist
DATABASE_FOLDER = os.path.join(BASE_DIR, "database")
os.makedirs(DATABASE_FOLDER, exist_ok=True)

# Allow a hosting provider or persistent volume to supply a durable database path.
# The default remains the project's existing SQLite file for local development.
_configured_database_path = os.environ.get("DATABASE_PATH", "").strip()
DATABASE_PATH = (
    os.path.abspath(os.path.expanduser(_configured_database_path))
    if _configured_database_path
    else os.path.join(DATABASE_FOLDER, "waste_management.db")
)
os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

WASTE_ALLOWED_WEEKDAYS = {
    "Wet Waste": [0, 2, 4],       # Mon, Wed, Fri
    "Dry Waste": [1, 5],          # Tue, Sat
    "Hazardous Waste": [3]        # Thu
}

DEFAULT_PICKUP_TIMES = {
    "Wet Waste": "7:00 AM - 9:00 AM",
    "Dry Waste": "9:00 AM - 11:00 AM",
    "Hazardous Waste": "10:00 AM - 12:00 PM"
}


def get_default_scheduled_time(waste_type):
    return DEFAULT_PICKUP_TIMES.get(waste_type, "9:00 AM - 11:00 AM")


def get_next_valid_collection_date(waste_type, after_date=None):
    """Returns the next valid ISO date string matching the waste stream's schedule after after_date."""
    allowed = WASTE_ALLOWED_WEEKDAYS.get(waste_type, [0, 1, 2, 3, 4, 5])
    if isinstance(after_date, str):
        try:
            base = date.fromisoformat(after_date)
        except ValueError:
            base = date.today()
    elif isinstance(after_date, date):
        base = after_date
    else:
        base = date.today()

    candidate = base + timedelta(days=1)
    for _ in range(31):
        if candidate.weekday() in allowed:
            return candidate.isoformat()
        candidate += timedelta(days=1)
    return (base + timedelta(days=2)).isoformat()


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH, timeout=10.0)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Initializes and migrates the collection_requests table."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS collection_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            waste_type TEXT NOT NULL CHECK (waste_type IN ('Wet Waste', 'Dry Waste', 'Hazardous Waste')),
            collection_date TEXT NOT NULL,
            instructions TEXT,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP,
            client_uuid TEXT UNIQUE,
            sync_source TEXT DEFAULT 'direct',
            latitude REAL,
            longitude REAL,
            location_accuracy REAL,
            formatted_address TEXT,
            location_label TEXT,
            location_source TEXT DEFAULT 'registered_address',
            maps_url TEXT,
            scheduled_time TEXT,
            previous_date TEXT,
            postponed_reason TEXT,
            approved_at TIMESTAMP,
            updated_at TIMESTAMP,
            CHECK ((latitude IS NULL AND longitude IS NULL) OR (latitude IS NOT NULL AND longitude IS NOT NULL))
        )
    """)

    # Check existing database columns for non-destructive schema migrations
    cursor.execute("PRAGMA table_info(collection_requests)")
    columns = [column["name"] for column in cursor.fetchall()]

    if "user_id" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN user_id INTEGER")
    if "completed_at" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN completed_at TIMESTAMP")
    if "client_uuid" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN client_uuid TEXT")
    if "sync_source" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN sync_source TEXT DEFAULT 'direct'")
    if "latitude" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN latitude REAL")
    if "longitude" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN longitude REAL")
    if "location_accuracy" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN location_accuracy REAL")
    if "formatted_address" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN formatted_address TEXT")
    if "location_label" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN location_label TEXT")
    if "location_source" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN location_source TEXT DEFAULT 'registered_address'")
    if "maps_url" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN maps_url TEXT")
    if "scheduled_time" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN scheduled_time TEXT")
    if "previous_date" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN previous_date TEXT")
    if "postponed_reason" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN postponed_reason TEXT")
    if "approved_at" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN approved_at TIMESTAMP")
    if "updated_at" not in columns:
        cursor.execute("ALTER TABLE collection_requests ADD COLUMN updated_at TIMESTAMP")

    # Create lookup indexes safely for UUID, users, status, and collection date.
    cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_collection_client_uuid ON collection_requests(client_uuid) WHERE client_uuid IS NOT NULL")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_collection_user_id ON collection_requests(user_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_collection_status ON collection_requests(status)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_collection_date ON collection_requests(collection_date)")

    connection.commit()
    connection.close()


def create_users_table():
    """Initializes and migrates the users table with salt, security, and eco-points columns."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            salt TEXT,
            failed_attempts INTEGER DEFAULT 0,
            locked_until TEXT,
            last_login TEXT,
            eco_points INTEGER DEFAULT 50,
            badge TEXT DEFAULT 'Green Starter',
            phone_verified INTEGER DEFAULT 0,
            email TEXT,
            email_verified INTEGER DEFAULT 0
        )
    """)

    # Schema migration checks
    cursor.execute("PRAGMA table_info(users)")
    columns = [column["name"] for column in cursor.fetchall()]

    if "salt" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN salt TEXT")
    if "failed_attempts" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN failed_attempts INTEGER DEFAULT 0")
    if "locked_until" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN locked_until TEXT")
    if "last_login" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN last_login TEXT")
    if "eco_points" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN eco_points INTEGER DEFAULT 50")
    if "badge" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN badge TEXT DEFAULT 'Green Starter'")
    if "phone_verified" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN phone_verified INTEGER DEFAULT 0")
    if "email" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
    if "email_verified" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN email_verified INTEGER DEFAULT 0")

    # One verified account per email address; legacy accounts may still have NULL email.
    cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email_nocase ON users(email COLLATE NOCASE) WHERE email IS NOT NULL AND email != ''")

    existing_users = cursor.execute("SELECT id, username FROM users").fetchall()
    used_usernames = set()
    for existing in existing_users:
        base = str(existing["username"] or "").strip().lower()
        candidate = base
        suffix = 2
        while candidate in used_usernames:
            candidate = f"{base}_{suffix}"
            suffix += 1
        used_usernames.add(candidate)
        if existing["username"] != candidate:
            cursor.execute("UPDATE users SET username = ? WHERE id = ?", (candidate, existing["id"]))

    # Enforce username uniqueness regardless of letter case (Alice == alice).
    cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username_nocase ON users(username COLLATE NOCASE)")

    connection.commit()
    connection.close()


def create_security_table():
    """Audit logs for 4-step security authentication events."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            username TEXT,
            ip_address TEXT,
            details TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def create_admin_login_attempts_table():
    """Persists browser-admin failed login counts independently of resident accounts."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin_login_attempts (
            ip_address TEXT PRIMARY KEY,
            failed_attempts INTEGER NOT NULL DEFAULT 0,
            locked_until TEXT,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()


def create_notifications_table():
    """Stores resident popup notifications and SMS alert delivery records."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            request_id INTEGER,
            notif_type TEXT NOT NULL,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            sms_message TEXT,
            sms_status TEXT DEFAULT 'simulated',
            sms_provider TEXT DEFAULT 'local_dashboard',
            sms_recipient TEXT,
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_notifications_user_read ON notifications(user_id, is_read)")

    connection.commit()
    connection.close()


def create_email_otp_table():
    """Stores short-lived, single-use email verification and password OTP challenges."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_otp_challenges (
            id TEXT PRIMARY KEY,
            email TEXT NOT NULL,
            purpose TEXT NOT NULL,
            user_id INTEGER,
            payload_json TEXT,
            otp_hash TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            attempts INTEGER NOT NULL DEFAULT 0,
            resend_count INTEGER NOT NULL DEFAULT 0,
            last_sent_at TEXT NOT NULL,
            verified_at TEXT,
            consumed_at TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_email_otp_email_created ON email_otp_challenges(email, created_at)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_email_otp_expiry ON email_otp_challenges(expires_at)")
    connection.commit()
    connection.close()


def create_feedback_table():
    """Stores resident feedback and admin view/response state."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            viewed_at TEXT,
            admin_response TEXT,
            responded_at TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_feedback_user_created ON user_feedback(user_id, created_at)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_feedback_created ON user_feedback(created_at)")
    connection.commit()
    connection.close()


def init_all_tables():
    create_table()
    create_users_table()
    create_security_table()
    create_admin_login_attempts_table()
    create_notifications_table()
    create_email_otp_table()
    create_feedback_table()

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DROP TABLE IF EXISTS phone_otps")
    # Expired/consumed OTPs are housekeeping only; active challenges are retained.
    cursor.execute("DELETE FROM email_otp_challenges WHERE expires_at < datetime('now', '-1 day') OR consumed_at IS NOT NULL")
    connection.commit()
    connection.close()


def is_valid_mobile_number(phone: str) -> tuple[bool, str]:
    """Validates realistic 10-digit mobile numbers (rejecting dummy/repeating sequences)."""
    clean = str(phone or "").strip()
    if not re.fullmatch(r"[6-9]\d{9}", clean):
        return False, "Please enter a valid 10-digit mobile number starting with 6, 7, 8, or 9."
    if len(set(clean)) == 1:
        return False, "Please enter a real mobile number (repeating digits are not allowed)."
    if clean in ("9876543210", "6789012345", "1234567890", "0123456789"):
        return False, "Please enter your real mobile number (test/sequential numbers are not allowed)."
    return True, ""


def get_user_by_phone(phone):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE phone = ?", (phone,))
    user = cursor.fetchone()
    connection.close()
    return user


def clear_all_user_data():
    """Deletes all resident user records, requests, notifications, OTPs, and security logs cleanly."""
    connection = get_connection()
    cursor = connection.cursor()
    for tbl in ("email_otp_challenges", "user_feedback", "notifications", "collection_requests", "users", "security_logs"):
        cursor.execute(f"DELETE FROM {tbl}")
    cursor.execute("DELETE FROM sqlite_sequence")
    connection.commit()
    connection.close()


def normalize_username(username):
    """Canonical username used consistently for storage and authentication."""
    return str(username or "").strip().lower()


def register_user(name, phone, address, username, password_hash, salt=None, phone_verified=0, email=None, email_verified=0):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO users (name, phone, address, username, password, salt, eco_points, badge, phone_verified, email, email_verified)
        VALUES (?, ?, ?, ?, ?, ?, 50, 'Green Starter', ?, ?, ?)
    """, (name, phone, address, normalize_username(username), password_hash, salt,
          1 if phone_verified else 0, (email or None), 1 if email_verified else 0))

    connection.commit()
    connection.close()


def get_user_by_username(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE username = ? COLLATE NOCASE
    """, (normalize_username(username),))

    user = cursor.fetchone()
    connection.close()
    return user


def get_user_by_id(user_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE id = ?
    """, (user_id,))

    user = cursor.fetchone()
    connection.close()
    return user


def get_user_by_email(email, verified_only=False):
    connection = get_connection()
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE email = ? COLLATE NOCASE"
    if verified_only:
        query += " AND email_verified = 1"
    cursor.execute(query, (str(email or "").strip().lower(),))
    user = cursor.fetchone()
    connection.close()
    return user


def update_user_password(user_id, password_hash, salt):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET password = ?, salt = ?, failed_attempts = 0, locked_until = NULL WHERE id = ?",
                   (password_hash, salt, user_id))
    updated = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return updated


def update_password_with_verified_otp(challenge_id, user_id, password_hash, salt):
    """Atomically consume a verified, unexpired OTP and update its account password."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("BEGIN IMMEDIATE")
        cursor.execute("""
            UPDATE email_otp_challenges
            SET consumed_at = CURRENT_TIMESTAMP
            WHERE id = ? AND user_id = ?
              AND purpose IN ('password_reset', 'change_password')
              AND verified_at IS NOT NULL AND consumed_at IS NULL
              AND datetime(expires_at) >= datetime('now', 'localtime')
        """, (challenge_id, user_id))
        if cursor.rowcount != 1:
            connection.rollback()
            return False
        cursor.execute("""
            UPDATE users
            SET password = ?, salt = ?, failed_attempts = 0, locked_until = NULL
            WHERE id = ?
        """, (password_hash, salt, user_id))
        if cursor.rowcount != 1:
            connection.rollback()
            return False
        connection.commit()
        return True
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def update_user_email(user_id, email):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("UPDATE users SET email = ?, email_verified = 1 WHERE id = ?",
                       (str(email or "").strip().lower(), user_id))
        updated = cursor.rowcount > 0
        connection.commit()
    except sqlite3.IntegrityError:
        connection.rollback()
        updated = False
    finally:
        connection.close()
    return updated


def create_email_otp_challenge(challenge_id, email, purpose, otp_hash, expires_at,
                               last_sent_at, user_id=None, payload_json=None):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO email_otp_challenges
        (id, email, purpose, user_id, payload_json, otp_hash, expires_at, last_sent_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (challenge_id, str(email).strip().lower(), purpose, user_id, payload_json,
          otp_hash, expires_at, last_sent_at))
    connection.commit()
    connection.close()


def get_email_otp_challenge(challenge_id):
    if not challenge_id:
        return None
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM email_otp_challenges WHERE id = ?", (challenge_id,))
    row = cursor.fetchone()
    connection.close()
    return row


def count_recent_email_otp_challenges(email, purpose, minutes=60):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT COUNT(*) AS total FROM email_otp_challenges
        WHERE email = ? COLLATE NOCASE AND purpose = ?
          AND created_at >= datetime('now', ?)
    """, (str(email).strip().lower(), purpose, f"-{int(minutes)} minutes"))
    total = int(cursor.fetchone()["total"])
    connection.close()
    return total


def update_email_otp_challenge_code(challenge_id, otp_hash, expires_at, last_sent_at):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE email_otp_challenges
        SET otp_hash = ?, expires_at = ?, last_sent_at = ?,
            attempts = 0, resend_count = resend_count + 1, verified_at = NULL
        WHERE id = ? AND consumed_at IS NULL
    """, (otp_hash, expires_at, last_sent_at, challenge_id))
    updated = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return updated


def increment_email_otp_attempt(challenge_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE email_otp_challenges SET attempts = attempts + 1 WHERE id = ? AND consumed_at IS NULL",
                   (challenge_id,))
    connection.commit()
    connection.close()


def verify_email_otp_challenge(challenge_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE email_otp_challenges SET verified_at = CURRENT_TIMESTAMP
        WHERE id = ? AND consumed_at IS NULL AND verified_at IS NULL AND attempts < 5
    """, (challenge_id,))
    verified = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return verified


def consume_email_otp_challenge(challenge_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE email_otp_challenges SET consumed_at = CURRENT_TIMESTAMP WHERE id = ? AND consumed_at IS NULL",
                   (challenge_id,))
    consumed = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return consumed


def delete_email_otp_challenge(challenge_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM email_otp_challenges WHERE id = ?", (challenge_id,))
    connection.commit()
    connection.close()


def add_user_feedback(user_id, category, subject, message):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO user_feedback (user_id, category, subject, message)
        VALUES (?, ?, ?, ?)
    """, (user_id, category, subject, message))
    feedback_id = cursor.lastrowid
    connection.commit()
    connection.close()
    return feedback_id


def get_user_feedback(user_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM user_feedback WHERE user_id = ? ORDER BY created_at DESC, id DESC", (user_id,))
    rows = [dict(row) for row in cursor.fetchall()]
    connection.close()
    return rows


def get_all_feedback():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT f.*, u.name AS user_name, u.username, u.email, u.phone
        FROM user_feedback f JOIN users u ON u.id = f.user_id
        ORDER BY f.created_at DESC, f.id DESC
    """)
    rows = [dict(row) for row in cursor.fetchall()]
    connection.close()
    return rows


def mark_feedback_viewed(feedback_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE user_feedback SET viewed_at = CURRENT_TIMESTAMP WHERE id = ? AND viewed_at IS NULL",
        (feedback_id,),
    )
    changed = cursor.rowcount == 1
    cursor.execute("SELECT * FROM user_feedback WHERE id = ?", (feedback_id,))
    row = cursor.fetchone()
    connection.commit()
    connection.close()
    return row, changed


def save_feedback_response(feedback_id, response_text):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE user_feedback SET admin_response = ?, responded_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (response_text, feedback_id))
    updated = cursor.rowcount > 0
    cursor.execute("SELECT * FROM user_feedback WHERE id = ?", (feedback_id,))
    row = cursor.fetchone()
    connection.commit()
    connection.close()
    return row if updated else None


def update_user_contact_details(user_id, phone, address):
    """Updates a resident's phone and address unless the phone belongs to another account."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE users
        SET phone = ?,
            address = ?,
            phone_verified = CASE WHEN phone != ? THEN 0 ELSE phone_verified END
        WHERE id = ?
          AND NOT EXISTS (
              SELECT 1 FROM users AS existing
              WHERE existing.phone = ? AND existing.id != ?
          )
    """, (phone, address, phone, user_id, phone, user_id))
    updated = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return updated


def record_login_failure(username, max_attempts=5, lockout_minutes=5):
    """Tracks failed login attempts and applies account lockout (Brute-force protection)."""
    norm_username = normalize_username(username)
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT failed_attempts FROM users WHERE username = ? COLLATE NOCASE", (norm_username,))
    row = cursor.fetchone()
    if row:
        attempts = (row["failed_attempts"] or 0) + 1
        locked_until = None
        if attempts >= max_attempts:
            locked_until = (datetime.now() + timedelta(minutes=lockout_minutes)).isoformat()
        
        cursor.execute("""
            UPDATE users
            SET failed_attempts = ?, locked_until = ?
            WHERE username = ? COLLATE NOCASE
        """, (attempts, locked_until, norm_username))
        connection.commit()

    connection.close()


def reset_login_failures(username):
    """Resets failed attempt counters and updates last_login upon successful authentication."""
    norm_username = normalize_username(username)
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE users
        SET failed_attempts = 0, locked_until = NULL, last_login = ?
        WHERE username = ? COLLATE NOCASE
    """, (datetime.now().isoformat(), norm_username))

    connection.commit()
    connection.close()


def is_account_locked(username):
    """Checks whether the user account is currently under lockout."""
    norm_username = normalize_username(username)
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT locked_until FROM users WHERE username = ? COLLATE NOCASE", (norm_username,))
    row = cursor.fetchone()
    connection.close()

    if row and row["locked_until"]:
        try:
            lock_time = datetime.fromisoformat(row["locked_until"])
            if datetime.now() < lock_time:
                remaining = int((lock_time - datetime.now()).total_seconds())
                return True, remaining
        except Exception:
            pass

    return False, 0


def is_admin_ip_locked(ip_address):
    """Checks the browser-admin lockout associated with the request IP address."""
    ip_address = str(ip_address or "unknown")[:64]
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT locked_until FROM admin_login_attempts WHERE ip_address = ?", (ip_address,))
    row = cursor.fetchone()
    connection.close()

    if row and row["locked_until"]:
        try:
            lock_time = datetime.fromisoformat(row["locked_until"])
            if datetime.now() < lock_time:
                return True, max(1, int((lock_time - datetime.now()).total_seconds()))
        except (TypeError, ValueError):
            pass
    return False, 0


def record_admin_login_failure(ip_address, max_attempts=5, lockout_minutes=5):
    """Records an admin login failure and locks that source IP after repeated attempts."""
    ip_address = str(ip_address or "unknown")[:64]
    now = datetime.now()
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("BEGIN IMMEDIATE")
    cursor.execute(
        "SELECT failed_attempts, locked_until FROM admin_login_attempts WHERE ip_address = ?",
        (ip_address,),
    )
    row = cursor.fetchone()

    attempts = row["failed_attempts"] if row else 0
    if row and row["locked_until"]:
        try:
            if datetime.fromisoformat(row["locked_until"]) <= now:
                attempts = 0
        except (TypeError, ValueError):
            attempts = 0

    attempts += 1
    locked_until = (now + timedelta(minutes=lockout_minutes)).isoformat() if attempts >= max_attempts else None
    cursor.execute("""
        INSERT INTO admin_login_attempts (ip_address, failed_attempts, locked_until, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(ip_address) DO UPDATE SET
            failed_attempts = excluded.failed_attempts,
            locked_until = excluded.locked_until,
            updated_at = excluded.updated_at
    """, (ip_address, attempts, locked_until, now.isoformat()))
    # Keep stale one-off addresses from growing this table indefinitely.
    cursor.execute("DELETE FROM admin_login_attempts WHERE updated_at < ?", ((now - timedelta(days=30)).isoformat(),))
    connection.commit()
    connection.close()


def reset_admin_login_failures(ip_address):
    """Clears a successful browser-admin login's IP-based failure counter."""
    ip_address = str(ip_address or "unknown")[:64]
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM admin_login_attempts WHERE ip_address = ?", (ip_address,))
    connection.commit()
    connection.close()


def log_security_event(event_type, username, ip_address, details=""):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO security_logs (event_type, username, ip_address, details)
        VALUES (?, ?, ?, ?)
    """, (event_type, username, ip_address, details))
    connection.commit()
    connection.close()


def normalize_location_fields(latitude=None, longitude=None, location_label=None,
                              location_source=None, maps_url=None, fallback_address=None):
    """Validates and normalizes GPS/Map coordinate fields and builds a Google Maps link."""
    lat_val = None
    lng_val = None
    try:
        if latitude not in (None, "") and longitude not in (None, ""):
            lat_f = float(latitude)
            lng_f = float(longitude)
            if -90.0 <= lat_f <= 90.0 and -180.0 <= lng_f <= 180.0:
                lat_val = round(lat_f, 6)
                lng_val = round(lng_f, 6)
    except (TypeError, ValueError):
        lat_val = None
        lng_val = None

    clean_label = (location_label or "").strip() or (fallback_address or "").strip() or None
    clean_source = (location_source or "").strip() or ("gps" if lat_val is not None else "registered_address")

    clean_url = (maps_url or "").strip()
    if not clean_url and lat_val is not None and lng_val is not None:
        clean_url = f"https://www.google.com/maps?q={lat_val:.6f},{lng_val:.6f}"
    elif clean_url and not clean_url.startswith(("https://", "http://")):
        clean_url = ""

    return lat_val, lng_val, clean_label, clean_source, (clean_url or None)


def normalize_location_accuracy(location_accuracy=None):
    """Validates and normalizes GPS accuracy in metres."""
    if location_accuracy in (None, ""):
        return None
    try:
        acc = float(location_accuracy)
        if acc >= 0:
            return round(acc, 2)
    except (TypeError, ValueError):
        pass
    return None


def save_request(user_id, name, phone, address, waste_type,
                 collection_date, instructions, client_uuid=None, sync_source='direct',
                 latitude=None, longitude=None, location_label=None,
                 location_source=None, maps_url=None, scheduled_time=None,
                 location_accuracy=None, formatted_address=None):
    clean_formatted = (formatted_address or "").strip() or None
    lat_val, lng_val, clean_label, clean_source, clean_url = normalize_location_fields(
        latitude=latitude,
        longitude=longitude,
        location_label=location_label or clean_formatted,
        location_source=location_source,
        maps_url=maps_url,
        fallback_address=address
    )
    if not clean_formatted and clean_label:
        clean_formatted = clean_label
    acc_val = normalize_location_accuracy(location_accuracy)
    clean_time = (scheduled_time or "").strip() or get_default_scheduled_time(waste_type)

    connection = get_connection()
    cursor = connection.cursor()

    if client_uuid:
        cursor.execute("SELECT id FROM collection_requests WHERE client_uuid = ?", (client_uuid,))
        existing = cursor.fetchone()
        if existing:
            connection.close()
            return existing["id"]

    cursor.execute("""
        INSERT INTO collection_requests
        (user_id, name, phone, address, waste_type,
         collection_date, instructions, client_uuid, sync_source,
         latitude, longitude, location_accuracy, formatted_address,
         location_label, location_source, maps_url,
         scheduled_time, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """, (
        user_id,
        name,
        phone,
        address,
        waste_type,
        collection_date,
        instructions,
        client_uuid,
        sync_source,
        lat_val,
        lng_val,
        acc_val,
        clean_formatted,
        clean_label,
        clean_source,
        clean_url,
        clean_time
    ))

    connection.commit()
    req_id = cursor.lastrowid
    connection.close()

    return req_id


def batch_sync_requests(user_id, user_name, user_phone, user_address, requests_payload):
    """
    Saves an offline buffer queue of requests synced when device reconnected.
    Deduplicates against client_uuid to avoid double submission.
    """
    connection = get_connection()
    cursor = connection.cursor()

    synced_items = []
    skipped_items = []

    for item in requests_payload:
        client_uuid = item.get("client_uuid")
        waste_type = item.get("waste_type")
        collection_date = item.get("collection_date")
        instructions = item.get("instructions", "")

        allowed_days = {
            "Wet Waste": [0, 2, 4],
            "Dry Waste": [1, 5],
            "Hazardous Waste": [3]
        }
        invalid_item = waste_type not in allowed_days
        try:
            parsed_date = date.fromisoformat(collection_date)
            invalid_item = invalid_item or parsed_date < date.today() or parsed_date.weekday() not in allowed_days.get(waste_type, [])
        except (TypeError, ValueError):
            invalid_item = True
        if len(str(instructions)) > 500:
            invalid_item = True
        latitude = item.get("latitude")
        longitude = item.get("longitude")
        if (latitude in (None, "") and longitude not in (None, "")) or (longitude in (None, "") and latitude not in (None, "")):
            invalid_item = True
        if latitude not in (None, "") and longitude not in (None, ""):
            try:
                lat_value = float(latitude)
                lng_value = float(longitude)
                if not (-90.0 <= lat_value <= 90.0 and -180.0 <= lng_value <= 180.0):
                    invalid_item = True
            except (TypeError, ValueError):
                invalid_item = True

        maps_url = str(item.get("maps_url", "")).strip()
        if maps_url and not maps_url.lower().startswith(("https://www.google.com/maps", "https://maps.google.com/")):
            invalid_item = True

        if invalid_item:
            if client_uuid:
                skipped_items.append(client_uuid)
            continue

        # Check duplicate client_uuid
        if client_uuid:
            cursor.execute("SELECT id FROM collection_requests WHERE client_uuid = ?", (client_uuid,))
            if cursor.fetchone():
                skipped_items.append(client_uuid)
                continue

        clean_formatted = (item.get("formatted_address") or "").strip() or None
        lat_val, lng_val, clean_label, clean_source, clean_url = normalize_location_fields(
            latitude=item.get("latitude"),
            longitude=item.get("longitude"),
            location_label=item.get("location_label") or clean_formatted,
            location_source=item.get("location_source") or ("offline_pin" if item.get("latitude") not in (None, "") else "registered_address"),
            maps_url=item.get("maps_url"),
            fallback_address=user_address
        )
        if not clean_formatted and clean_label:
            clean_formatted = clean_label
        acc_val = normalize_location_accuracy(item.get("location_accuracy"))

        clean_time = (item.get("scheduled_time") or "").strip() or get_default_scheduled_time(waste_type)

        cursor.execute("""
            INSERT INTO collection_requests
            (user_id, name, phone, address, waste_type,
             collection_date, instructions, client_uuid, sync_source,
             latitude, longitude, location_accuracy, formatted_address,
             location_label, location_source, maps_url,
             scheduled_time, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'offline_buffer', ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        """, (
            user_id,
            user_name,
            user_phone,
            user_address,
            waste_type,
            collection_date,
            instructions,
            client_uuid,
            lat_val,
            lng_val,
            acc_val,
            clean_formatted,
            clean_label,
            clean_source,
            clean_url,
            clean_time
        ))
        synced_items.append({"id": cursor.lastrowid, "client_uuid": client_uuid})

    connection.commit()
    connection.close()

    return synced_items, skipped_items


def update_request_status(request_id, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE collection_requests
        SET status = ?
        WHERE id = ?
    """, (status, request_id))

    connection.commit()
    connection.close()


def cancel_user_request(request_id, user_id):
    """Allows resident to cancel a Pending or Postponed collection request."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM collection_requests
        WHERE id = ? AND user_id = ? AND status IN ('Pending', 'Postponed')
    """, (request_id, user_id))

    deleted = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return deleted


def create_user_notification(user_id, request_id, notif_type, title, message,
                             phone=None, sms_message=None, send_sms=False):
    """Persists a platform-only resident notification; SMS delivery is disabled."""
    dashboard_result = {
        "status": "dashboard_only",
        "provider": "none",
        "recipient": "",
        "sent": False,
    }

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO notifications
        (user_id, request_id, notif_type, title, message, sms_message, sms_status, sms_provider, sms_recipient, is_read)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
    """, (
        user_id,
        request_id,
        notif_type,
        title,
        message,
        None,
        "dashboard_only",
        "none",
        "",
    ))
    connection.commit()
    notif_id = cursor.lastrowid
    connection.close()
    return notif_id, dashboard_result


def get_user_notifications(user_id, limit=20, unread_only=False):
    connection = get_connection()
    cursor = connection.cursor()
    query = """
        SELECT id, user_id, request_id, notif_type, title, message, sms_message,
               sms_status, sms_provider, sms_recipient, is_read, created_at
        FROM notifications
        WHERE user_id = ?
    """
    params = [user_id]
    if unread_only:
        query += " AND is_read = 0"
    query += " ORDER BY created_at DESC, id DESC LIMIT ?"
    params.append(limit)
    cursor.execute(query, params)
    rows = [dict(r) for r in cursor.fetchall()]
    connection.close()
    return rows


def mark_notifications_read(user_id, notification_ids=None):
    connection = get_connection()
    cursor = connection.cursor()
    if notification_ids:
        clean_ids = [int(nid) for nid in notification_ids if str(nid).isdigit()]
        if clean_ids:
            placeholders = ",".join("?" for _ in clean_ids)
            cursor.execute(
                f"UPDATE notifications SET is_read = 1 WHERE user_id = ? AND id IN ({placeholders})",
                [user_id] + clean_ids
            )
    else:
        cursor.execute("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user_id,))
    updated = cursor.rowcount
    connection.commit()
    connection.close()
    return updated


def auto_postpone_unapproved_requests(user_id=None, reference_date=None):
    """
    Automatically postpones unapproved requests if the admin did not approve them
    at least 1 day before the scheduled collection_date.
    Updates collection_date to the next valid collection slot and creates resident
    notifications + SMS alerts.
    """
    today_obj = reference_date or date.today()
    today_iso = today_obj.isoformat()
    tomorrow_iso = (today_obj + timedelta(days=1)).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    base_sql = """
        SELECT id, user_id, name, phone, waste_type, collection_date, scheduled_time, status, created_at, updated_at
        FROM collection_requests
        WHERE (
            (
                status = 'Pending'
                AND (
                    collection_date <= ?
                    OR (
                        collection_date <= ?
                        AND date(COALESCE(updated_at, created_at)) < ?
                    )
                )
            )
            OR (
                status = 'Postponed'
                AND collection_date <= ?
                AND date(COALESCE(updated_at, created_at)) < ?
            )
        )
    """
    params = [today_iso, tomorrow_iso, today_iso, today_iso, today_iso]
    if user_id is not None:
        base_sql += " AND user_id = ?"
        params.append(user_id)

    cursor.execute(base_sql, params)
    candidates = [dict(r) for r in cursor.fetchall()]

    postponed_records = []
    reason_text = "Auto-postponed: not approved at least 1 day before scheduled pickup date."

    for row in candidates:
        old_date = row["collection_date"]
        try:
            old_date_obj = date.fromisoformat(old_date)
        except (TypeError, ValueError):
            old_date_obj = today_obj

        min_after = max(old_date_obj, today_obj + timedelta(days=1))
        new_date = get_next_valid_collection_date(row["waste_type"], after_date=min_after)
        sched_time = (row.get("scheduled_time") or "").strip() or get_default_scheduled_time(row["waste_type"])

        cursor.execute("""
            UPDATE collection_requests
            SET status = 'Postponed',
                previous_date = ?,
                collection_date = ?,
                scheduled_time = ?,
                postponed_reason = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND status IN ('Pending', 'Postponed')
        """, (old_date, new_date, sched_time, reason_text, row["id"]))

        if cursor.rowcount > 0:
            postponed_records.append({
                "id": row["id"],
                "user_id": row["user_id"],
                "phone": row["phone"],
                "waste_type": row["waste_type"],
                "old_date": old_date,
                "new_date": new_date,
                "scheduled_time": sched_time
            })

    connection.commit()
    connection.close()

    for rec in postponed_records:
        if rec["user_id"]:
            title = "Collection Request Postponed"
            msg = (
                f"Your {rec['waste_type']} pickup (#REQ-{rec['id']}) scheduled for {rec['old_date']} "
                f"was not approved 1 day in advance and has been automatically postponed to "
                f"{rec['new_date']} ({rec['scheduled_time']})."
            )
            sms_msg = (
                f"Waste Helper: Pickup #{rec['id']} ({rec['waste_type']}) postponed from "
                f"{rec['old_date']} to {rec['new_date']} ({rec['scheduled_time']}) due to pending 1-day prior approval."
            )
            create_user_notification(
                rec["user_id"],
                rec["id"],
                "postponed",
                title,
                msg,
                phone=rec["phone"],
                sms_message=sms_msg,
                send_sms=True
            )

    return postponed_records


def approve_collection_request(request_id, scheduled_time=None):
    """Approves a Pending or Postponed request, updates scheduled time, and sends confirmation + SMS."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests WHERE id = ?", (request_id,))
    row = cursor.fetchone()
    if not row or row["status"] not in ("Pending", "Postponed"):
        connection.close()
        return None

    row_dict = dict(row)
    final_time = (scheduled_time or "").strip() or (row_dict.get("scheduled_time") or "").strip() or get_default_scheduled_time(row_dict["waste_type"])

    cursor.execute("""
        UPDATE collection_requests
        SET status = 'Approved',
            scheduled_time = ?,
            approved_at = CURRENT_TIMESTAMP,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND status IN ('Pending', 'Postponed')
    """, (final_time, request_id))

    updated = cursor.rowcount
    connection.commit()
    connection.close()

    if updated == 0:
        return None

    sms_result = None
    if row_dict.get("user_id"):
        title = "Pickup Approved & Confirmed"
        msg = (
            f"Good news! Your {row_dict['waste_type']} pickup (#REQ-{request_id}) is APPROVED for "
            f"{row_dict['collection_date']} at {final_time}. Please keep segregated bins ready 15 minutes early."
        )
        sms_msg = (
            f"Waste Helper Confirmed: Pickup #{request_id} ({row_dict['waste_type']}) is APPROVED for "
            f"{row_dict['collection_date']}, Time: {final_time}."
        )
        _, sms_result = create_user_notification(
            row_dict["user_id"],
            request_id,
            "approved",
            title,
            msg,
            phone=row_dict.get("phone"),
            sms_message=sms_msg,
            send_sms=True
        )

    return {
        "id": request_id,
        "status": "Approved",
        "collection_date": row_dict["collection_date"],
        "scheduled_time": final_time,
        "sms_result": sms_result
    }


def postpone_collection_request(request_id, new_date=None, scheduled_time=None, reason=""):
    """Allows admin to manually postpone a Pending, Approved, or Postponed request and notify user + SMS."""
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests WHERE id = ?", (request_id,))
    row = cursor.fetchone()
    if not row or row["status"] not in ("Pending", "Approved", "Postponed"):
        connection.close()
        return None, "Request not found or already completed."

    row_dict = dict(row)
    old_date = row_dict["collection_date"]
    clean_date = (new_date or "").strip()
    clean_time = (scheduled_time or "").strip()
    clean_reason = (reason or "").strip()
    if len(clean_time) > 80 or len(clean_reason) > 250:
        connection.close()
        return None, "Scheduling time must be 80 characters or fewer and the reason 250 characters or fewer."
    if not clean_date:
        try:
            ref_base = max(date.fromisoformat(old_date), date.today())
        except (TypeError, ValueError):
            ref_base = date.today()
        clean_date = get_next_valid_collection_date(row_dict["waste_type"], after_date=ref_base)
    else:
        try:
            parsed_new = date.fromisoformat(clean_date)
        except ValueError:
            connection.close()
            return None, "Invalid date format. Use YYYY-MM-DD."
        if parsed_new < date.today():
            connection.close()
            return None, "New postponed date cannot be in the past."
        try:
            parsed_old = date.fromisoformat(old_date)
        except (TypeError, ValueError):
            parsed_old = date.today()
        if parsed_new <= parsed_old:
            connection.close()
            return None, "New postponed date must be after the current collection date."
        allowed_weekdays = WASTE_ALLOWED_WEEKDAYS.get(row_dict["waste_type"])
        if allowed_weekdays and parsed_new.weekday() not in allowed_weekdays:
            connection.close()
            return None, "Choose a collection day scheduled for this waste stream."

    final_time = clean_time or (row_dict.get("scheduled_time") or "").strip() or get_default_scheduled_time(row_dict["waste_type"])
    clean_reason = clean_reason or "Rescheduled by administrator."

    # A manual reschedule must not revoke an existing approval. Keep approved
    # requests in the Approved workflow so they remain visible in the admin and
    # resident approved counts and are still eligible for automatic completion.
    # Requests that were never approved (including auto-postponed requests) keep
    # their existing status until the administrator explicitly approves them.
    resulting_status = "Approved" if row_dict["status"] == "Approved" else row_dict["status"]

    cursor.execute("""
        UPDATE collection_requests
        SET status = ?,
            previous_date = ?,
            collection_date = ?,
            scheduled_time = ?,
            postponed_reason = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND status IN ('Pending', 'Approved', 'Postponed')
    """, (resulting_status, old_date, clean_date, final_time, clean_reason, request_id))

    updated = cursor.rowcount
    connection.commit()
    connection.close()

    if updated == 0:
        return None, "Could not postpone request."

    sms_result = None
    if row_dict.get("user_id"):
        title = "Collection Postponed by Admin"
        msg = (
            f"Your {row_dict['waste_type']} pickup (#REQ-{request_id}) was postponed from {old_date} "
            f"to {clean_date} ({final_time}). Reason: {clean_reason}"
        )
        sms_msg = (
            f"Waste Helper Update: Pickup #{request_id} ({row_dict['waste_type']}) postponed from "
            f"{old_date} to {clean_date}, Time: {final_time}. Note: {clean_reason}"
        )
        _, sms_result = create_user_notification(
            row_dict["user_id"],
            request_id,
            "postponed",
            title,
            msg,
            phone=row_dict.get("phone"),
            sms_message=sms_msg,
            send_sms=True
        )

    return {
        "id": request_id,
        "status": resulting_status,
        "previous_date": old_date,
        "collection_date": clean_date,
        "scheduled_time": final_time,
        "postponed_reason": clean_reason,
        "sms_result": sms_result
    }, None


def update_collection_schedule_time(request_id, scheduled_time):
    """Updates the pickup scheduling time window and sends a user notification + SMS alert."""
    clean_time = (scheduled_time or "").strip()
    if not clean_time:
        return None, "Scheduling time cannot be empty."

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests WHERE id = ?", (request_id,))
    row = cursor.fetchone()
    if not row or row["status"] == "Completed":
        connection.close()
        return None, "Request not found or already completed."

    row_dict = dict(row)
    cursor.execute("""
        UPDATE collection_requests
        SET scheduled_time = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (clean_time, request_id))
    connection.commit()
    connection.close()

    sms_result = None
    if row_dict.get("user_id"):
        title = "Pickup Scheduling Time Updated"
        msg = (
            f"Your {row_dict['waste_type']} pickup (#REQ-{request_id}) on {row_dict['collection_date']} "
            f"now has an updated pickup window: {clean_time}."
        )
        sms_msg = (
            f"Waste Helper Schedule Update: Pickup #{request_id} ({row_dict['waste_type']}) on "
            f"{row_dict['collection_date']} updated to Time: {clean_time}."
        )
        _, sms_result = create_user_notification(
            row_dict["user_id"],
            request_id,
            "time_updated",
            title,
            msg,
            phone=row_dict.get("phone"),
            sms_message=sms_msg,
            send_sms=True
        )

    return {
        "id": request_id,
        "collection_date": row_dict["collection_date"],
        "scheduled_time": clean_time,
        "sms_result": sms_result
    }, None


def get_admin_analytics(area_scope: str | None = None):
    """Calculates comprehensive waste analytics. Area scope is informational in trial mode."""
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT waste_type, COUNT(*) as count FROM collection_requests GROUP BY waste_type")

    waste_dist = {r["waste_type"]: r["count"] for r in cursor.fetchall()}

    cursor.execute("SELECT COUNT(*) FROM users")
    total_residents = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM collection_requests WHERE sync_source = 'offline_buffer'")
    offline_synced_count = cursor.fetchone()[0]

    connection.close()

    actual_total_requests = sum(waste_dist.values())
    total_waste_requests = actual_total_requests or 1
    wet_count = waste_dist.get("Wet Waste", 0)
    dry_count = waste_dist.get("Dry Waste", 0)
    haz_count = waste_dist.get("Hazardous Waste", 0)

    wet_pct = round((wet_count / total_waste_requests) * 100, 1)
    dry_pct = round((dry_count / total_waste_requests) * 100, 1)
    haz_pct = round((haz_count / total_waste_requests) * 100, 1)

    return {
        "waste_distribution": waste_dist,
        "wet_count": wet_count,
        "dry_count": dry_count,
        "haz_count": haz_count,
        "wet_pct": wet_pct,
        "dry_pct": dry_pct,
        "haz_pct": haz_pct,
        "total_residents": total_residents,
        "offline_synced_count": offline_synced_count,
    }


COLLECTOR_AREA_NAME = "Mosalehosahalli"
COLLECTOR_AREA_ALIASES = (
    "mosalehosahalli",
    "mosale hosahalli",
    "mosalehosahalli halli",
    "mosalehalli",
    "mh halli",
    "mhalli",
    "573212",
)


def is_in_collector_area(address: str | None, location_label: str | None = None) -> bool:
    """Returns true only when a registered address or pinned label belongs to the experiment area."""
    combined = f"{address or ''} {location_label or ''}".lower()
    compact = re.sub(r"[^a-z0-9]+", "", combined)
    if not compact:
        return False
    return any(alias.replace(" ", "") in compact for alias in COLLECTOR_AREA_ALIASES)


def verify_address_in_mh_halli(address: str) -> tuple[bool, str]:
    """
    Verifies via OpenStreetMap Nominatim that an address genuinely resolves inside
    Mosale Hosahalli (MH Halli, PIN 573212, Hassan). Falls back to area-text check if offline.
    """
    import json as _json
    import urllib.parse as _parse
    import urllib.request as _req

    clean = str(address or "").strip()
    if not is_in_collector_area(clean):
        return False, "Registration is restricted to Mosale Hosahalli (MH Halli, 573212)."

    query_text = clean if "573212" in clean or "hassan" in clean.lower() else f"{clean}, Mosale Hosahalli, Hassan, Karnataka 573212"
    url = f"https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&limit=3&q={_parse.quote(query_text)}"
    req = _req.Request(url, headers={"User-Agent": "WasteHelperCivicApp/1.0", "Accept": "application/json"})
    try:
        with _req.urlopen(req, timeout=4) as resp:
            results = _json.loads(resp.read().decode("utf-8"))
    except Exception:
        # Network unavailable or geocoder timeout: allow only if strict local area keywords match
        return True, ""

    if not results:
        return False, "Could not confirm this address exists in Mosale Hosahalli (MH Halli, 573212). Please enter a real street, landmark, or village name in MH Halli."

    for hit in results:
        try:
            lat = float(hit.get("lat", 0))
            lon = float(hit.get("lon", 0))
        except (TypeError, ValueError):
            continue
        disp = str(hit.get("display_name", "")).lower()
        postcode = str((hit.get("address") or {}).get("postcode", "")).strip()
        in_bbox = (12.84 <= lat <= 12.98) and (76.04 <= lon <= 76.20)
        if in_bbox or postcode == "573212" or "mosale" in disp:
            return True, ""

    return False, "This address resolved outside Mosale Hosahalli (MH Halli, 573212). Please enter an address located in MH Halli."


def collector_area_sql_clause(alias_prefix: str = ""):
    """SQLite predicate for filtering collection requests to the configured collector area."""
    addr = f"{alias_prefix}address" if alias_prefix else "address"
    label = f"{alias_prefix}location_label" if alias_prefix else "location_label"
    clause = f"(LOWER(COALESCE({addr}, '')) LIKE ? OR LOWER(COALESCE({addr}, '')) LIKE ? OR LOWER(COALESCE({addr}, '')) LIKE ? OR LOWER(COALESCE({addr}, '')) LIKE ? OR LOWER(COALESCE({label}, '')) LIKE ? OR LOWER(COALESCE({label}, '')) LIKE ? OR LOWER(COALESCE({label}, '')) LIKE ? OR LOWER(COALESCE({label}, '')) LIKE ?)"
    return clause, ("%mosalehosahalli%", "%mosale hosahalli%", "%mhalli%", "%573212%", "%mosalehosahalli%", "%mosale hosahalli%", "%mh halli%", "%573212%")


def get_user_by_name(name):
    """Case-insensitive exact full-name lookup used for resident registration availability checks."""
    clean_name = str(name or "").strip()
    if not clean_name:
        return None
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, username FROM users WHERE LOWER(TRIM(name)) = LOWER(TRIM(?))", (clean_name,))
    user = cursor.fetchone()
    connection.close()
    return user


def cleanup_old_completed_requests(days=30):
    """Automatically deletes Completed collection requests older than `days` days."""
    try:
        retention_days = max(1, int(days))
    except (TypeError, ValueError):
        retention_days = 30
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        DELETE FROM collection_requests
        WHERE status = 'Completed'
          AND completed_at IS NOT NULL
          AND datetime(completed_at) < datetime('now', ?)
    """, (f"-{retention_days} days",))
    deleted = cursor.rowcount
    connection.commit()
    connection.close()
    return deleted
