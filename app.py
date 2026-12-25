import csv
import io
import os
import re
import json
import hmac
import hashlib
import secrets
import sqlite3
import base64
import tempfile
import time
from datetime import date, datetime, timedelta, timezone
from flask import (
    Flask, render_template, request, redirect, url_for,
    session, jsonify, Response, flash
)
from functools import wraps
from werkzeug.security import generate_password_hash

from config import (
    SECRET_KEY, ADMIN_USERNAME, ADMIN_PASSWORD_HASH, ADMIN_PASSWORD_OVERRIDE_FILE,
    MAX_LOGIN_ATTEMPTS, LOCKOUT_DURATION_SECONDS, GOOGLE_MAPS_API_KEY,
    SESSION_COOKIE_SECURE, SESSION_COOKIE_HTTPONLY, SESSION_COOKIE_SAMESITE,
    ENVIRONMENT
)
from database import (
    init_all_tables,
    register_user,
    get_user_by_username,
    get_user_by_phone,
    get_user_by_name,
    get_user_by_id,
    update_user_contact_details,
    save_request,
    batch_sync_requests,
    get_connection,
    record_login_failure,
    reset_login_failures,
    is_account_locked,
    is_admin_ip_locked,
    record_admin_login_failure,
    reset_admin_login_failures,
    log_security_event,
    cancel_user_request,
    auto_postpone_unapproved_requests,
    auto_complete_approved_requests,
    get_bulk_postpone_preview,
    bulk_postpone_requests,
    get_user_notifications,
    mark_notifications_read,
    get_default_scheduled_time,
    is_valid_mobile_number,
    is_in_collector_area,
    verify_address_in_mh_halli,
    get_admin_analytics,
    approve_collection_request,
    postpone_collection_request,
    update_collection_schedule_time,
    cleanup_old_completed_requests,
    get_user_by_email,
    create_email_otp_challenge,
    get_email_otp_challenge,
    count_recent_email_otp_challenges,
    update_email_otp_challenge_code,
    increment_email_otp_attempt,
    verify_email_otp_challenge,
    consume_email_otp_challenge,
    delete_email_otp_challenge,
    update_password_with_verified_otp,
    update_user_email,
    add_user_feedback,
    get_user_feedback,
    get_all_feedback,
    mark_feedback_viewed,
    save_feedback_response,
    create_user_notification,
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
from email_service import send_otp_email
from ai_service import process_ai_chat, classify_waste_item, classify_waste_image

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config["SESSION_COOKIE_HTTPONLY"] = SESSION_COOKIE_HTTPONLY
app.config["SESSION_COOKIE_SAMESITE"] = SESSION_COOKIE_SAMESITE
app.config["SESSION_COOKIE_SECURE"] = SESSION_COOKIE_SECURE
app.config["PERMANENT_SESSION_LIFETIME"] = 3600

# Initialize and migrate database schema on startup
init_all_tables()


IST_TZ = timezone(timedelta(hours=5, minutes=30), name="IST")


@app.template_filter("ist_time")
def format_ist_time(value):
    """Convert a UTC SQLite timestamp string (YYYY-MM-DD HH:MM:SS) to IST display string."""
    if not value:
        return ""
    text = str(value).strip()
    try:
        dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return text
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(IST_TZ).strftime("%d %b %Y, %I:%M %p IST")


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
@app.route("/offline-dashboard")
def offline_resident_dashboard():
    return render_template("offline_dashboard.html")


@app.route("/offline-login", methods=["GET"])
def offline_resident_login():
    if session.get("user_id"):
        return redirect(url_for("user_dashboard"))
    return render_template("offline_login.html")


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


# User Registration with verified email OTP before account creation.
@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    form_data = {"name": "", "phone": "", "address": "", "username": "", "email": ""}
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            return render_template("register.html", error="Security validation token expired. Please retry.", form_data=form_data), 400

        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        address = request.form.get("address", "").strip()
        username = request.form.get("username", "").strip().lower()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        form_data = {"name": name, "phone": phone, "address": address, "username": username, "email": email}

        valid_phone, phone_err = is_valid_mobile_number(phone)
        valid_username, username_err = validate_username(username)
        valid_password, password_err = validate_password_strength(password)
        valid_email = bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))
        addr_ok, addr_err = (True, "")
        if address and is_in_collector_area(address) and not app.config.get("TESTING"):
            addr_ok, addr_err = verify_address_in_mh_halli(address)

        if not all([name, phone, address, username, email, password, confirm_password]):
            error = "Please fill in all required fields."
        elif not valid_email:
            error = "Please enter a valid email address."
        elif len(address) < 8 or not any(ch.isalpha() for ch in address):
            error = "Please enter a valid complete address."
        elif not is_in_collector_area(address):
            error = "Registration is currently restricted to Mosale Hosahalli (573212). Please include Mosale Hosahalli or 573212 in your address."
        elif not addr_ok:
            error = addr_err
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
        elif get_user_by_email(email):
            error = "This email address is already registered. Please use another email or sign in."
        else:
            password_hash, salt = hash_password(password)
            registration_payload = {
                "name": name, "phone": phone, "address": address,
                "username": username, "password_hash": password_hash, "salt": salt,
                "email": email,
            }
            ok, message = _start_email_otp(email, "registration", payload=registration_payload)
            if ok:
                return redirect(url_for("verify_otp"))
            error = message

    return render_template("register.html", error=error, form_data=form_data)


