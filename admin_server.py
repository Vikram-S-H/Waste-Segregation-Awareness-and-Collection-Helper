import csv
import io
import os
from datetime import date
from flask import Flask, request, jsonify, session, Response
from config import ADMIN_SESSION_SECRET, ADMIN_USERNAME, ADMIN_PASSWORD_HASH, ADMIN_PASSWORD_OVERRIDE_FILE
from database import (
    get_connection,
    get_admin_analytics,
    log_security_event,
    auto_postpone_unapproved_requests,
    approve_collection_request,
    postpone_collection_request,
    update_collection_schedule_time,
    get_next_valid_collection_date,
    get_default_scheduled_time,
    cleanup_old_completed_requests,
    collector_area_sql_clause,
    is_in_collector_area,
    COLLECTOR_AREA_NAME
)
from security import verify_password
from werkzeug.security import generate_password_hash
import hmac

# Dedicated desktop admin server API bound strictly to loopback
admin_app = Flask(__name__)
admin_app.secret_key = ADMIN_SESSION_SECRET
admin_app.config["SESSION_COOKIE_NAME"] = "waste_admin_desktop_session"

VSCODE_CLIENT_TOKEN = os.environ.get("ADMIN_DESKTOP_CLIENT_TOKEN", "")

def admin_required():
    return session.get("admin_logged_in") is True

@admin_app.before_request
def enforce_vscode_desktop_client():
    """
    Blocks direct web browser navigation.
    Only requests bearing the internal VS Code desktop token are permitted.
    """
    client_token = request.headers.get("X-Admin-Client-Token", "")
    expected_token = os.environ.get("ADMIN_DESKTOP_CLIENT_TOKEN", VSCODE_CLIENT_TOKEN)
    if not expected_token or not hmac.compare_digest(client_token, expected_token):
        log_security_event(
            "DESKTOP_SERVER_BROWSER_BLOCKED",
            "Anonymous",
            request.remote_addr,
            f"Blocked unauthenticated direct access: {request.path}"
        )
        return jsonify({
            "success": False,
            "error": "Browser Direct Access Prohibited",
            "message": "The administrator portal does not open in standard web browsers. Please launch the Administrator Console directly from VS Code using 'python admin_desktop.py'."
        }), 403

@admin_app.route("/")
def index():
    return jsonify({
        "status": "secure_admin_api_active",
        "access_mode": "vscode_desktop_console_only"
    })

@admin_app.route("/admin-login", methods=["POST"])
def admin_login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"success": False, "message": "Invalid request payload"}), 400

    username = data.get("username", "")
    password = data.get("password", "")
    if not isinstance(username, str) or not isinstance(password, str):
        return jsonify({"success": False, "message": "Invalid credentials format"}), 400

    # Strict single administrator check
    if username == ADMIN_USERNAME and verify_password(ADMIN_PASSWORD_HASH, password):
        session.clear()
        session["admin_logged_in"] = True
        log_security_event("VSCODE_ADMIN_LOGIN_SUCCESS", ADMIN_USERNAME, request.remote_addr, "Admin authenticated via VS Code Desktop Console")
        return jsonify({
            "success": True,
            "message": "Administrator authenticated successfully via VS Code Console"
        })

    log_security_event("VSCODE_ADMIN_LOGIN_FAILURE", username, request.remote_addr, "Failed desktop admin login attempt")
    return jsonify({
        "success": False,
        "message": "Invalid administrator username or password"
    }), 401

@admin_app.route("/admin-logout", methods=["POST"])
def admin_logout():
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401
    session.clear()
    return jsonify({"success": True, "message": "Admin logged out successfully"})

@admin_app.route("/admin-requests", methods=["GET"])
def admin_requests():
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    auto_postponed = auto_postpone_unapproved_requests()
    today = date.today().isoformat()
    connection = get_connection()
    cursor = connection.cursor()

    # Automatically complete overdue approved requests
    area_where, area_params = collector_area_sql_clause()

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
    deleted_old = cleanup_old_completed_requests(days=30)

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM collection_requests ORDER BY created_at DESC")
    requests_list = []
    for row in cursor.fetchall():
        item = dict(row)
        if not item.get("scheduled_time"):
            item["scheduled_time"] = get_default_scheduled_time(item["waste_type"])
        item["suggested_next_date"] = get_next_valid_collection_date(
            item["waste_type"],
            after_date=max(item["collection_date"], today)
        )
        requests_list.append(item)
    connection.close()

    return jsonify({
        "success": True,
        "auto_postponed_count": len(auto_postponed),
        "cleaned_completed_count": deleted_old,
        "requests": requests_list
    })

