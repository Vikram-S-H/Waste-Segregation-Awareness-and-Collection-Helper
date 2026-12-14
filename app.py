import os
import sqlite3
import time
from datetime import date, datetime
from flask import (
    Flask, render_template, request, redirect, url_for,
    session, jsonify, Response
)
from functools import wraps

from config import (
    SECRET_KEY, ADMIN_USERNAME, ADMIN_PASSWORD_HASH,
    MAX_LOGIN_ATTEMPTS, LOCKOUT_DURATION_SECONDS, GOOGLE_MAPS_API_KEY,
    SESSION_COOKIE_SECURE, SESSION_COOKIE_HTTPONLY, SESSION_COOKIE_SAMESITE,
    AI_PROVIDER, ENVIRONMENT
)
from database import (
    init_all_tables,
    register_user,
    get_user_by_username,
    get_user_by_phone,
    get_user_by_name,
    get_user_by_id,
    save_request,
    batch_sync_requests,
    get_connection,
    record_login_failure,
    reset_login_failures,
    is_account_locked,
    log_security_event,
    get_user_eco_stats,
    cancel_user_request,
    auto_postpone_unapproved_requests,
    get_user_notifications,
    mark_notifications_read,
    get_default_scheduled_time,
    is_valid_mobile_number,
    is_in_collector_area
)
from security import (
    generate_salt,
    hash_password,
    verify_password,
    generate_csrf_token,
    validate_csrf_token,
    validate_username,
    validate_password_strength
)
from ai_service import process_ai_chat, classify_waste_item, classify_waste_image

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config["SESSION_COOKIE_HTTPONLY"] = SESSION_COOKIE_HTTPONLY
app.config["SESSION_COOKIE_SAMESITE"] = SESSION_COOKIE_SAMESITE
app.config["SESSION_COOKIE_SECURE"] = SESSION_COOKIE_SECURE
app.config["PERMANENT_SESSION_LIFETIME"] = 3600

# Initialize and migrate database schema on startup
init_all_tables()


# Context Processor to supply global security & session data to templates
@app.context_processor
def inject_global_template_vars():
    return {
        "csrf_token": generate_csrf_token(),
        "is_user_logged_in": bool(session.get("user_id")),
        "current_user_id": session.get("user_id", ""),
        "current_user_name": session.get("user_name", ""),
        "current_year": datetime.now().year
    }


# Role-Based Access Control Decorator
def user_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("user_login"))
        return f(*args, **kwargs)
    return decorated_function


# PWA & Service Worker routes
@app.route("/manifest.json")
def serve_manifest():
    path = os.path.join(app.static_folder, "manifest.json")
    with open(path, "rb") as asset:
        data = asset.read()
    return Response(data, mimetype="application/manifest+json")


@app.route("/sw.js")
def serve_sw():
    path = os.path.join(app.static_folder, "sw.js")
    with open(path, "rb") as asset:
        data = asset.read()
    response = Response(data, mimetype="application/javascript")
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return response


# Public Community Pages
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/awareness")
def awareness():
    return render_template("awareness.html")


@app.route("/classification")
def classification():
    return render_template("classification.html")


@app.route("/schedules")
def schedules():
    return render_template("schedules.html")


# User Registration with Mobile Number & Step 2 Salt + Hash Security
@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    form_data = {"name": "", "phone": "", "address": "", "username": ""}
    if request.method == "POST":
        csrf = request.form.get("csrf_token")
        if not validate_csrf_token(csrf):
            return render_template("register.html", error="Security validation token expired. Please retry.", form_data=form_data)

        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        form_data = {"name": name, "phone": phone, "address": address, "username": username}

        valid_phone, phone_err = is_valid_mobile_number(phone)
        valid_username, username_err = validate_username(username)
        valid_password, password_err = validate_password_strength(password)

        if not all([name, phone, address, username, password, confirm_password]):
            error = "Please fill in all required fields."
        elif not valid_phone:
            error = phone_err
        elif not valid_username:
            error = username_err
        elif not valid_password:
            error = password_err
        elif password != confirm_password:
            error = "Password and confirmation password do not match."
        elif get_user_by_phone(phone):
            error = "This mobile number is already registered. Please sign in or use another number."
        elif get_user_by_username(username):
            error = "This username is already taken. Please choose another username."
        else:
            password_hash, salt = hash_password(password)
            try:
                register_user(name, phone, address, username, password_hash, salt, phone_verified=0)
            except sqlite3.IntegrityError:
                error = "This username is already taken. Please choose another username."
            else:
                log_security_event("USER_REGISTRATION", username, request.remote_addr, f"Account registered with mobile number {phone}")
                return redirect(url_for("user_login", registered="1"))

    return render_template(
        "register.html",
        error=error,
        form_data=form_data
    )