def _otp_digest(challenge_id, otp):
    secret = str(app.secret_key or "").encode("utf-8")
    return hmac.new(secret, f"{challenge_id}:{otp}".encode("utf-8"), hashlib.sha256).hexdigest()


def _start_email_otp(email, purpose, user_id=None, payload=None):
    email = str(email or "").strip().lower()
    if count_recent_email_otp_challenges(email, purpose, 60) >= 5:
        return False, "Too many OTP requests. Please try again after one hour."
    challenge_id = secrets.token_urlsafe(24)
    otp = f"{secrets.randbelow(1000000):06d}"
    now = datetime.now()
    expires = now + timedelta(minutes=10)
    create_email_otp_challenge(
        challenge_id, email, purpose, _otp_digest(challenge_id, otp),
        expires.isoformat(timespec="seconds"), now.isoformat(timespec="seconds"),
        user_id=user_id, payload_json=json.dumps(payload) if payload else None
    )
    sent, message = send_otp_email(email, otp, purpose)
    if not sent:
        delete_email_otp_challenge(challenge_id)
        return False, message
    session["email_otp_challenge_id"] = challenge_id
    session["email_otp_purpose"] = purpose
    session.pop("verified_email_otp_challenge_id", None)
    return True, "OTP sent."


def _challenge_is_active(challenge):
    if not challenge or challenge["consumed_at"]:
        return False
    try:
        return datetime.fromisoformat(challenge["expires_at"]) >= datetime.now()
    except (TypeError, ValueError):
        return False


@app.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():
    challenge_id = session.get("email_otp_challenge_id")
    challenge = get_email_otp_challenge(challenge_id)
    if not _challenge_is_active(challenge) or challenge["attempts"] >= 5:
        purpose = challenge["purpose"] if challenge else session.get("email_otp_purpose")
        session.pop("email_otp_challenge_id", None)
        session.pop("email_otp_purpose", None)
        flash("Your OTP has expired or the attempt limit was reached. Please request a new code.", "error")
        if purpose in ("password_reset", "change_password"):
            return redirect(url_for("forgot_password") if purpose == "password_reset" else url_for("change_password"))
        if purpose == "email_update":
            return redirect(url_for("add_email"))
        return redirect(url_for("register"))

    error = None
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            error = "Security validation failed. Refresh the page and try again."
        else:
            otp = request.form.get("otp", "").strip()
            if not re.fullmatch(r"\d{6}", otp) or not hmac.compare_digest(_otp_digest(challenge_id, otp), challenge["otp_hash"]):
                increment_email_otp_attempt(challenge_id)
                error = "The OTP is incorrect. Check the code and try again."
                challenge = get_email_otp_challenge(challenge_id)
            else:
                purpose = challenge["purpose"]
                if purpose == "registration":
                    payload = json.loads(challenge["payload_json"] or "{}")
                    try:
                        if get_user_by_username(payload.get("username")) or get_user_by_phone(payload.get("phone")) or get_user_by_email(payload.get("email")):
                            raise sqlite3.IntegrityError("Registration details are already in use")
                        register_user(payload["name"], payload["phone"], payload["address"],
                                      payload["username"], payload["password_hash"], payload["salt"],
                                      phone_verified=0, email=payload["email"], email_verified=1)
                    except (sqlite3.IntegrityError, KeyError, TypeError):
                        error = "These registration details are already in use or no longer valid. Please register again."
                    else:
                        consume_email_otp_challenge(challenge_id)
                        log_security_event("USER_REGISTRATION", payload["username"], request.remote_addr,
                                           "Account registered after email OTP verification")
                        session.pop("email_otp_challenge_id", None)
                        session.pop("email_otp_purpose", None)
                        flash("Your email is verified and your account has been created. You can now sign in.", "success")
                        return redirect(url_for("user_login", registered="1"))
                elif purpose == "email_update":
                    if not session.get("user_id") or int(challenge["user_id"] or 0) != int(session["user_id"]):
                        error = "Please sign in again before verifying this email address."
                    elif get_user_by_email(challenge["email"]):
                        error = "This email address is already linked to another account."
                    elif update_user_email(session["user_id"], challenge["email"]):
                        consume_email_otp_challenge(challenge_id)
                        session.pop("email_otp_challenge_id", None)
                        session.pop("email_otp_purpose", None)
                        create_user_notification(session["user_id"], None, "email_verified", "Email address verified",
                                                 "Your account email address has been verified successfully.")
                        flash("Your email address is verified and saved to your account.", "success")
                        return redirect(url_for("user_dashboard"))
                    else:
                        error = "We could not update your email address. Please try again."
                elif purpose in ("password_reset", "change_password"):
                    if purpose == "change_password" and (not session.get("user_id") or int(challenge["user_id"] or 0) != int(session["user_id"])):
                        error = "Your login session changed. Please start the password change again."
                    elif verify_email_otp_challenge(challenge_id):
                        session["verified_email_otp_challenge_id"] = challenge_id
                        return redirect(url_for("reset_password"))
                    else:
                        error = "This OTP has already been used. Request a new code."
                else:
                    error = "This OTP request is not valid. Please start again."

    return render_template("verify_otp.html", email=challenge["email"], purpose=challenge["purpose"], error=error)