@admin_app.route("/admin-analytics", methods=["GET"])
def admin_analytics():
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    stats = get_admin_analytics()
    return jsonify({
        "success": True,
        "pilot_area": COLLECTOR_AREA_NAME,
        "area_status": "Collector coverage is expanding soon",
        "analytics": stats
    })

@admin_app.route("/admin-export-csv", methods=["GET"])
def admin_export_csv():
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    connection = get_connection()
    cursor = connection.cursor()

    # Scope CSV export query to Mosalehosahalli requests.
    area_where, area_params = collector_area_sql_clause()
    cursor.execute(f"""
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

    return jsonify({
        "success": True,
        "csv_content": output.getvalue(),
        "filename": f"community_waste_requests_{date.today().isoformat()}.csv"
    })

@admin_app.route("/update-request/<int:request_id>", methods=["POST"])
def approve_request(request_id):
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    payload = request.get_json(silent=True) or {}
    scheduled_time = payload.get("scheduled_time")
    result = approve_collection_request(request_id, scheduled_time=scheduled_time)

    if not result:
        return jsonify({"success": False, "message": "Request not found or already processed"}), 404

    log_security_event(
        "ADMIN_APPROVE_REQUEST",
        ADMIN_USERNAME,
        request.remote_addr,
        f"Approved #{request_id} for {result['collection_date']} ({result['scheduled_time']})"
    )
    return jsonify({
        "success": True,
        "message": f"Request approved for {result['collection_date']} ({result['scheduled_time']}). Resident notified!",
        "request": result
    })


@admin_app.route("/postpone-request/<int:request_id>", methods=["POST"])
def postpone_request(request_id):
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    payload = request.get_json(silent=True) or {}
    result, err = postpone_collection_request(
        request_id,
        new_date=payload.get("new_date"),
        scheduled_time=payload.get("scheduled_time"),
        reason=payload.get("reason", "")
    )
    if err:
        status_code = 404 if "not found" in err.lower() else 400
        return jsonify({"success": False, "message": err}), status_code

    log_security_event(
        "ADMIN_POSTPONE_REQUEST",
        ADMIN_USERNAME,
        request.remote_addr,
        f"Postponed #{request_id} from {result['previous_date']} to {result['collection_date']} ({result['scheduled_time']})"
    )
    return jsonify({
        "success": True,
        "message": f"Request postponed to {result['collection_date']} ({result['scheduled_time']}). Resident notified!",
        "request": result
    })


@admin_app.route("/update-schedule-time/<int:request_id>", methods=["POST"])
def update_schedule_time_route(request_id):
    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    payload = request.get_json(silent=True) or {}
    result, err = update_collection_schedule_time(request_id, payload.get("scheduled_time"))
    if err:
        status_code = 404 if "not found" in err.lower() else 400
        return jsonify({"success": False, "message": err}), status_code

    log_security_event(
        "ADMIN_UPDATE_TIME",
        ADMIN_USERNAME,
        request.remote_addr,
        f"Updated pickup time for #{request_id} to {result['scheduled_time']}"
    )
    return jsonify({
        "success": True,
        "message": f"Pickup scheduling time updated to {result['scheduled_time']}. Resident notified!",
        "request": result
    })

@admin_app.route("/admin-change-password", methods=["POST"])
def admin_change_password():
    global ADMIN_PASSWORD_HASH

    if not admin_required():
        return jsonify({"success": False, "message": "Admin login required"}), 401

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"success": False, "message": "Invalid password payload"}), 400

    current_password = data.get("current_password", "")
    new_password = data.get("new_password", "")

    if not isinstance(current_password, str) or not isinstance(new_password, str):
        return jsonify({"success": False, "message": "Invalid password format"}), 400
    if not verify_password(ADMIN_PASSWORD_HASH, current_password):
        log_security_event("VSCODE_ADMIN_PASSWORD_CHANGE_FAILURE", ADMIN_USERNAME, request.remote_addr, "Incorrect current password")
        return jsonify({"success": False, "message": "Current password is incorrect"}), 403
    if len(new_password) < 12:
        return jsonify({"success": False, "message": "New password must contain at least 12 characters"}), 400

    new_hash = generate_password_hash(new_password)
    hash_file = ADMIN_PASSWORD_OVERRIDE_FILE
    with open(hash_file, "w", encoding="utf-8") as password_file:
        password_file.write(new_hash)

    ADMIN_PASSWORD_HASH = new_hash
    os.environ["ADMIN_PASSWORD_HASH"] = new_hash
    log_security_event("VSCODE_ADMIN_PASSWORD_CHANGED", ADMIN_USERNAME, request.remote_addr, "Administrator password changed securely")

    return jsonify({"success": True, "message": "Administrator password changed successfully"})

if __name__ == "__main__":
    admin_app.run(host="127.0.0.1", port=5001, debug=False)