# User Login with 4-Step Security Lock
@app.route("/user-login", methods=["GET", "POST"])
def user_login():
    error = None
    lockout_remaining = 0

    if request.method == "POST":
        csrf = request.form.get("csrf_token")
        if not validate_csrf_token(csrf):
            return render_template("user_login.html", error="Session token expired. Please retry.")

        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")

        # Step 4 Security Check: Brute-Force Shield / Account Lockout
        is_locked, lockout_remaining = is_account_locked(username)
        if is_locked:
            minutes = (lockout_remaining // 60) + 1
            error = f"Account temporarily locked due to multiple failed attempts. Please wait {minutes} minute(s)."
            log_security_event("LOGIN_LOCKOUT_BLOCKED", username, request.remote_addr, f"{lockout_remaining}s remaining")
            return render_template("user_login.html", error=error, lockout=True)

        user = get_user_by_username(username)

        # Step 3 Security Check: Salted cryptographic password verification
        if user and verify_password(user["password"], password, user["salt"]):
            # Reset failure counters and clear old session data to prevent fixation
            reset_login_failures(username)
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            generate_csrf_token()

            log_security_event("LOGIN_SUCCESS", username, request.remote_addr, "User authenticated")
            return redirect(url_for("user_dashboard"))
        else:
            if user:
                record_login_failure(username, max_attempts=MAX_LOGIN_ATTEMPTS, lockout_minutes=max(1, LOCKOUT_DURATION_SECONDS // 60))
            log_security_event("LOGIN_FAILURE", username, request.remote_addr, "Invalid credentials")
            error = "Invalid username or password. Please try again."

    return render_template("user_login.html", error=error)


@app.route("/user-dashboard")
@user_required
def user_dashboard():
    auto_postpone_unapproved_requests(user_id=session["user_id"])

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM collection_requests
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (session["user_id"],))

    collection_requests = cursor.fetchall()
    connection.close()

    eco_stats = get_user_eco_stats(session["user_id"])
    notifications = get_user_notifications(session["user_id"], limit=20)

    return render_template(
        "user_dashboard.html",
        user_name=session.get("user_name"),
        collection_requests=collection_requests,
        eco_stats=eco_stats,
        notifications=notifications
    )


@app.route("/cancel-request/<int:request_id>", methods=["POST"])
@user_required
def cancel_request(request_id):
    csrf = request.form.get("csrf_token")
    if not validate_csrf_token(csrf):
        return "Security validation failed. Please refresh.", 400

    cancel_user_request(request_id, session["user_id"])
    return redirect(url_for("user_dashboard", canceled="1"))


@app.route("/user-logout")
def user_logout():
    username = session.get("user_name", "unknown")
    log_security_event("LOGOUT", username, request.remote_addr, "User logged out")
    session.clear()
    return redirect(url_for("user_login"))


# Collection Request Handler (Online & Fallback)
@app.route("/request", methods=["GET", "POST"])
@user_required
def collection_request():
    user = get_user_by_id(session["user_id"])
    if not user:
        session.clear()
        return redirect(url_for("user_login"))

    if request.method == "POST":
        raw_payload = request.get_json(silent=True)
        if raw_payload is not None and not isinstance(raw_payload, dict):
            return jsonify({"success": False, "message": "Invalid JSON payload."}), 400
        payload = raw_payload or {}
        csrf_token = request.form.get("csrf_token") or payload.get("csrf_token")
        if not validate_csrf_token(csrf_token):
            return jsonify({"success": False, "message": "Security validation failed. Please refresh and try again."}), 400

        waste_type = (request.form.get("waste_type") or payload.get("waste_type") or "").strip()
        collection_date = (request.form.get("date") or payload.get("collection_date") or payload.get("date") or "").strip()
        instructions = (request.form.get("instructions") or payload.get("instructions") or "").strip()
        client_uuid = (request.form.get("client_uuid") or payload.get("client_uuid") or "").strip() or None
        latitude = request.form.get("latitude") if "latitude" in request.form else payload.get("latitude")
        longitude = request.form.get("longitude") if "longitude" in request.form else payload.get("longitude")
        if isinstance(latitude, str):
            latitude = latitude.strip()
        if isinstance(longitude, str):
            longitude = longitude.strip()
        location_label = (request.form.get("location_label") or payload.get("location_label") or "").strip()
        location_source = (request.form.get("location_source") or payload.get("location_source") or "").strip()
        maps_url = (request.form.get("maps_url") or payload.get("maps_url") or "").strip()
        scheduled_time = (request.form.get("scheduled_time") or payload.get("scheduled_time") or "").strip()
        location_accuracy = request.form.get("location_accuracy") if "location_accuracy" in request.form else payload.get("location_accuracy")
        if isinstance(location_accuracy, str):
            location_accuracy = location_accuracy.strip()
        formatted_address = (request.form.get("formatted_address") or payload.get("formatted_address") or "").strip()

        allowed_days = {
            "Wet Waste": [0, 2, 4],       # Mon, Wed, Fri
            "Dry Waste": [1, 5],          # Tue, Sat
            "Hazardous Waste": [3]        # Thu
        }

        if not waste_type or not collection_date:
            return jsonify({"success": False, "message": "Please fill in all required fields."}), 400
        if len(instructions) > 500:
            return jsonify({"success": False, "message": "Special instructions must be 500 characters or fewer."}), 400
        if len(scheduled_time) > 60:
            return jsonify({"success": False, "message": "Scheduled pickup time must be 60 characters or fewer."}), 400

        if (latitude in (None, "") and longitude not in (None, "")) or (longitude in (None, "") and latitude not in (None, "")):
            return jsonify({"success": False, "message": "Both latitude and longitude are required for a pinned location."}), 400
        if latitude not in (None, "") and longitude not in (None, ""):
            try:
                lat_f = float(latitude)
                lng_f = float(longitude)
                if not (-90.0 <= lat_f <= 90.0 and -180.0 <= lng_f <= 180.0):
                    return jsonify({"success": False, "message": "Coordinates are out of valid geographic range."}), 400
            except (TypeError, ValueError):
                return jsonify({"success": False, "message": "Invalid latitude or longitude format."}), 400
        if location_accuracy not in (None, ""):
            try:
                acc_f = float(location_accuracy)
                if acc_f < 0:
                    return jsonify({"success": False, "message": "Location accuracy must be non-negative."}), 400
            except (TypeError, ValueError):
                return jsonify({"success": False, "message": "Invalid location accuracy format."}), 400
        if maps_url:
            normalized_maps_url = maps_url.lower()
            if not normalized_maps_url.startswith(("https://www.google.com/maps", "https://maps.google.com/")):
                return jsonify({"success": False, "message": "Maps URL must be a Google Maps HTTPS link."}), 400

        try:
            selected_date = date.fromisoformat(collection_date)
        except ValueError:
            return jsonify({"success": False, "message": "Invalid collection date format."}), 400

        if selected_date < date.today():
            return jsonify({"success": False, "message": "Please select a future date."}), 400

        if waste_type not in allowed_days:
            return jsonify({"success": False, "message": "Invalid waste type selected."}), 400

        if selected_date.weekday() not in allowed_days[waste_type]:
            return jsonify({"success": False, "message": "Selected date does not match the waste collection schedule."}), 400

        pilot_location = formatted_address or location_label or user["address"]
        if not app.config.get("TESTING") and not is_in_collector_area(user["address"], pilot_location):
            return jsonify({
                "success": False,
                "area_unavailable": True,
                "message": "Collection service is not started for this location yet. Collector coverage is expanding soon, and requests outside Mosalehosahalli / MH Halli cannot be submitted during this trial period."
            }), 422

        save_request(
            user["id"],
            user["name"],
            user["phone"],
            user["address"],
            waste_type,
            collection_date,
            instructions,
            client_uuid=client_uuid,
            sync_source="direct",
            latitude=latitude,
            longitude=longitude,
            location_label=location_label,
            location_source=location_source,
            maps_url=maps_url,
            scheduled_time=scheduled_time or get_default_scheduled_time(waste_type),
            location_accuracy=location_accuracy,
            formatted_address=formatted_address
        )

        if request.headers.get("Accept") == "application/json" or request.is_json:
            return jsonify({"success": True, "message": "Request saved successfully."})

        return redirect(url_for("user_dashboard", status="submitted"))

    return render_template("request.html", user=user, google_maps_api_key=GOOGLE_MAPS_API_KEY)


# API: Offline Buffer Batch Synchronization
@app.route("/api/sync-requests", methods=["POST"])
def sync_requests():
    """
    Receives buffered offline requests when the user reconnects to the internet.
    """
    if not session.get("user_id"):
        return jsonify({"success": False, "message": "Authentication required for synchronization."}), 401

    user = get_user_by_id(session["user_id"])
    if not user:
        return jsonify({"success": False, "message": "User not found."}), 401

    raw_payload = request.get_json(silent=True)
    if raw_payload is not None and not isinstance(raw_payload, dict):
        return jsonify({"success": False, "message": "Invalid JSON payload."}), 400
    payload = raw_payload or {}
    csrf_token = payload.get("csrf_token")
    if not validate_csrf_token(csrf_token):
        return jsonify({"success": False, "message": "Security validation failed. Please refresh and try again."}), 400

    requests_buffer = payload.get("requests", [])
    if not isinstance(requests_buffer, list):
        return jsonify({"success": False, "message": "Invalid request buffer."}), 400
    if len(requests_buffer) > 100:
        return jsonify({"success": False, "message": "Offline buffer exceeds the 100-request limit."}), 400
    for buffered in requests_buffer:
        if not isinstance(buffered, dict):
            return jsonify({"success": False, "message": "Invalid buffered request."}), 400
        if len(str(buffered.get("instructions", ""))) > 500:
            return jsonify({"success": False, "message": "Buffered instructions exceed 500 characters."}), 400

        buffered_location = buffered.get("location_label") or buffered.get("address") or user["address"]
        if not is_in_collector_area(user["address"], buffered_location):
            return jsonify({
                "success": False,
                "area_unavailable": True,
                "message": "Collection service is not started for this location yet. Please use Mosalehosahalli / MH Halli during the trial period."
            }), 422

    synced, skipped = batch_sync_requests(
        user["id"],
        user["name"],
        user["phone"],
        user["address"],
        requests_buffer
    )

    log_security_event(
        "OFFLINE_SYNC",
        user["username"],
        request.remote_addr,
        f"Synced {len(synced)} requests, skipped {len(skipped)} duplicates"
    )

    return jsonify({
        "success": True,
        "synced": synced,
        "skipped": skipped,
        "message": f"Successfully uploaded {len(synced)} buffered request(s)."
    })


# API: Connectivity Heartbeat & Service Health
@app.route("/api/health", methods=["GET"])
def api_health():
    try:
        conn = get_connection()
        conn.execute("SELECT 1").fetchone()
        conn.close()
        db_status = "connected"
    except Exception:
        db_status = "error"
    return jsonify({
        "status": "ok" if db_status == "connected" else "degraded",
        "service": "waste-helper-api",
        "version": "1.0",
        "database": db_status,
        "server_time": datetime.now().isoformat(),
    }), (200 if db_status == "connected" else 503)


# API: Connectivity Heartbeat Ping
@app.route("/api/ping", methods=["GET"])
def api_ping():
    return jsonify({
        "status": "online",
        "server_time": datetime.now().isoformat(),
        "pwa_active": True
    })


# API: Local-First AI Community Assistant (Ollama / Optional Cloud / EcoBot Fallback)
@app.route("/api/chat", methods=["POST"])
def api_chat():
    raw_data = request.get_json(silent=True)
    if raw_data is not None and not isinstance(raw_data, dict):
        return jsonify({"reply": "Invalid request payload.", "status": "invalid"}), 400
    data = raw_data or {}
    message = str(data.get("message", "")).strip()
    language = str(data.get("language", "en")).strip().lower()
    provider = str(data.get("provider", AI_PROVIDER)).strip().lower() or AI_PROVIDER
    history = data.get("history", [])
    if not isinstance(history, list):
        history = []

    now = time.time()
    bucket = _chat_rate_buckets.setdefault(request.remote_addr or "unknown", [])
    bucket[:] = [timestamp for timestamp in bucket if now - timestamp < 60]
    if len(bucket) >= 30:
        return jsonify({"reply": "Too many requests. Please wait a minute and try again.", "status": "rate_limited"}), 429
    bucket.append(now)

    if not message:
        return jsonify({"reply": "Please enter a question or waste item.", "status": "empty"}), 400
    if len(message) > 1000:
        return jsonify({"reply": "Please keep your question under 1000 characters.", "status": "invalid"}), 400

    if language not in ("en", "hi", "kn"):
        language = "en"
    if provider not in ("auto", "local", "ollama", "hybrid", "claude", "chatgpt", "openai", "gemini"):
        provider = AI_PROVIDER

    user_context = None
    if session.get("user_id"):
        auth_user = get_user_by_id(session["user_id"])
        if auth_user:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT waste_type, collection_date, scheduled_time, status
                FROM collection_requests
                WHERE user_id = ?
                ORDER BY created_at DESC
                LIMIT 5
            """, (auth_user["id"],))
            recent_reqs = [dict(r) for r in cur.fetchall()]
            conn.close()
            user_context = {
                "authenticated": True,
                "name": auth_user["name"],
                "address": auth_user["address"],
                "recent_requests": recent_reqs,
            }

    result = process_ai_chat(message, provider=provider, lang=language, history=history[-8:], user_context=user_context)
    return jsonify(result)


# API: Unified Waste Search (uses the same AI classifier as EcoBot chat)
@app.route("/api/search", methods=["GET"])
def api_search():
    item = request.args.get("q", request.args.get("item", "")).strip()
    lang = request.args.get("lang", "en").strip().lower() or "en"
    provider = request.args.get("provider", "").strip().lower() or None
    if not item:
        return jsonify({"found": False, "message": "Search query missing"}), 400
    if len(item) > 500:
        return jsonify({"found": False, "message": "Search query is too long"}), 400
    if lang not in ("en", "hi", "kn"):
        lang = "en"

    result = classify_waste_item(item, lang=lang, provider=provider)
    result["search_query"] = item
    result["ai_source"] = result.get("provider", "ecobot-professional")
    return jsonify(result)


# API: Real-Time Waste Classifier
@app.route("/api/classify", methods=["GET"])
def api_classify():
    item = request.args.get("item", "").strip()
    lang = request.args.get("lang", "en").strip().lower() or "en"
    provider = request.args.get("provider", "").strip().lower() or None
    if not item:
        return jsonify({"found": False, "message": "Item query missing"}), 400
    if len(item) > 500:
        return jsonify({"found": False, "message": "Item query is too long"}), 400
    if lang not in ("en", "hi", "kn"):
        lang = "en"

    result = classify_waste_item(item, lang=lang, provider=provider)
    return jsonify(result)


# API: AI Image-Based Waste Classifier (Ollama Vision / Offline Filename Fallback)
@app.route("/api/classify-image", methods=["POST"])
def api_classify_image():
    raw_data = request.get_json(silent=True)
    if not isinstance(raw_data, dict):
        return jsonify({"found": False, "message": "Invalid image payload"}), 400

    image_data = str(raw_data.get("image", "")).strip()
    filename = str(raw_data.get("filename", "")).strip()[:255]
    lang = str(raw_data.get("lang", "en")).strip().lower()
    if lang not in ("en", "hi", "kn"):
        lang = "en"
    if not image_data and not filename:
        return jsonify({"found": False, "message": "Image or filename required"}), 400
    if len(image_data) > 6_000_000:
        return jsonify({"found": False, "message": "Uploaded image exceeds maximum allowed size"}), 400

    result = classify_waste_image(image_data, filename=filename, lang=lang)
    return jsonify(result)


# API: Session State (Non-Sensitive)
@app.route("/api/session-state", methods=["GET"])
def api_session_state():
    user_id = session.get("user_id")
    return jsonify({
        "authenticated": bool(user_id),
        "user_id": str(user_id) if user_id else None,
        "csrf_token": generate_csrf_token() if user_id else None
    })


# API: Resident Notifications & Auto-Postpone Check
@app.route("/api/notifications", methods=["GET"])
def api_notifications():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "authenticated": False, "notifications": [], "unread_count": 0}), 401

    postponed = auto_postpone_unapproved_requests(user_id=user_id)
    notifications = get_user_notifications(user_id, limit=25)
    unread_count = sum(1 for n in notifications if not n["is_read"])

    return jsonify({
        "success": True,
        "authenticated": True,
        "auto_postponed_count": len(postponed),
        "unread_count": unread_count,
        "notifications": notifications,
        "csrf_token": generate_csrf_token()
    })


@app.route("/api/notifications/mark-read", methods=["POST"])
def api_mark_notifications_read():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "message": "Authentication required."}), 401

    raw_payload = request.get_json(silent=True)
    if raw_payload is not None and not isinstance(raw_payload, dict):
        return jsonify({"success": False, "message": "Invalid JSON payload."}), 400
    payload = raw_payload or {}
    csrf_token = payload.get("csrf_token")
    if not validate_csrf_token(csrf_token):
        return jsonify({"success": False, "message": "Security validation failed."}), 400

    ids = payload.get("ids")
    updated = mark_notifications_read(user_id, notification_ids=ids if isinstance(ids, list) else None)
    return jsonify({"success": True, "updated": updated})


# API: Live Registration Check (Full Name, Username, Mobile Number)
@app.route("/api/register-check", methods=["GET"])
def api_register_check():
    name = str(request.args.get("name", "")).strip()
    username = str(request.args.get("username", "")).strip().lower()
    phone = str(request.args.get("phone", "")).strip()

    result = {}
    if name:
        result["name"] = {"available": get_user_by_name(name) is None, "message": "This full name is already registered." if get_user_by_name(name) else "Full name is available."}
    if username:
        valid, policy_message = validate_username(username)
        if not valid:
            result["username"] = {"available": False, "message": policy_message}
        else:
            exists = get_user_by_username(username) is not None
            result["username"] = {
                "available": not exists,
                "message": "This username is already taken. Please choose another username." if exists else "Username is available."
            }
    if phone:
        valid, policy_message = is_valid_mobile_number(phone)
        if not valid:
            result["phone"] = {"available": False, "message": policy_message}
        else:
            exists = get_user_by_phone(phone) is not None
            result["phone"] = {"available": not exists, "message": "This mobile number is already registered." if exists else "Mobile number is available."}

    return jsonify({"success": True, "checks": result})


# =========================================================
# ADMINISTRATOR ACCESS: DISABLED IN WEB BROWSERS
# For maximum security, administrative access is prohibited
# over the public web browser. The administrator console
# can ONLY be opened locally inside VS Code via admin_desktop.py.
# =========================================================

@app.route("/portal-admin/login", methods=["GET", "POST"])
@app.route("/portal-admin/dashboard", methods=["GET", "POST"])
@app.route("/portal-admin/<path:subpath>", methods=["GET", "POST"])
@app.route("/portal-admin", methods=["GET", "POST"])
@app.route("/admin-login", methods=["GET", "POST"])
@app.route("/admin-dashboard", methods=["GET", "POST"])
@app.route("/admin-logout", methods=["GET", "POST"])
def admin_browser_blocked(subpath=None):
    log_security_event(
        "ADMIN_BROWSER_ACCESS_BLOCKED",
        "Anonymous",
        request.remote_addr,
        f"Blocked browser attempt to access admin path: {request.path}"
    )
    return render_template("admin_blocked.html"), 403


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(self), microphone=(self), geolocation=(self)"
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    if ENVIRONMENT == "production":
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers.setdefault(
        "Content-Security-Policy",
        "default-src 'self'; img-src 'self' data: https://tile.openstreetmap.org https://*.tile.openstreetmap.org https://*.basemaps.cartocdn.com https://server.arcgisonline.com https://maps.googleapis.com https://maps.gstatic.com https://*.googleusercontent.com https://unpkg.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://unpkg.com; "
        "font-src 'self' https://fonts.gstatic.com; "
        "script-src 'self' 'unsafe-inline' https://maps.googleapis.com https://maps.gstatic.com https://unpkg.com; "
        "connect-src 'self' https://nominatim.openstreetmap.org https://maps.googleapis.com https://maps.gstatic.com https://tile.openstreetmap.org https://*.tile.openstreetmap.org https://*.basemaps.cartocdn.com https://server.arcgisonline.com; "
        "frame-src 'self' https://maps.google.com https://www.google.com; "
        "object-src 'none'; base-uri 'self'"
    )
    return response


_chat_rate_buckets = {}
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)