@app.route("/resend-otp", methods=["POST"])
def resend_otp():
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400
    challenge_id = session.get("email_otp_challenge_id")
    challenge = get_email_otp_challenge(challenge_id)
    if not challenge or challenge["consumed_at"] or challenge["verified_at"] or challenge["resend_count"] >= 4:
        purpose = challenge["purpose"] if challenge else session.get("email_otp_purpose")
        flash("This OTP request cannot be resent. Please start again.", "error")
        if challenge and challenge["verified_at"] and purpose in ("password_reset", "change_password"):
            return redirect(url_for("reset_password"))
        restart_endpoint = {
            "password_reset": "forgot_password",
            "change_password": "change_password",
            "email_update": "add_email",
            "registration": "register",
        }.get(purpose, "register")
        return redirect(url_for(restart_endpoint))
    try:
        last_sent = datetime.fromisoformat(challenge["last_sent_at"])
    except (TypeError, ValueError):
        last_sent = datetime.min
    if (datetime.now() - last_sent).total_seconds() < 60:
        flash("Please wait at least 60 seconds before requesting another OTP.", "error")
        return redirect(url_for("verify_otp"))
    otp = f"{secrets.randbelow(1000000):06d}"
    sent, message = send_otp_email(challenge["email"], otp, challenge["purpose"])
    if not sent:
        flash(message, "error")
        return redirect(url_for("verify_otp"))
    now = datetime.now()
    update_email_otp_challenge_code(challenge_id, _otp_digest(challenge_id, otp),
                                    (now + timedelta(minutes=10)).isoformat(timespec="seconds"),
                                    now.isoformat(timespec="seconds"))
    flash("A new OTP has been sent to your email.", "success")
    return redirect(url_for("verify_otp"))


@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    error = None
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            error = "Security validation failed. Please refresh and try again."
        else:
            email = request.form.get("email", "").strip().lower()
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                error = "Enter a valid registered email address."
            else:
                user = get_user_by_email(email, verified_only=True)
                if user:
                    ok, message = _start_email_otp(email, "password_reset", user_id=user["id"])
                    if not ok:
                        error = message
                    else:
                        return redirect(url_for("verify_otp"))
                else:
                    flash("If this email belongs to a verified account, a password reset code has been sent.", "info")
                    return redirect(url_for("forgot_password"))
    return render_template("email_entry.html", title="Forgot password", description="Enter the verified email address linked to your account. We will send you a one-time code.", email_value="", email_fixed=False, form_action=url_for("forgot_password"), error=error)


@app.route("/change-password", methods=["GET", "POST"])
@user_required
def change_password():
    user = get_user_by_id(session["user_id"])
    if not user:
        session.clear()
        return redirect(url_for("user_login"))
    if not user["email"] or not user["email_verified"]:
        flash("Verify an email address before changing your password.", "info")
        return redirect(url_for("add_email"))
    error = None
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            error = "Security validation failed. Please refresh and try again."
        else:
            ok, message = _start_email_otp(user["email"], "change_password", user_id=user["id"])
            if ok:
                return redirect(url_for("verify_otp"))
            error = message
    return render_template("email_entry.html", title="Change password", description="We will send a one-time code to your verified account email before allowing a password change.", email_value=user["email"], email_fixed=True, form_action=url_for("change_password"), error=error)


@app.route("/add-email", methods=["GET", "POST"])
@user_required
def add_email():
    user = get_user_by_id(session["user_id"])
    if not user:
        session.clear()
        return redirect(url_for("user_login"))
    if user["email"] and user["email_verified"]:
        return redirect(url_for("user_dashboard"))
    error = None
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            error = "Security validation failed. Please refresh and try again."
        else:
            email = request.form.get("email", "").strip().lower()
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                error = "Enter a valid email address."
            elif get_user_by_email(email):
                error = "This email address is already linked to another account."
            else:
                ok, message = _start_email_otp(email, "email_update", user_id=user["id"])
                if ok:
                    return redirect(url_for("verify_otp"))
                error = message
    return render_template("email_entry.html", title="Verify account email", description="Add your email address. We will verify it with a free Gmail email OTP before saving it to your account.", email_value="", email_fixed=False, form_action=url_for("add_email"), error=error)


