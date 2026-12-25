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
    cursor.execute("""UPDATE email_otp_challenges
                   SET consumed_at = CURRENT_TIMESTAMP
                   WHERE id = ? AND consumed_at IS NULL""",
                  (challenge_id,))
    consumed = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return consumed


# Project database APIs
COLLECTOR_AREA_NAME = "Mosale Hosahalli"


def collector_area_sql_clause(alias=""):
    prefix = f"{alias}." if alias else ""
    clause = f"({prefix}address LIKE '%Mosale%' OR {prefix}address LIKE '%MH Halli%' OR {prefix}address LIKE '%573212%')"
    return clause, []


def is_in_collector_area(address, *locations):
    text = " ".join(str(v or "") for v in (address,) + locations).lower()
    return "mosale" in text or "573212" in text or "mh halli" in text


def verify_address_in_mh_halli(address):
    return (is_in_collector_area(address), None if is_in_collector_area(address) else "Service is restricted to Mosale Hosahalli (573212).")


def get_user_by_name(name):
    connection = get_connection()
    row = connection.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone()
    connection.close()
    return row


def update_user_contact_details(user_id, phone, address):
    connection = get_connection()
    cursor = connection.execute("UPDATE users SET phone = ?, address = ? WHERE id = ?", (phone, address, user_id))
    updated = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return updated


def delete_email_otp_challenge(challenge_id):
    connection = get_connection()
    connection.execute("DELETE FROM email_otp_challenges WHERE id = ?", (challenge_id,))
    connection.commit()
    connection.close()


def record_login_failure(username, max_attempts=5, lockout_minutes=5):
    connection = get_connection()
    row = connection.execute("SELECT failed_attempts FROM users WHERE username = ? COLLATE NOCASE", (normalize_username(username),)).fetchone()
    if row:
        attempts = int(row["failed_attempts"] or 0) + 1
        locked_until = (datetime.now() + timedelta(minutes=lockout_minutes)).isoformat() if attempts >= max_attempts else None
        connection.execute("UPDATE users SET failed_attempts = ?, locked_until = ? WHERE username = ? COLLATE NOCASE",
                           (attempts, locked_until, normalize_username(username)))
        connection.commit()
    connection.close()


def reset_login_failures(username):
    connection = get_connection()
    connection.execute("UPDATE users SET failed_attempts = 0, locked_until = NULL WHERE username = ? COLLATE NOCASE", (normalize_username(username),))
    connection.commit()
    connection.close()


def is_account_locked(username):
    connection = get_connection()
    row = connection.execute("SELECT failed_attempts, locked_until FROM users WHERE username = ? COLLATE NOCASE", (normalize_username(username),)).fetchone()
    connection.close()
    if not row:
        return False, 0
    locked_until = row["locked_until"]
    if not locked_until:
        return False, 0
    try:
        remaining = int((datetime.fromisoformat(locked_until) - datetime.now()).total_seconds())
    except Exception:
        remaining = 0
    return remaining > 0, max(0, remaining)


def record_admin_login_failure(ip_address, max_attempts=5, lockout_minutes=5):
    connection = get_connection()
    row = connection.execute("SELECT failed_attempts FROM admin_login_attempts WHERE ip_address = ?", (ip_address,)).fetchone()
    attempts = int(row["failed_attempts"] or 0) + 1 if row else 1
    locked_until = (datetime.now() + timedelta(minutes=5)).isoformat() if attempts >= 5 else None
    connection.execute("""
        INSERT INTO admin_login_attempts (ip_address, failed_attempts, locked_until, updated_at)
        VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(ip_address) DO UPDATE SET failed_attempts = ?, locked_until = ?, updated_at = CURRENT_TIMESTAMP
    """, (ip_address, attempts, locked_until, attempts, locked_until))
    connection.commit()
    connection.close()


def is_admin_ip_locked(ip_address):
    connection = get_connection()
    row = connection.execute("SELECT locked_until FROM admin_login_attempts WHERE ip_address = ?", (ip_address,)).fetchone()
    connection.close()
    if not row or not row["locked_until"]:
        return False, 0
    try:
        remaining = int((datetime.fromisoformat(row["locked_until"]) - datetime.now()).total_seconds())
    except Exception:
        remaining = 0
    return remaining > 0, max(0, remaining)


def reset_admin_login_failures(ip_address):
    connection = get_connection()
    connection.execute("UPDATE admin_login_attempts SET failed_attempts = 0, locked_until = NULL WHERE ip_address = ?", (ip_address,))
    connection.commit()
    connection.close()