@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    challenge_id = session.get("verified_email_otp_challenge_id")
    challenge = get_email_otp_challenge(challenge_id)
    if not challenge or not challenge["verified_at"] or challenge["consumed_at"] or challenge["purpose"] not in ("password_reset", "change_password") or not _challenge_is_active(challenge):
        session.pop("verified_email_otp_challenge_id", None)
        flash("Verify your email OTP before setting a new password.", "error")
        purpose = challenge["purpose"] if challenge else None
        return redirect(url_for("change_password") if purpose == "change_password" and session.get("user_id") else url_for("forgot_password"))
    if challenge["purpose"] == "change_password" and (not session.get("user_id") or int(challenge["user_id"] or 0) != int(session["user_id"])):
        return redirect(url_for("user_login"))

    error = None
    if request.method == "POST":
        if not validate_csrf_token(request.form.get("csrf_token")):
            error = "Security validation failed. Please refresh and try again."
        else:
            password = request.form.get("password", "")
            confirm = request.form.get("confirm_password", "")
            valid, message = validate_password_strength(password)
            if not valid:
                error = message
            elif password != confirm:
                error = "The new password and confirmation do not match."
            else:
                password_hash, salt = hash_password(password)
                if update_password_with_verified_otp(challenge_id, challenge["user_id"], password_hash, salt):
                    log_security_event("USER_PASSWORD_RESET", challenge["email"], request.remote_addr,
                                       "Password updated after email OTP verification")
                    session.pop("verified_email_otp_challenge_id", None)
                    session.pop("email_otp_challenge_id", None)
                    session.pop("email_otp_purpose", None)
                    if challenge["purpose"] == "change_password":
                        flash("Your password has been changed successfully.", "success")
                        return redirect(url_for("user_dashboard"))
                    session.clear()
                    flash("Your password has been reset. Sign in with your new password.", "success")
                    return redirect(url_for("user_login", password_reset="1"))
                error = "We could not update your password. Please try again."
    return render_template("reset_password.html", error=error)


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
    auto_complete_approved_requests()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM collection_requests
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (session["user_id"],))

    collection_requests = cursor.fetchall()
    connection.close()

    notifications = get_user_notifications(session["user_id"], limit=20)
    user_record = get_user_by_id(session["user_id"])
    if not user_record:
        session.clear()
        return redirect(url_for("user_login"))

    return render_template(
        "user_dashboard.html",
        user_name=session.get("user_name"),
        user=user_record,
        collection_requests=collection_requests,
        notifications=notifications,
        feedback_items=get_user_feedback(session["user_id"])
    )


@app.route("/feedback", methods=["POST"])
@user_required
def submit_feedback():
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400
    category = request.form.get("category", "Other").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()
    allowed_categories = {"Collection schedule", "Collection request", "Waste classification", "Website or login", "Other"}
    if category not in allowed_categories or not subject or not message or len(subject) > 100 or len(message) > 2000:
        flash("Please select a category and enter a subject and message (maximum 2,000 characters).", "error")
        return redirect(url_for("user_dashboard") + "#feedback")
    add_user_feedback(session["user_id"], category, subject, message)
    flash("Your feedback was sent to the administrator.", "success")
    return redirect(url_for("user_dashboard") + "#feedback")


@app.route("/user-profile", methods=["POST"])
@user_required
def update_user_profile():
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400

    user_id = session.get("user_id")
    user = get_user_by_id(user_id)
    if not user:
        session.clear()
        return redirect(url_for("user_login"))

    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()
    valid_phone, phone_error = is_valid_mobile_number(phone)

    error = None
    if not valid_phone:
        error = phone_error
    elif len(address) < 8 or len(address) > 250 or not any(ch.isalpha() for ch in address):
        error = "Please enter a valid complete address (8–250 characters)."
    elif not is_in_collector_area(address):
        error = "Service is currently restricted to Mosale Hosahalli (573212). Please include Mosale Hosahalli or 573212 in your address."
    elif (existing_user := get_user_by_phone(phone)) and existing_user["id"] != user_id:
        error = "This mobile number is already registered to another account."
    elif not app.config.get("TESTING"):
        address_ok, address_error = verify_address_in_mh_halli(address)
        if not address_ok:
            error = address_error

    if error:
        flash(error, "error")
        return redirect(url_for("user_dashboard", edit_profile="1"))

    if not update_user_contact_details(user_id, phone, address):
        flash("Could not update your details. Please check the phone number and try again.", "error")
        return redirect(url_for("user_dashboard", edit_profile="1"))

    log_security_event(
        "USER_CONTACT_UPDATED",
        user["username"],
        request.remote_addr,
        "Resident updated profile phone/address",
    )
    flash("Your phone number and address have been updated for future requests.", "success")
    return redirect(url_for("user_dashboard", profile_updated="1"))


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


# API: Free rule-based community waste assistant
@app.route("/api/chat", methods=["POST"])
def api_chat():
    raw_data = request.get_json(silent=True)
    if raw_data is not None and not isinstance(raw_data, dict):
        return jsonify({"reply": "Invalid request payload.", "status": "invalid"}), 400
    data = raw_data or {}
    raw_message = data.get("message", "")
    if not isinstance(raw_message, str):
        return jsonify({"reply": "Message must be text.", "status": "invalid"}), 400
    message = raw_message.strip()
    language = str(data.get("language", "en")).strip().lower()
    provider = "rule-based"
    raw_history = data.get("history", [])
    history = []
    if isinstance(raw_history, list):
        for turn in raw_history[-8:]:
            if not isinstance(turn, dict):
                continue
            role = turn.get("role")
            text = turn.get("text")
            if role in ("user", "assistant", "bot") and isinstance(text, str) and text.strip():
                history.append({"role": role, "text": text.strip()[:800]})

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

    result = process_ai_chat(message, provider=provider, lang=language, history=history, user_context=user_context)
    return jsonify(result), 200


# API: Unified built-in waste search and classification
@app.route("/api/search", methods=["GET"])
def api_search():
    item = request.args.get("q", request.args.get("item", "")).strip()
    lang = request.args.get("lang", "en").strip().lower() or "en"
    if not item:
        return jsonify({"found": False, "message": "Search query missing"}), 400
    if len(item) > 500:
        return jsonify({"found": False, "message": "Search query is too long"}), 400
    if lang not in ("en", "hi", "kn"):
        lang = "en"

    result = classify_waste_item(item, lang=lang)
    result["search_query"] = item
    result["ai_source"] = result.get("provider", "ecobot-professional")
    return jsonify(result)


# API: Real-Time Waste Classifier
@app.route("/api/classify", methods=["GET"])
def api_classify():
    item = request.args.get("item", "").strip()
    lang = request.args.get("lang", "en").strip().lower() or "en"
    if not item:
        return jsonify({"found": False, "message": "Item query missing"}), 400
    if len(item) > 500:
        return jsonify({"found": False, "message": "Item query is too long"}), 400
    if lang not in ("en", "hi", "kn"):
        lang = "en"

    result = classify_waste_item(item, lang=lang)
    return jsonify(result)


# API: Optional filename-assisted classifier (image pixels are not analysed)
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


@app.route("/api/offline-provision", methods=["POST"])
def api_offline_provision():
    """Create device-local offline credentials after a successful online login."""
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "message": "Online login required."}), 401

    payload = request.get_json(silent=True) or {}
    csrf_token = payload.get("csrf_token")
    if not validate_csrf_token(csrf_token):
        return jsonify({"success": False, "message": "Security validation failed."}), 403

    username = str(payload.get("username") or "").strip().lower()
    password = str(payload.get("password") or "")
    user = get_user_by_id(user_id)
    if not user or str(user["username"]).lower() != username:
        return jsonify({"success": False, "message": "Offline credentials do not match the signed-in resident."}), 403
    if not verify_password(user["password"], password, user["salt"]):
        return jsonify({"success": False, "message": "Invalid resident credentials."}), 403

    salt = os.urandom(16)
    offline_key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 150000, dklen=32)
    verifier = base64.b64encode(hashlib.sha256(offline_key).digest()).decode("ascii")

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests WHERE user_id = ? ORDER BY created_at DESC", (user_id,))
    collection_requests = [dict(row) for row in cursor.fetchall()]
    connection.close()

    snapshot = {
        "resident": {
            "id": user["id"], "name": user["name"], "username": user["username"],
            "phone": user["phone"], "address": user["address"]
        },
        "collection_requests": collection_requests,
        "notifications": get_user_notifications(user_id, limit=20)
    }

    expires_at = int((datetime.now() + timedelta(days=30)).timestamp() * 1000)
    return jsonify({
        "success": True,
        "username": user["username"],
        "user_id": str(user_id),
        "salt": base64.b64encode(salt).decode("ascii"),
        "verifier": verifier,
        "expires_at": expires_at,
        "snapshot": snapshot
    })


# API: Resident Notifications & Auto-Postpone Check
@app.route("/api/notifications", methods=["GET"])
def api_notifications():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"success": False, "authenticated": False, "notifications": [], "unread_count": 0}), 401

    postponed = auto_postpone_unapproved_requests(user_id=user_id)
    auto_complete_approved_requests()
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


# API: Live Registration Check (Username & Mobile Number)
@app.route("/api/register-check", methods=["GET"])
def api_register_check():
    username = str(request.args.get("username", "")).strip().lower()
    phone = str(request.args.get("phone", "")).strip()

    result = {}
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
# Browser administrator portal (/admin), served by the resident Flask app.
# Admin and resident authentication states are mutually exclusive in the session.
# =========================================================

def _get_admin_password_hash():
    try:
        with open(ADMIN_PASSWORD_OVERRIDE_FILE, "r", encoding="utf-8") as f:
            password_override = f.read().strip()
        if password_override:
            return password_override
    except OSError:
        pass
    if ADMIN_PASSWORD_HASH:
        return ADMIN_PASSWORD_HASH
    hash_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".admin_password.hash")
    if os.path.isfile(hash_file):
        with open(hash_file, "r", encoding="utf-8") as f:
            return f.read().strip()
    return ""