def log_security_event(event_type, username=None, ip_address=None, details=None):
    connection = get_connection()
    connection.execute("INSERT INTO security_logs (event_type, username, ip_address, details) VALUES (?, ?, ?, ?)",
                       (event_type, username, ip_address, details))
    connection.commit()
    connection.close()


def save_request(user_id, name, phone, address, waste_type, collection_date, instructions="",
                 scheduled_time=None, latitude=None, longitude=None, location_accuracy=None,
                 formatted_address=None, location_label=None, location_source="registered_address",
                 maps_url=None, client_uuid=None, sync_source="direct"):
    connection = get_connection()
    cursor = connection.execute("""
        INSERT INTO collection_requests
        (user_id, name, phone, address, waste_type, collection_date, instructions, status,
         scheduled_time, latitude, longitude, location_accuracy, formatted_address, location_label,
         location_source, maps_url, client_uuid, sync_source)
        VALUES (?, ?, ?, ?, ?, ?, ?, 'Pending', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, name, phone, address, waste_type, collection_date, instructions,
          scheduled_time or get_default_scheduled_time(waste_type), latitude, longitude, location_accuracy,
          formatted_address, location_label, location_source, maps_url, client_uuid, sync_source))
    request_id = cursor.lastrowid
    connection.commit()
    connection.close()
    return request_id


def batch_sync_requests(user_id, name, phone, address, requests_buffer):
    synced = []
    skipped = []
    for item in requests_buffer:
        client_uuid = str(item.get("client_uuid") or "")
        if not client_uuid:
            continue
        connection = get_connection()
        existing = connection.execute("SELECT id FROM collection_requests WHERE client_uuid = ?", (client_uuid,)).fetchone()
        if existing:
            skipped.append(client_uuid)
            connection.close()
            continue
        request_id = save_request(
            user_id, name, phone, address,
            str(item.get("waste_type") or ""),
            str(item.get("collection_date") or ""),
            str(item.get("instructions") or ""),
            scheduled_time=item.get("scheduled_time"),
            latitude=item.get("latitude"), longitude=item.get("longitude"),
            location_accuracy=item.get("location_accuracy"), formatted_address=item.get("formatted_address"),
            location_label=item.get("location_label"), location_source=item.get("location_source") or "registered_address",
            maps_url=item.get("maps_url"), client_uuid=client_uuid, sync_source="offline_buffer"
        )
        if request_id:
            synced.append({"client_uuid": client_uuid, "request_id": request_id})
        else:
            skipped.append(client_uuid)
    return synced, skipped


def cancel_user_request(request_id, user_id):
    connection = get_connection()
    cursor = connection.execute("DELETE FROM collection_requests WHERE id = ? AND user_id = ?", (request_id, user_id))
    deleted = cursor.rowcount > 0
    connection.commit()
    connection.close()
    return deleted


def create_user_notification(user_id, request_id, notif_type, title, message,
                             phone=None, sms_message=None, send_sms=True):
    connection = get_connection()
    connection.execute("""
        INSERT INTO notifications
        (user_id, request_id, notif_type, title, message, sms_message, sms_status, sms_provider, sms_recipient)
        VALUES (?, ?, ?, ?, ?, ?, 'dashboard_only', 'none', ?)
    """, (user_id, request_id, notif_type, title, message, sms_message, phone))
    connection.commit()
    connection.close()
    return True, {"delivered": True, "provider": "local_dashboard"}


def get_user_notifications(user_id, limit=20, unread_only=False):
    connection = get_connection()
    sql = "SELECT * FROM notifications WHERE user_id = ?"
    params = [user_id]
    if unread_only:
        sql += " AND is_read = 0"
    sql += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    rows = connection.execute(sql, params).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def mark_notifications_read(user_id, notification_ids=None):
    connection = get_connection()
    if notification_ids:
        clean_ids = [int(v) for v in notification_ids if str(v).isdigit()]
        if clean_ids:
            placeholders = ",".join("?" for _ in clean_ids)
            connection.execute(f"UPDATE notifications SET is_read = 1 WHERE user_id = ? AND id IN ({placeholders})",
                               [user_id] + clean_ids)
    else:
        connection.execute("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user_id,))
    connection.commit()
    connection.close()
    return True


def approve_collection_request(request_id, scheduled_time=None):
    connection = get_connection()
    row = connection.execute("SELECT * FROM collection_requests WHERE id = ?", (request_id,)).fetchone()
    if not row or row["status"] not in ("Pending", "Postponed"):
        connection.close()
        return None
    row = dict(row)
    final_time = (scheduled_time or "").strip() or row["scheduled_time"] or get_default_scheduled_time(row["waste_type"])
    connection.execute("UPDATE collection_requests SET status='Approved', scheduled_time=?, approved_at=CURRENT_TIMESTAMP, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                       (final_time, request_id))
    connection.commit()
    connection.close()
    if row.get("user_id"):
        create_user_notification(row["user_id"], request_id, "approved", "Pickup Approved & Confirmed",
                                 f"Your {row['waste_type']} pickup is approved for {row['collection_date']} at {final_time}.")
    return {"id": request_id, "status": "Approved", "collection_date": row["collection_date"], "scheduled_time": final_time}


def postpone_collection_request(request_id, new_date=None, scheduled_time=None, reason=""):
    connection = get_connection()
    row = connection.execute("SELECT * FROM collection_requests WHERE id = ?", (request_id,)).fetchone()
    if not row or row["status"] not in ("Pending", "Approved", "Postponed"):
        connection.close()
        return None, "Request not found or already completed."
    row = dict(row)
    old_date = row["collection_date"]
    clean_date = (new_date or "").strip()
    clean_reason = (reason or "").strip() or "Rescheduled by administrator."
    clean_time = (scheduled_time or "").strip() or row["scheduled_time"] or get_default_scheduled_time(row["waste_type"])
    try:
        parsed_new = date.fromisoformat(clean_date)
        parsed_old = date.fromisoformat(old_date)
    except (TypeError, ValueError):
        connection.close()
        return None, "Invalid date format. Use YYYY-MM-DD."
    if parsed_new < date.today():
        connection.close()
        return None, "New postponed date cannot be in the past."
    if parsed_new <= parsed_old:
        connection.close()
        return None, "New postponed date must be after the current collection date."
    if parsed_new.weekday() not in WASTE_ALLOWED_WEEKDAYS[row["waste_type"]]:
        connection.close()
        return None, "Choose a collection day scheduled for this waste stream."

    connection.execute("""
        UPDATE collection_requests
        SET status='Approved', previous_date=?, collection_date=?, scheduled_time=?, postponed_reason=?,
            approved_at=COALESCE(approved_at, CURRENT_TIMESTAMP), updated_at=CURRENT_TIMESTAMP
        WHERE id=? AND status IN ('Pending','Approved','Postponed')
    """, (old_date, clean_date, clean_time, clean_reason, request_id))
    connection.commit()
    connection.close()

    if row.get("user_id"):
        create_user_notification(row["user_id"], request_id, "postponed", "Collection Postponed by Admin",
                                 f"Your {row['waste_type']} pickup was postponed from {old_date} to {clean_date}. Reason: {clean_reason}")
    return {"id": request_id, "status": "Approved", "previous_date": old_date,
            "collection_date": clean_date, "scheduled_time": clean_time, "postponed_reason": clean_reason}, None


def auto_postpone_unapproved_requests(user_id=None):
    connection = get_connection()
    sql = """
        SELECT * FROM collection_requests
        WHERE status='Pending'
          AND date(collection_date) <= date('now', '+1 day')
          AND datetime(created_at) <= datetime('now', '-1 day')
    """
    params = []
    if user_id:
        sql += " AND user_id=?"
        params.append(user_id)
    rows = connection.execute(sql, params).fetchall()
    postponed = []
    notification_updates = []
    for row in rows:
        old = dict(row)
        next_date = get_next_valid_collection_date(old["waste_type"], old["collection_date"])
        connection.execute("UPDATE collection_requests SET status='Postponed', previous_date=?, collection_date=?, postponed_reason=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                           (old["collection_date"], next_date, "Automatically rescheduled before collection.", old["id"]))
        postponed.append({"id": old["id"]})
        notification_updates.append((old, next_date))
    connection.commit()
    connection.close()

    for old, next_date in notification_updates:
        if old.get("user_id"):
            create_user_notification(old["user_id"], old["id"], "postponed", "Collection Postponed",
                                     f"Your pickup was postponed to {next_date}.")
    return postponed


def update_collection_schedule_time(request_id, scheduled_time):
    connection = get_connection()
    row = connection.execute("SELECT * FROM collection_requests WHERE id=?", (request_id,)).fetchone()
    if not row:
        connection.close()
        return None, "Collection request not found."
    row = dict(row)
    cursor = connection.execute("UPDATE collection_requests SET scheduled_time=?, updated_at=CURRENT_TIMESTAMP WHERE id=?", (scheduled_time, request_id))
    updated = cursor.rowcount > 0
    connection.commit()
    connection.close()
    if not updated:
        return None, "Collection request not found."
    if row.get("user_id"):
        create_user_notification(row["user_id"], request_id, "time_updated", "Collection Time Updated",
                                 f"The pickup time for request #{request_id} is now {scheduled_time}.")
    return {"id": request_id, "scheduled_time": scheduled_time}, None


def auto_complete_approved_requests(today_str=None):
    """Automatically mark overdue Approved requests (collection_date < today) as Completed."""
    from datetime import timezone
    if today_str is None:
        ist_now = datetime.now(timezone(timedelta(hours=5, minutes=30)))
        today_str = ist_now.date().isoformat()
    connection = get_connection()
    cursor = connection.execute("""
        UPDATE collection_requests
        SET status = 'Completed',
            completed_at = COALESCE(completed_at, CURRENT_TIMESTAMP),
            updated_at = CURRENT_TIMESTAMP
        WHERE status = 'Approved'
          AND collection_date < ?
    """, (today_str,))
    count = cursor.rowcount
    connection.commit()
    connection.close()
    return count


def get_bulk_postpone_preview(target_date):
    """Return eligible Pending/Approved requests scheduled on target_date with computed next valid dates."""
    clean_date = (target_date or "").strip()
    try:
        date.fromisoformat(clean_date)
    except (TypeError, ValueError):
        return [], "Invalid date format. Use YYYY-MM-DD."
    connection = get_connection()
    rows = connection.execute("""
        SELECT id, user_id, name, waste_type, collection_date, status, scheduled_time
        FROM collection_requests
        WHERE collection_date = ?
          AND status IN ('Pending', 'Approved')
          AND waste_type IN ('Wet Waste', 'Dry Waste', 'Hazardous Waste')
        ORDER BY waste_type, id
    """, (clean_date,)).fetchall()
    connection.close()
    items = []
    for r in rows:
        item = dict(r)
        item["new_collection_date"] = get_next_valid_collection_date(item["waste_type"], after_date=clean_date)
        items.append(item)
    return items, None


def bulk_postpone_requests(target_date, reason="", admin_username="admin"):
    """Atomically postpone all eligible Pending/Approved requests on target_date to each waste type's next valid day."""
    clean_date = (target_date or "").strip()
    clean_reason = (reason or "").strip() or "Bulk postponed by administrator."
    try:
        date.fromisoformat(clean_date)
    except (TypeError, ValueError):
        return None, "Invalid date format. Use YYYY-MM-DD."

    connection = get_connection()
    try:
        connection.execute("BEGIN")
        rows = connection.execute("""
            SELECT * FROM collection_requests
            WHERE collection_date = ?
              AND status IN ('Pending', 'Approved')
              AND waste_type IN ('Wet Waste', 'Dry Waste', 'Hazardous Waste')
            ORDER BY id
        """, (clean_date,)).fetchall()

        if not rows:
            connection.rollback()
            connection.close()
            return {"count": 0, "items": []}, "No eligible Pending or Approved requests found for that date."

        updated_items = []
        for row in rows:
            item = dict(row)
            old_date = item["collection_date"]
            old_status = item["status"]
            new_date = get_next_valid_collection_date(item["waste_type"], after_date=clean_date)
            connection.execute("""
                UPDATE collection_requests
                SET status = 'Approved',
                    previous_date = ?,
                    collection_date = ?,
                    postponed_reason = ?,
                    approved_at = COALESCE(approved_at, CURRENT_TIMESTAMP),
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ? AND status IN ('Pending', 'Approved') AND collection_date = ?
            """, (old_date, new_date, clean_reason, item["id"], old_date))

            if item.get("user_id"):
                notif_msg = f"Your {item['waste_type']} pickup was postponed from {old_date} to {new_date}. Reason: {clean_reason}"
                exists = connection.execute("""
                    SELECT 1 FROM notifications
                    WHERE user_id = ? AND request_id = ? AND notif_type = 'postponed' AND message = ?
                """, (item["user_id"], item["id"], notif_msg)).fetchone()
                if not exists:
                    connection.execute("""
                        INSERT INTO notifications (user_id, request_id, notif_type, title, message)
                        VALUES (?, ?, 'postponed', 'Collection Postponed by Admin', ?)
                    """, (item["user_id"], item["id"], notif_msg))

            connection.execute("""
                INSERT INTO security_logs (event_type, username, ip_address, details)
                VALUES ('BULK_POSTPONE_REQUEST', ?, 'internal', ?)
            """, (
                admin_username,
                f"Request #{item['id']} ({item['waste_type']}): {old_status}->Approved, {old_date}->{new_date}. Reason: {clean_reason}"
            ))
            updated_items.append({
                "id": item["id"],
                "waste_type": item["waste_type"],
                "previous_status": old_status,
                "new_status": "Approved",
                "previous_date": old_date,
                "new_collection_date": new_date
            })

        connection.commit()
        connection.close()
        return {"count": len(updated_items), "items": updated_items, "target_date": clean_date, "reason": clean_reason}, None
    except Exception as exc:
        connection.rollback()
        connection.close()
        return None, f"Bulk postponement rolled back due to error: {exc}"


def cleanup_old_completed_requests(days=365):
    connection = get_connection()
    cutoff = (date.today() - timedelta(days=days)).isoformat()
    cursor = connection.execute("DELETE FROM collection_requests WHERE status='Completed' AND completed_at < ?", (cutoff,))
    deleted = cursor.rowcount
    connection.commit()
    connection.close()
    return deleted


def get_admin_analytics():
    connection = get_connection()
    total_residents = connection.execute("SELECT COUNT(*) AS n FROM users").fetchone()["n"]
    total_requests = connection.execute("SELECT COUNT(*) AS n FROM collection_requests").fetchone()["n"]
    pending = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE status='Pending'").fetchone()["n"]
    approved = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE status='Approved'").fetchone()["n"]
    completed = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE status='Completed'").fetchone()["n"]
    wet = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE waste_type='Wet Waste'").fetchone()["n"]
    dry = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE waste_type='Dry Waste'").fetchone()["n"]
    haz = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE waste_type='Hazardous Waste'").fetchone()["n"]
    offline_synced = connection.execute("SELECT COUNT(*) AS n FROM collection_requests WHERE sync_source='offline_buffer'").fetchone()["n"]
    connection.close()
    denominator = total_requests or 1
    return {"total_residents": total_residents, "total_requests": total_requests, "pending": pending,
            "approved": approved, "completed": completed, "offline_synced_count": offline_synced,
            "wet_count": wet, "dry_count": dry, "haz_count": haz,
            "wet_pct": round(wet * 100 / denominator), "dry_pct": round(dry * 100 / denominator),
            "haz_pct": round(haz * 100 / denominator)}


def add_user_feedback(user_id, category, subject, message):
    connection = get_connection()
    connection.execute("INSERT INTO user_feedback (user_id, category, subject, message) VALUES (?, ?, ?, ?)",
                       (user_id, category, subject, message))
    connection.commit()
    connection.close()


def get_user_feedback(user_id):
    connection = get_connection()
    rows = connection.execute("SELECT * FROM user_feedback WHERE user_id=? ORDER BY created_at DESC", (user_id,)).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def get_all_feedback():
    connection = get_connection()
    rows = connection.execute("""
        SELECT f.*, u.name AS resident_name, u.username
        FROM user_feedback f LEFT JOIN users u ON u.id=f.user_id
        ORDER BY f.created_at DESC
    """).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def mark_feedback_viewed(feedback_id):
    connection = get_connection()
    row = connection.execute("SELECT * FROM user_feedback WHERE id=?", (feedback_id,)).fetchone()
    if not row:
        connection.close()
        return None, False
    row_dict = dict(row)
    if row_dict.get("viewed_at"):
        connection.close()
        return row_dict, False
    connection.execute("UPDATE user_feedback SET viewed_at=CURRENT_TIMESTAMP WHERE id=? AND viewed_at IS NULL", (feedback_id,))
    connection.commit()
    updated = connection.execute("SELECT * FROM user_feedback WHERE id=?", (feedback_id,)).fetchone()
    connection.close()
    return (dict(updated) if updated else row_dict), True


def save_feedback_response(feedback_id, response):
    connection = get_connection()
    row = connection.execute("SELECT * FROM user_feedback WHERE id=?", (feedback_id,)).fetchone()
    if not row:
        connection.close()
        return None
    connection.execute("UPDATE user_feedback SET admin_response=?, responded_at=CURRENT_TIMESTAMP WHERE id=?", (response, feedback_id))
    connection.commit()
    updated = connection.execute("SELECT * FROM user_feedback WHERE id=?", (feedback_id,)).fetchone()
    connection.close()
    return dict(updated) if updated else dict(row)