def _is_admin_authenticated():
    return (
        session.get("admin_authenticated") is True
        and session.get("admin_username") == ADMIN_USERNAME
    )


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not _is_admin_authenticated():
            if request.method != "GET":
                return jsonify({"success": False, "message": "Administrator authentication required."}), 403
            return redirect(url_for("portal_admin_login"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/portal-admin/login", methods=["GET", "POST"])
@app.route("/portal-admin/", methods=["GET", "POST"])
@app.route("/portal-admin", methods=["GET", "POST"])
@app.route("/admin/login", methods=["GET", "POST"])
@app.route("/admin/", methods=["GET", "POST"])
@app.route("/admin", methods=["GET", "POST"])
def portal_admin_login():
    if request.method == "GET" and _is_admin_authenticated():
        return redirect(url_for("portal_admin_dashboard"))

    error = None
    if request.method == "POST":
        csrf = request.form.get("csrf_token")
        if not validate_csrf_token(csrf):
            return render_template("admin_login.html", error="Session token expired. Please retry."), 400

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        client_ip = request.remote_addr or "unknown"
        is_locked, lockout_remaining = is_admin_ip_locked(client_ip)
        if is_locked:
            minutes = (lockout_remaining // 60) + 1
            error = f"Too many failed administrator login attempts. Please wait {minutes} minute(s)."
            log_security_event("PORTAL_ADMIN_LOCKOUT", username, request.remote_addr, f"{lockout_remaining}s remaining")
            return render_template("admin_login.html", error=error), 429

        pwd_hash = _get_admin_password_hash()
        if username == ADMIN_USERNAME and pwd_hash and verify_password(pwd_hash, password):
            reset_admin_login_failures(client_ip)
            session.clear()
            session["admin_authenticated"] = True
            session["admin_username"] = ADMIN_USERNAME
            session.permanent = True
            generate_csrf_token()
            log_security_event("PORTAL_ADMIN_LOGIN_SUCCESS", ADMIN_USERNAME, request.remote_addr, "Admin logged in via /admin")
            return redirect(url_for("portal_admin_dashboard"))

        record_admin_login_failure(
            client_ip,
            max_attempts=MAX_LOGIN_ATTEMPTS,
            lockout_minutes=max(1, LOCKOUT_DURATION_SECONDS // 60),
        )
        log_security_event("PORTAL_ADMIN_LOGIN_FAILURE", username or "unknown", request.remote_addr, "Invalid portal admin credentials")
        error = "Invalid administrator username or password."
        return render_template("admin_login.html", error=error), 401

    return render_template("admin_login.html", error=error)


@app.route("/portal-admin/dashboard", methods=["GET"])
@app.route("/admin/dashboard", methods=["GET"])
@admin_required
def portal_admin_dashboard():
    auto_postpone_unapproved_requests()
    auto_complete_approved_requests()
    today = date.today().isoformat()
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE collection_requests
        SET status = 'Completed',
            completed_at = CURRENT_TIMESTAMP,
            updated_at = CURRENT_TIMESTAMP
        WHERE status = 'Approved'
          AND collection_date < ?
    """, (today,))
    connection.commit()

    cursor.execute("""
        UPDATE collection_requests
        SET completed_at = CURRENT_TIMESTAMP
        WHERE status = 'Completed'
          AND completed_at IS NULL
    """)
    connection.commit()
    connection.close()

    cleanup_old_completed_requests(days=30)

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests ORDER BY created_at DESC")
    requests_list = [dict(row) for row in cursor.fetchall()]
    cursor.execute("SELECT * FROM security_logs WHERE event_type LIKE '%ADMIN%' ORDER BY created_at DESC LIMIT 10")
    security_logs = [dict(row) for row in cursor.fetchall()]
    connection.close()
    feedback_list = get_all_feedback()

    analytics = get_admin_analytics()
    pending_count = sum(1 for r in requests_list if r["status"] == "Pending")
    approved_count = sum(1 for r in requests_list if r["status"] == "Approved")
    completed_count = sum(1 for r in requests_list if r["status"] == "Completed")

    return render_template(
        "admin_dashboard.html",
        admin_user=session.get("admin_username", ADMIN_USERNAME),
        requests=requests_list,
        pending_count=pending_count,
        approved_count=approved_count,
        completed_count=completed_count,
        analytics=analytics,
        security_logs=security_logs,
        feedback_list=feedback_list,
        today=today,
    )


@app.route("/admin/feedback/<int:feedback_id>/view", methods=["POST"])
@admin_required
def admin_view_feedback(feedback_id):
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400
    row, newly_viewed = mark_feedback_viewed(feedback_id)
    if not row:
        flash("Feedback item was not found.", "error")
        return redirect(url_for("portal_admin_dashboard") + "#feedback")
    # Notify the resident only once, on the first view action.
    if newly_viewed:
        create_user_notification(row["user_id"], None, "feedback_viewed", "The administrator viewed your feedback",
                                 f"The administrator has viewed your feedback #{feedback_id}: {row['subject']}")
    flash("Feedback marked as viewed.", "success")
    return redirect(url_for("portal_admin_dashboard") + "#feedback")


@app.route("/admin/feedback/<int:feedback_id>/respond", methods=["POST"])
@admin_required
def admin_respond_to_feedback(feedback_id):
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400
    response_text = request.form.get("admin_response", "").strip()
    if not response_text or len(response_text) > 2000:
        flash("Enter a response of up to 2,000 characters.", "error")
        return redirect(url_for("portal_admin_dashboard") + "#feedback")
    row = save_feedback_response(feedback_id, response_text)
    if not row:
        flash("Feedback item was not found.", "error")
    else:
        _, newly_viewed = mark_feedback_viewed(feedback_id)
        if newly_viewed:
            create_user_notification(row["user_id"], None, "feedback_viewed", "The administrator viewed your feedback",
                                     f"The administrator has viewed your feedback #{feedback_id}: {row['subject']}")
        create_user_notification(row["user_id"], None, "feedback_response", "The administrator responded to your feedback",
                                 f"Feedback #{feedback_id}: {response_text}")
        flash("Your response was sent to the user.", "success")
    return redirect(url_for("portal_admin_dashboard") + "#feedback")


@app.route("/portal-admin/logout", methods=["POST"])
@app.route("/admin/logout", methods=["POST"])
def portal_admin_logout():
    if _is_admin_authenticated():
        if not validate_csrf_token(request.form.get("csrf_token")):
            return "Security validation failed. Please refresh.", 400
        log_security_event("PORTAL_ADMIN_LOGOUT", session.get("admin_username", ADMIN_USERNAME), request.remote_addr, "Admin signed out")
    session.clear()
    return redirect(url_for("portal_admin_login"))


@app.route("/portal-admin/change-password", methods=["POST"])
@app.route("/admin/change-password", methods=["POST"])
@admin_required
def portal_admin_change_password():
    global ADMIN_PASSWORD_HASH

    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400

    current_password = request.form.get("current_password", "")
    new_password = request.form.get("new_password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not verify_password(_get_admin_password_hash(), current_password):
        flash("Current password is incorrect.", "error")
        log_security_event("PORTAL_ADMIN_PASSWORD_CHANGE_FAILURE", ADMIN_USERNAME, request.remote_addr, "Incorrect current password")
        return redirect(url_for("portal_admin_dashboard"))

    if len(new_password) < 12:
        flash("New password must contain at least 12 characters.", "error")
        return redirect(url_for("portal_admin_dashboard"))

    valid_password, password_error = validate_password_strength(new_password)
    if not valid_password:
        flash(password_error, "error")
        return redirect(url_for("portal_admin_dashboard"))

    if new_password != confirm_password:
        flash("New password and confirmation do not match.", "error")
        return redirect(url_for("portal_admin_dashboard"))

    new_hash = generate_password_hash(new_password)
    override_directory = os.path.dirname(ADMIN_PASSWORD_OVERRIDE_FILE)
    temp_path = None
    try:
        file_descriptor, temp_path = tempfile.mkstemp(prefix=".admin-password-", dir=override_directory)
        with os.fdopen(file_descriptor, "w", encoding="utf-8") as password_file:
            password_file.write(new_hash)
            password_file.flush()
            os.fsync(password_file.fileno())
        try:
            os.chmod(temp_path, 0o600)
        except OSError:
            pass
        os.replace(temp_path, ADMIN_PASSWORD_OVERRIDE_FILE)
    except OSError:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        flash("Could not save the new password. Please try again or contact the system administrator.", "error")
        log_security_event("PORTAL_ADMIN_PASSWORD_CHANGE_FAILURE", ADMIN_USERNAME, request.remote_addr, "Unable to persist password hash")
        return redirect(url_for("portal_admin_dashboard"))

    ADMIN_PASSWORD_HASH = new_hash
    os.environ["ADMIN_PASSWORD_HASH"] = new_hash
    session.pop("csrf_token", None)
    generate_csrf_token()
    log_security_event("PORTAL_ADMIN_PASSWORD_CHANGED", ADMIN_USERNAME, request.remote_addr, "Administrator password changed via browser portal")
    flash("Administrator password changed successfully.", "success")
    return redirect(url_for("portal_admin_dashboard"))


@app.route("/portal-admin/bulk-postpone-preview", methods=["GET"])
@admin_required
def portal_admin_bulk_postpone_preview():
    target_date = request.args.get("date", "").strip()
    items, error = get_bulk_postpone_preview(target_date)
    if error:
        return jsonify({"ok": False, "error": error, "count": 0, "items": []}), 400
    return jsonify({"ok": True, "count": len(items), "items": items})


@app.route("/portal-admin/bulk-postpone", methods=["POST"])
@admin_required
def portal_admin_bulk_postpone():
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400
    target_date = request.form.get("target_date", "").strip()
    reason = request.form.get("reason", "").strip()
    if len(reason) > 250:
        flash("Postponement reason must be 250 characters or fewer.", "warning")
        return redirect(url_for("portal_admin_dashboard"))
    admin_user = session.get("admin_username", ADMIN_USERNAME)
    result, error = bulk_postpone_requests(target_date, reason=reason, admin_username=admin_user)
    if error:
        flash(error, "warning")
        return redirect(url_for("portal_admin_dashboard"))
    flash(f"Bulk postponed {result['count']} request(s) from {target_date} to each waste type's next valid collection day.", "success")
    return redirect(url_for("portal_admin_dashboard"))


@app.route("/portal-admin/postpone-request/<int:request_id>", methods=["POST"])
@app.route("/admin/postpone-request/<int:request_id>", methods=["POST"])
@admin_required
def portal_admin_postpone_request(request_id):
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400

    new_date = request.form.get("new_date", "").strip()
    scheduled_time = request.form.get("scheduled_time", "").strip()
    reason = request.form.get("reason", "").strip()
    if not new_date:
        flash("Choose a new collection date.", "error")
        return redirect(url_for("portal_admin_dashboard"))
    if len(scheduled_time) > 80 or len(reason) > 250:
        flash("Time must be 80 characters or fewer and the reason 250 characters or fewer.", "error")
        return redirect(url_for("portal_admin_dashboard"))

    result, error = postpone_collection_request(
        request_id,
        new_date=new_date,
        scheduled_time=scheduled_time,
        reason=reason,
    )
    if error:
        flash(error, "error")
        return redirect(url_for("portal_admin_dashboard"))

    log_security_event(
        "PORTAL_ADMIN_POSTPONE_REQUEST",
        ADMIN_USERNAME,
        request.remote_addr,
        f"Postponed #{request_id} from {result['previous_date']} to {result['collection_date']} ({result['scheduled_time']})",
    )
    flash(f"Request #{request_id} postponed to {result['collection_date']}. Resident notification sent.", "success")
    return redirect(url_for("portal_admin_dashboard"))


@app.route("/portal-admin/export-csv", methods=["GET"])
@app.route("/admin/export-csv", methods=["GET"])
@admin_required
def portal_admin_export_csv():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT id, name, phone, address, waste_type, collection_date, scheduled_time,
               previous_date, postponed_reason, instructions, status, sync_source,
               created_at, completed_at, latitude, longitude, location_accuracy,
               formatted_address, location_label, location_source, maps_url
        FROM collection_requests
        ORDER BY created_at DESC
    """)
    rows = cursor.fetchall()
    connection.close()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "Request ID", "Resident Name", "Phone", "Address", "Waste Stream",
        "Collection Date", "Scheduled Time", "Previous Date", "Postponed Reason",
        "Instructions", "Status", "Sync Source", "Created At", "Completed At",
        "Latitude", "Longitude", "GPS Accuracy (m)", "Formatted Address",
        "Location Label", "Location Source", "Google Maps URL"
    ])
    for row in rows:
        writer.writerow([
            row["id"], row["name"], row["phone"], row["address"], row["waste_type"],
            row["collection_date"], row["scheduled_time"] or get_default_scheduled_time(row["waste_type"]),
            row["previous_date"] or "N/A", row["postponed_reason"] or "N/A",
            row["instructions"] or "None", row["status"],
            row["sync_source"] or "direct", row["created_at"], row["completed_at"] or "Pending",
            row["latitude"], row["longitude"],
            row["location_accuracy"] if row["location_accuracy"] is not None else "N/A",
            row["formatted_address"] or "N/A",
            row["location_label"] or "N/A", row["location_source"] or "N/A", row["maps_url"] or "N/A"
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment; filename=community_waste_requests_{date.today().isoformat()}.csv"}
    )


@app.route("/update-status/<int:request_id>", methods=["POST"])
@admin_required
def portal_admin_update_status(request_id):
    csrf = request.form.get("csrf_token")
    if not validate_csrf_token(csrf):
        return "Security validation failed. Please refresh.", 400

    status_val = request.form.get("status", "Approved").strip()
    if status_val == "Approved":
        scheduled_time = request.form.get("scheduled_time", "").strip()
        result = approve_collection_request(request_id, scheduled_time=scheduled_time)
        if not result:
            flash("Request could not be approved. It may already be processed.", "error")
            return redirect(url_for("portal_admin_dashboard"))
        log_security_event(
            "PORTAL_ADMIN_APPROVE_REQUEST", ADMIN_USERNAME, request.remote_addr,
            f"Approved request #{request_id} for {result['collection_date']} ({result['scheduled_time']})"
        )
        flash(f"Request #{request_id} approved for {result['collection_date']} at {result['scheduled_time']}. Resident notification sent.", "success")
    return redirect(url_for("portal_admin_dashboard"))


@app.route("/portal-admin/update-time/<int:request_id>", methods=["POST"])
@app.route("/admin/update-time/<int:request_id>", methods=["POST"])
@admin_required
def portal_admin_update_time(request_id):
    if not validate_csrf_token(request.form.get("csrf_token")):
        return "Security validation failed. Please refresh.", 400

    scheduled_time = request.form.get("scheduled_time", "").strip()
    if len(scheduled_time) > 80:
        flash("Scheduling time must be 80 characters or fewer.", "error")
        return redirect(url_for("portal_admin_dashboard"))

    result, error = update_collection_schedule_time(request_id, scheduled_time)
    if error:
        flash(error, "error")
        return redirect(url_for("portal_admin_dashboard"))

    log_security_event(
        "PORTAL_ADMIN_UPDATE_TIME", ADMIN_USERNAME, request.remote_addr,
        f"Updated pickup time for #{request_id} to {result['scheduled_time']}"
    )
    flash(f"Pickup time for request #{request_id} updated. Resident notification sent.", "success")
    return redirect(url_for("portal_admin_dashboard"))


@app.route("/admin-login", methods=["GET", "POST"])
@app.route("/admin-dashboard", methods=["GET", "POST"])
@app.route("/admin-logout", methods=["GET", "POST"])
def admin_browser_blocked(subpath=None):
    log_security_event(
        "ADMIN_BROWSER_ACCESS_BLOCKED",
        "Anonymous",
        request.remote_addr,
        f"Blocked browser attempt to access legacy admin path: {request.path}"
    )
    return render_template("admin_blocked.html"), 403


@app.after_request
def add_security_headers(response):
    # OTP and account pages contain session-specific data; prevent browser/proxy caching.
    if request.path in {
        "/user-login", "/register", "/user-dashboard", "/verify-otp",
        "/forgot-password", "/reset-password", "/change-password", "/add-email"
    } or request.path.startswith(("/admin", "/portal-admin")):
        response.headers["Cache-Control"] = "no-store, private, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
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