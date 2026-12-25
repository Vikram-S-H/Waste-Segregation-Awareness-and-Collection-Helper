import unittest
import json
import os
from datetime import date, timedelta
from werkzeug.security import generate_password_hash

os.environ.setdefault("ADMIN_USERNAME", "admin")
os.environ.setdefault("ADMIN_PASSWORD_HASH", generate_password_hash("Admin@123"))
os.environ.setdefault("SECRET_KEY", "test-only-secret-key-not-for-production")
os.environ.setdefault("ADMIN_SESSION_SECRET", "test-only-admin-secret-not-for-production")
os.environ.setdefault("ADMIN_DESKTOP_CLIENT_TOKEN", "WasteHelper-VSCode-Admin-Console-Secured-2026")

import tempfile
import atexit
import database as _db_module

_TEST_TMP_DB = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
_TEST_TMP_DB.close()
_ORIG_DB_PATH = _db_module.DATABASE_PATH
_db_module.DATABASE_PATH = _TEST_TMP_DB.name


def _cleanup_test_db():
    _db_module.DATABASE_PATH = _ORIG_DB_PATH
    try:
        os.unlink(_TEST_TMP_DB.name)
    except OSError:
        pass


atexit.register(_cleanup_test_db)

import app as app_module
from app import app
from config import ADMIN_USERNAME, ADMIN_PASSWORD_HASH
from security import hash_password, verify_password, generate_csrf_token, validate_csrf_token, validate_username, validate_password_strength
from ai_service import process_ai_chat
from database import (
    get_connection,
    register_user,
    get_user_by_username,
    get_user_by_email,
    batch_sync_requests,
    record_login_failure,
    reset_login_failures,
    is_account_locked,
    reset_admin_login_failures,
    get_admin_analytics,
    save_request,
    cancel_user_request,
    is_in_collector_area,
)

class WasteHelperTestSuite(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = self.app.test_client()
        self.app.config["TESTING"] = True

    def test_01_security_hashing_and_admin_auth(self):
        # Verify 4-step dynamic salt and PBKDF2
        raw_pw = "SecureTestPass123"
        pwd_hash, salt = hash_password(raw_pw)
        self.assertTrue(pwd_hash.startswith("pbkdf2_sha256$100000$"))
        self.assertTrue(verify_password(pwd_hash, raw_pw, salt))
        self.assertFalse(verify_password(pwd_hash, "WrongPass", salt))

        # Verify existing admin password backward compatibility
        self.assertTrue(verify_password(ADMIN_PASSWORD_HASH, "Admin@123"))

    def test_02_public_pages_and_pwa_assets(self):
        # Home
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Waste Segregation", res.data)
        self.assertNotIn(b"Registered Residents", res.data)
        self.assertNotIn(b"Estimated Waste Diverted", res.data)
        self.assertNotIn(b"Live Platform Telemetry", res.data)
        self.assertNotIn(b"Service Coverage", res.data)

        # Manifest
        res = self.client.get("/manifest.json")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.mimetype, "application/manifest+json")

        # Service Worker
        res = self.client.get("/sw.js")
        self.assertEqual(res.status_code, 200)

        # Awareness, Classification, Schedules
        for path in ["/awareness", "/classification", "/schedules", "/user-login", "/register"]:
            res = self.client.get(path)
            self.assertEqual(res.status_code, 200)

    def test_02_resident_navigation_logged_out_in_and_logout(self):
        home = self.client.get("/")
        self.assertIn(b'href="/register"', home.data)
        self.assertIn(b'href="/user-login"', home.data)
        self.assertNotIn(b'href="/user-dashboard"', home.data)

        import time
        uname = f"nav_user_{int(time.time() * 1000)}"
        pwd_hash, salt = hash_password("TestPass@123")
        register_user("Navigation Tester", "9876501234", "Mosale Hosahalli 573212", uname, pwd_hash, salt)
        with self.client.session_transaction() as sess:
            sess["user_id"] = get_user_by_username(uname)["id"]
            sess["user_name"] = "Navigation Tester"

        logged_in = self.client.get("/")
        self.assertIn(b'href="/user-dashboard"', logged_in.data)
        self.assertNotIn(b'href="/register"', logged_in.data)
        dashboard = self.client.get("/user-dashboard")
        self.assertEqual(dashboard.status_code, 200)

        logout = self.client.get("/user-logout", follow_redirects=True)
        self.assertEqual(logout.status_code, 200)
        self.assertIn(b'href="/register"', logout.data)
        self.assertIn(b'href="/user-login"', logout.data)

    def test_03_ai_service_multi_language(self):
        import ai_service
        res_en = process_ai_chat("Where do I throw used batteries?", lang="en")
        res_hi = process_ai_chat("गीला कचरा कब लिया जाता है?", lang="hi")
        res_kn = process_ai_chat("ಹಸಿ ಕಸದ ವೇಳಾಪಟ್ಟಿ ಏನು?", lang="kn")
        self.assertEqual(res_en["provider"], "rule-based")
        self.assertIn("Hazardous", res_en["reply"])
        self.assertIn("गीला कचरा", res_hi["reply"])
        self.assertIn("ಹಸಿ ಕಸ", res_kn["reply"])
        api_res = self.client.post("/api/chat", json={"message": "When is wet waste collected?", "language": "en"})
        self.assertEqual(api_res.status_code, 200)
        self.assertEqual(api_res.get_json()["provider"], "rule-based")
        self.assertIn("Monday, Wednesday and Friday", api_res.get_json()["reply"])

    def test_04_offline_sync_api(self):
        import time
        uname = f"sync_user_{int(time.time() * 1000)}"
        pwd_hash, salt = hash_password("TestPass@123")
        register_user("Sync Resident", "9845012345", "Mosalehosahalli, Hassan", uname, pwd_hash, salt)
        user_row = get_user_by_username(uname)

        with self.client.session_transaction() as sess:
            sess["user_id"] = user_row["id"]
            sess["user_name"] = "Sync Resident"
            sess["csrf_token"] = "test-csrf-token"

        future_date_obj = date.today() + timedelta(days=1)
        while future_date_obj.weekday() not in (0, 2, 4):
            future_date_obj += timedelta(days=1)
        future_date = future_date_obj.isoformat()

        unique_uuid = f"test_uuid_{int(time.time() * 1000)}"
        sample_buffered_requests = [{
            "client_uuid": unique_uuid,
            "waste_type": "Wet Waste",
            "collection_date": future_date,
            "instructions": "Test offline buffered request"
        }]

        sync_res = self.client.post("/api/sync-requests", json={
            "requests": sample_buffered_requests,
            "csrf_token": "test-csrf-token"
        })
        self.assertEqual(sync_res.status_code, 200)
        data = sync_res.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(len(data["synced"]), 1)

    def test_05_admin_portal_strict_isolation(self):
        # 1. Hidden /portal-admin opens login page (200), unauthenticated dashboard redirects (302),
        # and legacy /admin-login remains blocked (HTTP 403)
        res_login = self.client.get("/portal-admin/login")
        self.assertEqual(res_login.status_code, 200)
        self.assertIn(b"Administrator Portal", res_login.data)

        res_dash = self.client.get("/portal-admin/dashboard", follow_redirects=False)
        self.assertEqual(res_dash.status_code, 302)

        res_legacy = self.client.get("/admin-login")
        self.assertEqual(res_legacy.status_code, 403)

        # 2. Test dedicated admin_server API for VS Code Desktop Console
        import admin_server
        admin_client = admin_server.admin_app.test_client()

        # Unauthenticated browser request without token is rejected
        blocked_res = admin_client.get("/")
        self.assertEqual(blocked_res.status_code, 403)

        # Authorized request with VS Code desktop token succeeds
        headers = {"X-Admin-Client-Token": os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"]}
        auth_res = admin_client.post("/admin-login", headers=headers, json={
            "username": ADMIN_USERNAME,
            "password": "Admin@123"
        })
        self.assertEqual(auth_res.status_code, 200)
        self.assertTrue(auth_res.get_json()["success"])

    def test_06_brute_force_lockout_tracker(self):
        import time
        test_user = f"lockout_user_{int(time.time() * 1000)}"
        pwd_hash, salt = hash_password("TestPass@123")
        register_user("Lockout Tester", "9999999999", "Test Town", test_user, pwd_hash, salt)

        # Trigger 5 failures
        for _ in range(5):
            record_login_failure(test_user, max_attempts=5, lockout_minutes=5)

        locked, remaining = is_account_locked(test_user)
        self.assertTrue(locked)
        self.assertGreater(remaining, 0)

        # Reset lockout
        reset_login_failures(test_user)
        locked_after, _ = is_account_locked(test_user)
        self.assertFalse(locked_after)

    def test_07_request_cancellation(self):
        # Test request cancellation
        future_date = (date.today() + timedelta(days=5)).isoformat()
        req_id = save_request(1, "pk", "0000000000", "hassan", "Wet Waste", future_date, "To be canceled")
        deleted = cancel_user_request(req_id, 1)
        self.assertTrue(deleted)

    def test_08_admin_csv_export_and_analytics(self):
        from database import get_admin_analytics
        analytics = get_admin_analytics()
        self.assertIn("wet_pct", analytics)
        self.assertIn("total_residents", analytics)
        self.assertNotIn("estimated_landfill_diverted_kg", analytics)

        # Test CSV Export via admin_server
        import admin_server
        admin_client = admin_server.admin_app.test_client()
        headers = {"X-Admin-Client-Token": os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"]}

        with admin_client.session_transaction() as sess:
            sess["admin_logged_in"] = True

        csv_res = admin_client.get("/admin-export-csv", headers=headers)
        self.assertEqual(csv_res.status_code, 200)
        data = csv_res.get_json()
        self.assertTrue(data["success"])
        self.assertIn("Request ID,Resident Name", data["csv_content"])

        # Test location data in CSV export
        loc_res = admin_client.get("/admin-export-csv?include_locations=true", headers=headers)
        self.assertEqual(loc_res.status_code, 200)
        loc_data = loc_res.get_json()
        self.assertTrue(loc_data["success"])
        self.assertIn("Latitude,Longitude", loc_data["csv_content"])

    def test_09_strong_ai_all_inputs(self):
        import ai_service
        for query in ["computer", "What type of waste is a computer?", "When should I dispose an old laptop?", "is computer wet or dry waste?", "computr", "labtop", "laptopcharger", "batery"]:
            result = ai_service.classify_waste_item(query, lang="en")
            self.assertEqual(result["category_key"], "hazardous", f"Failed on query: {query}")
            self.assertEqual(result["provider"], "rule-based")
        self.assertEqual(ai_service.classify_waste_item("greasy cardboard box")["category_key"], "non_recyclable")
        self.assertEqual(ai_service.classify_waste_item("dry leaves")["category_key"], "wet")
        self.assertEqual(ai_service.classify_waste_item("old shoes and clothes")["category_key"], "dry")
        self.assertEqual(ai_service.classify_waste_item("broken glass")["category_key"], "non_recyclable")
        self.assertEqual(ai_service.classify_waste_item("used cooking oil")["category_key"], "non_recyclable")
        unknown = ai_service.classify_waste_item("fiberglass surfboard", lang="en")
        self.assertFalse(unknown["found"])
        self.assertIn("made of", unknown["instructions"])
        self.assertIn("खतरनाक कचरा", ai_service.classify_waste_item("कंप्यूटर", lang="hi")["category"])
        self.assertIn("ಅಪಾಯಕಾರಿ ಕಸ", ai_service.classify_waste_item("ಕಂಪ್ಯೂಟರ್", lang="kn")["category"])
        chat_res = self.client.post("/api/chat", json={"message": "computer", "language": "en"})
        self.assertEqual(chat_res.status_code, 200)
        self.assertIn("Hazardous", chat_res.get_json()["reply"])
        cls_comp = self.client.get("/api/classify?item=computer")
        self.assertEqual(cls_comp.status_code, 200)
        self.assertTrue(cls_comp.get_json()["found"])
        self.assertIn("Hazardous", cls_comp.get_json()["category"])
        self.assertEqual(cls_comp.get_json()["badge_class"], "cat-haz")
        cls_wet = self.client.get("/api/classify?item=banana%20peel")
        self.assertEqual(cls_wet.status_code, 200)
        self.assertEqual(cls_wet.get_json()["badge_class"], "cat-wet")
        cls_novel = self.client.get("/api/classify?item=fiberglass%20surfboard")
        self.assertEqual(cls_novel.status_code, 200)
        self.assertFalse(cls_novel.get_json()["found"])

    def test_10_request_location_ui_and_api_limits(self):
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1

        res = self.client.get("/request")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data.count(b'id="location-picker-root"'), 1)
        self.assertIn(b'id="latitude"', res.data)
        self.assertIn(b'id="longitude"', res.data)
        self.assertIn(b'id="instructions"', res.data)
        self.assertIn(b'id="collectionForm"', res.data)

        too_long = "x" * 1001
        chat_res = self.client.post("/api/chat", json={"message": too_long})
        self.assertEqual(chat_res.status_code, 400)

        classify_res = self.client.get("/api/classify?item=" + ("x" * 501))
        self.assertEqual(classify_res.status_code, 400)

    def test_11_location_persistence_duplicate_and_auth_checks(self):
        import time
        unique_uuid = f"location_uuid_{int(time.time() * 1000)}"
        future = date.today() + timedelta(days=1)
        while future.weekday() not in (0, 2, 4):
            future += timedelta(days=1)

        location_item = {
            "client_uuid": unique_uuid,
            "waste_type": "Wet Waste",
            "collection_date": future.isoformat(),
            "instructions": "Gate near the green bin",
            "latitude": 12.971600,
            "longitude": 77.594600,
            "location_label": "Test Pickup Point",
            "location_source": "map_pin",
            "maps_url": "https://www.google.com/maps?q=12.971600,77.594600"
        }

        # Duplicate and repeated sync must remain one database row.
        synced, skipped = batch_sync_requests(1, "pk", "0000000000", "Test Address", [location_item, location_item])
        self.assertEqual(len(synced), 1)
        synced_again, skipped_again = batch_sync_requests(1, "pk", "0000000000", "Test Address", [location_item])
        self.assertEqual(len(synced_again), 0)
        self.assertIn(unique_uuid, skipped + skipped_again)

        connection = get_connection()
        row = connection.execute("SELECT * FROM collection_requests WHERE client_uuid = ?", (unique_uuid,)).fetchone()
        connection.close()
        self.assertIsNotNone(row)
        self.assertEqual(row["latitude"], 12.9716)
        self.assertEqual(row["longitude"], 77.5946)
        self.assertEqual(row["location_label"], "Test Pickup Point")
        self.assertEqual(row["location_source"], "map_pin")
        self.assertIn("google.com/maps", row["maps_url"])

        # Unauthorized collection and sync APIs.
        unauthorized = self.app.test_client()
        self.assertEqual(unauthorized.post("/api/sync-requests", json={"requests": []}).status_code, 401)
        self.assertEqual(unauthorized.get("/user-dashboard").status_code, 302)
        self.assertEqual(unauthorized.post("/request", json={"waste_type": "Wet Waste"}).status_code, 302)

    def test_12_session_state_and_offline_auth_guards(self):
        client = self.app.test_client()
        state = client.get("/api/session-state")
        self.assertEqual(state.status_code, 200)
        self.assertFalse(state.get_json()["authenticated"])
        self.assertIsNone(state.get_json()["user_id"])

        sync_res = client.post("/api/sync-requests", json={"requests": []})
        self.assertEqual(sync_res.status_code, 401)

        request_res = client.post("/request", json={"waste_type": "Wet Waste"})
        self.assertEqual(request_res.status_code, 302)

    def test_13_request_validation_and_location_fields(self):
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["csrf_token"] = "known-test-csrf"

        future = date.today() + timedelta(days=1)
        while future.weekday() not in (0, 2, 4):
            future += timedelta(days=1)

        missing = self.client.post("/request", json={
            "waste_type": "Wet Waste",
            "date": future.isoformat()
        })
        self.assertEqual(missing.status_code, 400)

        invalid_location = self.client.post("/request", json={
            "csrf_token": "known-test-csrf",
            "waste_type": "Wet Waste",
            "date": future.isoformat(),
            "latitude": 12.9716,
            "longitude": ""
        })
        self.assertEqual(invalid_location.status_code, 400)

        past = self.client.post("/request", json={
            "csrf_token": "known-test-csrf",
            "waste_type": "Wet Waste",
            "date": (date.today() - timedelta(days=1)).isoformat()
        })
        self.assertEqual(past.status_code, 400)

        gps = self.client.post("/request", json={
            "csrf_token": "known-test-csrf",
            "waste_type": "Wet Waste",
            "date": future.isoformat(),
            "latitude": 12.971600,
            "longitude": 77.594600,
            "location_label": "GPS Test Point",
            "location_source": "gps",
            "maps_url": "https://www.google.com/maps?q=12.971600,77.594600"
        })
        self.assertEqual(gps.status_code, 200)
        connection = get_connection()
        row = connection.execute("SELECT * FROM collection_requests WHERE location_label=?", ("GPS Test Point",)).fetchone()
        connection.close()
        self.assertIsNotNone(row)
        self.assertEqual(row["latitude"], 12.9716)
        self.assertEqual(row["longitude"], 77.5946)

    def test_14_auto_postpone_manual_postpone_time_and_platform_alerts(self):
        import time
        from database import (
            auto_postpone_unapproved_requests,
            get_user_notifications,
            get_next_valid_collection_date
        )
        import admin_server

        # Create isolated test user
        uname = f"notif_user_{int(time.time() * 1000)}"
        pwd_hash, salt = hash_password("TestPass@123")
        register_user("Notif Resident", "9876543210", "Mosalehosahalli, Hassan", uname, pwd_hash, salt)
        user_row = get_user_by_username(uname)
        uid = user_row["id"]

        # 1. Create a Pending request dated tomorrow that was created 2 days ago (unapproved 1 day prior)
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        req_auto_id = save_request(
            uid, "Notif Resident", "9876543210", "Mosalehosahalli, Hassan",
            "Wet Waste", tomorrow, "Auto postpone test"
        )
        conn = get_connection()
        conn.execute(
            "UPDATE collection_requests SET created_at = ?, updated_at = ? WHERE id = ?",
            ((date.today() - timedelta(days=2)).isoformat() + " 10:00:00",
             (date.today() - timedelta(days=2)).isoformat() + " 10:00:00",
             req_auto_id)
        )
        conn.commit()
        conn.close()

        postponed = auto_postpone_unapproved_requests(user_id=uid)
        self.assertTrue(any(p["id"] == req_auto_id for p in postponed))

        conn = get_connection()
        updated_auto = conn.execute("SELECT * FROM collection_requests WHERE id = ?", (req_auto_id,)).fetchone()
        conn.close()
        self.assertEqual(updated_auto["status"], "Postponed")
        self.assertEqual(updated_auto["previous_date"], tomorrow)
        self.assertGreater(updated_auto["collection_date"], tomorrow)

        # 2. Admin approves a request with custom scheduling time + manually postpones another
        admin_client = admin_server.admin_app.test_client()
        headers = {"X-Admin-Client-Token": os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"]}
        with admin_client.session_transaction() as sess:
            sess["admin_logged_in"] = True

        # Approve the postponed request with updated time
        app_res = admin_client.post(
            f"/update-request/{req_auto_id}",
            headers=headers,
            json={"scheduled_time": "8:00 AM - 9:30 AM"}
        )
        self.assertEqual(app_res.status_code, 200)
        self.assertEqual(app_res.get_json()["request"]["scheduled_time"], "8:00 AM - 9:30 AM")

        # Update time on approved request
        time_res = admin_client.post(
            f"/update-schedule-time/{req_auto_id}",
            headers=headers,
            json={"scheduled_time": "8:30 AM - 10:00 AM"}
        )
        self.assertEqual(time_res.status_code, 200)

        # Admin manually postpones the approved request to next valid date
        next_valid = get_next_valid_collection_date("Wet Waste", after_date=updated_auto["collection_date"])
        pp_res = admin_client.post(
            f"/postpone-request/{req_auto_id}",
            headers=headers,
            json={
                "new_date": next_valid,
                "scheduled_time": "7:30 AM - 9:00 AM",
                "reason": "Truck maintenance"
            }
        )
        self.assertEqual(pp_res.status_code, 200)
        pp_data = pp_res.get_json()["request"]
        self.assertEqual(pp_data["status"], "Approved")
        self.assertEqual(pp_data["collection_date"], next_valid)
        self.assertEqual(pp_data["scheduled_time"], "7:30 AM - 9:00 AM")
        conn = get_connection()
        rescheduled_row = conn.execute(
            "SELECT status, approved_at, previous_date, postponed_reason FROM collection_requests WHERE id = ?",
            (req_auto_id,),
        ).fetchone()
        conn.close()
        self.assertEqual(rescheduled_row["status"], "Approved")
        self.assertIsNotNone(rescheduled_row["approved_at"])
        self.assertEqual(rescheduled_row["previous_date"], updated_auto["collection_date"])
        self.assertEqual(rescheduled_row["postponed_reason"], "Truck maintenance")

        # 3. Verify notifications + SMS alerts recorded and resident API / mark-read work
        notifs = get_user_notifications(uid, limit=10)
        notif_types = [n["notif_type"] for n in notifs]
        self.assertIn("postponed", notif_types)
        self.assertIn("approved", notif_types)
        self.assertIn("time_updated", notif_types)
        self.assertTrue(all(n["sms_status"] == "dashboard_only" for n in notifs))
        self.assertTrue(all(n["sms_provider"] == "none" for n in notifs))

        with self.client.session_transaction() as sess:
            sess["user_id"] = uid
            sess["user_name"] = "Notif Resident"
            sess["csrf_token"] = "notif-csrf"

        api_res = self.client.get("/api/notifications")
        self.assertEqual(api_res.status_code, 200)
        api_data = api_res.get_json()
        self.assertGreaterEqual(api_data["unread_count"], 3)

        dash_res = self.client.get("/user-dashboard")
        self.assertEqual(dash_res.status_code, 200)
        self.assertIn(b"Notifications", dash_res.data)
        self.assertIn(b"7:30 AM - 9:00 AM", dash_res.data)

        mark_res = self.client.post(
            "/api/notifications/mark-read",
            json={"csrf_token": "notif-csrf", "ids": [n["id"] for n in notifs]}
        )
        self.assertEqual(mark_res.status_code, 200)
        self.assertEqual(self.client.get("/api/notifications").get_json()["unread_count"], 0)

    def test_15_free_assistant_image_and_security_guards(self):
        import ai_service
        self.assertEqual(ai_service.classify_waste_item("paint", lang="en")["category_key"], "hazardous")
        schedule = process_ai_chat("When is wet waste collected?", lang="en")
        self.assertEqual(schedule["status"], "schedule")
        self.assertIn("Monday, Wednesday and Friday", schedule["reply"])
        cls_res = self.client.get("/api/classify?item=polyethylene")
        self.assertEqual(cls_res.status_code, 200)
        cls_json = cls_res.get_json()
        self.assertTrue(cls_json["found"])
        self.assertIn("Dry Waste", cls_json["category"])
        self.assertTrue(bool(cls_json["days"]))
        unknown = ai_service.process_ai_chat("I found a strange item in the garage", lang="en")
        self.assertEqual(unknown["status"], "clarification")
        self.assertIn("made of", unknown["reply"])
        img_none = self.client.post("/api/classify-image", json={"image": "ZmFrZQ==", "filename": "IMG_20261206.jpg", "lang": "en"})
        self.assertEqual(img_none.status_code, 200)
        self.assertFalse(img_none.get_json()["found"])
        img_seed = self.client.post("/api/classify-image", json={"filename": "banana_peel_photo.jpg", "lang": "en"})
        self.assertEqual(img_seed.status_code, 200)
        self.assertTrue(img_seed.get_json()["found"])
        self.assertEqual(img_seed.get_json()["category_key"], "wet")
        self.assertFalse(img_seed.get_json()["image_analysis"])
        img_unrecognized = self.client.post("/api/classify-image", json={"filename": "scan.jpg", "lang": "en"})
        self.assertFalse(img_unrecognized.get_json()["found"])
        self.assertIn("image recognition is not included", img_unrecognized.get_json()["instructions"])
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["csrf_token"] = "valid-csrf"
        bad_csrf = self.client.post("/request", json={"csrf_token": 12345, "waste_type": "Wet Waste", "date": date.today().isoformat()})
        self.assertEqual(bad_csrf.status_code, 400)
        list_chat = self.client.post("/api/chat", json=["invalid", "list"])
        self.assertEqual(list_chat.status_code, 400)

    def test_16_username_and_password_policy_validation(self):
        # Username policy and strong-password policy
        self.assertTrue(validate_username("Eco.User_1")[0])
        self.assertFalse(validate_username("bad name")[0])
        self.assertTrue(validate_password_strength("EcoBot@2026")[0])
        self.assertFalse(validate_password_strength("password")[0])

        # Case-insensitive duplicate prevention
        import time
        uname = f"case_unique_{int(time.time() * 1000)}"
        pwd_hash, salt = hash_password("EcoBot@2026")
        register_user("Case Test", "9876501234", "Hassan", uname.upper(), pwd_hash, salt)
        self.assertIsNotNone(get_user_by_username(uname.lower()))
        self.assertIsNotNone(get_user_by_username(uname.upper()))

        # Collector area checks
        self.assertTrue(is_in_collector_area("Mosalehosahalli, Hassan"))
        self.assertTrue(is_in_collector_area("House 12, MH Halli"))
        self.assertTrue(is_in_collector_area("Main Road, 573212"))
        self.assertFalse(is_in_collector_area("MG Road, Hassan"))

    def test_17_master_workflows_and_new_features(self):
        import time
        from database import cleanup_old_completed_requests

        # Workflow 1 & 5: Registration, live availability, case-insensitive duplicate rejection, login
        ts = int(time.time() * 1000)
        uname = f"Sharath_{ts}"
        phone1 = f"9{str(ts)[-9:]}"
        phone2 = f"8{str(ts)[-9:]}"

        reg_page = self.client.get("/register")
        self.assertEqual(reg_page.status_code, 200)
        with self.client.session_transaction() as sess:
            csrf = sess["csrf_token"]

        avail_before = self.client.get(f"/api/register-check?username={uname}").get_json()
        self.assertTrue(avail_before["checks"]["username"]["available"])

        import app as app_module
        captured_otp = {}
        original_sender = app_module.send_otp_email
        app_module.send_otp_email = lambda recipient, otp, purpose: (captured_otp.update({recipient: otp}) or True, "test email sent")
        test_email = f"resident_{ts}@example.com"
        try:
            res1 = self.client.post("/register", data={
                "csrf_token": csrf,
                "name": f"Sharath {ts}",
                "phone": phone1,
                "address": "House 5, Mosalehosahalli, Hassan",
                "username": uname,
                "email": test_email,
                "password": "EcoUser@2026",
                "confirm_password": "EcoUser@2026",
            }, follow_redirects=False)
            self.assertEqual(res1.status_code, 302)
            self.assertIn("/verify-otp", res1.location)
            verify_res = self.client.post("/verify-otp", data={"csrf_token": csrf, "otp": captured_otp[test_email]}, follow_redirects=False)
            self.assertEqual(verify_res.status_code, 302)
            self.assertIsNotNone(get_user_by_email(test_email, verified_only=True))
        finally:
            app_module.send_otp_email = original_sender

        avail_after = self.client.get(f"/api/register-check?username={uname.lower()}").get_json()
        self.assertFalse(avail_after["checks"]["username"]["available"])
        self.assertIn("already taken", avail_after["checks"]["username"]["message"])

        res_dup = self.client.post("/register", data={
            "csrf_token": csrf,
            "name": f"Other {ts}",
            "phone": phone2,
            "address": "House 6, Mosalehosahalli, Hassan",
            "username": uname.lower(),
            "email": f"other_{ts}@example.com",
            "password": "EcoUser@2026",
            "confirm_password": "EcoUser@2026",
        })
        self.assertEqual(res_dup.status_code, 200)
        self.assertIn(b"This username is already taken", res_dup.data)

        # Login & dashboard
        login_page = self.client.get("/user-login")
        self.assertEqual(login_page.status_code, 200)
        with self.client.session_transaction() as sess:
            login_csrf = sess["csrf_token"]
        login_res = self.client.post("/user-login", data={
            "csrf_token": login_csrf,
            "username": uname.upper(),
            "password": "EcoUser@2026",
        }, follow_redirects=False)
        self.assertEqual(login_res.status_code, 302)

        # Workflow 2: Request with coordinates, accuracy, formatted_address
        req_page = self.client.get("/request")
        self.assertEqual(req_page.status_code, 200)
        self.assertIn(b"Use my current location", req_page.data)
        self.assertIn(b"Confirm Location", req_page.data)

        with self.client.session_transaction() as sess:
            req_csrf = sess["csrf_token"]

        next_mon = date.today() + timedelta(days=(7 - date.today().weekday()) % 7 or 7)
        req_post = self.client.post("/request", json={
            "csrf_token": req_csrf,
            "waste_type": "Wet Waste",
            "collection_date": next_mon.isoformat(),
            "latitude": 12.912345,
            "longitude": 76.123456,
            "location_accuracy": 14,
            "formatted_address": "14 Main Rd, Mosalehosahalli, Hassan",
            "location_source": "gps",
            "instructions": "Near gate"
        })
        self.assertEqual(req_post.status_code, 200)
        self.assertTrue(req_post.get_json()["success"])

        conn = get_connection()
        saved = conn.execute(
            "SELECT * FROM collection_requests WHERE formatted_address = ? ORDER BY id DESC LIMIT 1",
            ("14 Main Rd, Mosalehosahalli, Hassan",)
        ).fetchone()
        conn.close()
        self.assertIsNotNone(saved)
        self.assertEqual(saved["location_accuracy"], 14.0)
        self.assertAlmostEqual(saved["latitude"], 12.912345, places=5)

        # Workflow 3: Admin inspection, approval, and 30-day retention cleanup
        import admin_server
        admin_client = admin_server.admin_app.test_client()
        headers = {"X-Admin-Client-Token": os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"]}
        admin_client.post("/admin-login", headers=headers, json={"username": ADMIN_USERNAME, "password": "Admin@123"})
        reqs_res = admin_client.get("/admin-requests", headers=headers).get_json()
        self.assertTrue(reqs_res["success"])
        matching = [r for r in reqs_res["requests"] if r["id"] == saved["id"]]
        self.assertEqual(len(matching), 1)
        self.assertEqual(matching[0]["formatted_address"], "14 Main Rd, Mosalehosahalli, Hassan")

        # Insert an expired Completed row (>30 days old) and verify cleanup removes only old completed rows
        conn = get_connection()
        conn.execute("""
            INSERT INTO collection_requests (name, phone, address, waste_type, collection_date, status, completed_at)
            VALUES ('Old Resident', '9876543211', 'Mosalehosahalli', 'Wet Waste', '2025-01-01', 'Completed', datetime('now', '-35 days'))
        """)
        conn.commit()
        conn.close()
        deleted_cnt = cleanup_old_completed_requests(days=30)
        self.assertGreaterEqual(deleted_cnt, 1)

        # Workflow 4: Free rule-based conversation, context follow-up, and app-aware status
        g_res = self.client.post("/api/chat", json={"message": "Hi", "language": "en"}).get_json()
        self.assertIn("Hello!", g_res["reply"])
        self.assertEqual(g_res["provider"], "rule-based")

        peel_res = self.client.post("/api/chat", json={"message": "Where should I throw vegetable peels?", "language": "en"}).get_json()
        self.assertIn("Wet Waste", peel_res["reply"])

        follow_res = self.client.post("/api/chat", json={
            "message": "Give me five examples",
            "language": "en",
            "history": [
                {"role": "user", "text": "What is wet waste?"},
                {"role": "assistant", "text": "Wet waste includes biodegradable materials."}
            ]
        }).get_json()
        self.assertIn("Examples of wet waste", follow_res["reply"])

        status_res = self.client.post("/api/chat", json={"message": "What is my request status?", "language": "en"}).get_json()
        self.assertIn("Your latest request", status_res["reply"])

    def test_18_browser_portal_admin_access(self):
        # User portal must not expose admin links
        home_res = self.client.get("/")
        self.assertEqual(home_res.status_code, 200)
        self.assertNotIn(b"portal-admin", home_res.data)
        self.assertNotIn(b"admin-login", home_res.data)

        # Unauthenticated access to dashboard redirects to /portal-admin; POST returns 403
        unauth_dash = self.client.get("/portal-admin/dashboard", follow_redirects=False)
        self.assertEqual(unauth_dash.status_code, 302)
        self.assertIn("/admin", unauth_dash.headers["Location"])
        unauth_post = self.client.post("/update-status/1")
        self.assertEqual(unauth_post.status_code, 403)

        # Normal logged-in user cannot access admin dashboard or APIs
        with self.client.session_transaction() as sess:
            sess.clear()
            sess["user_id"] = 999
            sess["user_name"] = "Normal Resident"
        user_dash = self.client.get("/portal-admin/dashboard", follow_redirects=False)
        self.assertEqual(user_dash.status_code, 302)
        user_post = self.client.post("/update-status/1")
        self.assertEqual(user_post.status_code, 403)

        # Direct GET /admin opens login page
        login_page = self.client.get("/admin")
        self.assertEqual(login_page.status_code, 200)
        self.assertIn(b"Welcome back", login_page.data)
        self.assertNotIn(b"language-select", login_page.data)
        self.assertNotIn(b"admin-connection-status", login_page.data)
        self.assertNotIn(b">Online<", login_page.data)
        self.assertIn(b"/static/css/admin.css", login_page.data)
        self.assertIn(b"language-select", home_res.data)
        blocked_admin = self.client.get("/admin-dashboard")
        self.assertEqual(blocked_admin.status_code, 403)
        self.assertNotIn(b"language-select", blocked_admin.data)
        self.assertNotIn(b"admin-connection-status", blocked_admin.data)

        with self.client.session_transaction() as sess:
            csrf = sess["csrf_token"]

        # Admin failures are tracked independently from resident accounts and locked by source IP.
        admin_test_ip = "198.51.100.40"
        reset_admin_login_failures(admin_test_ip)
        for _ in range(5):
            failed_login = self.client.post("/admin/login", data={
                "csrf_token": csrf,
                "username": ADMIN_USERNAME,
                "password": "WrongPassword",
            }, environ_overrides={"REMOTE_ADDR": admin_test_ip})
            self.assertEqual(failed_login.status_code, 401)
        locked_login = self.client.post("/admin/login", data={
            "csrf_token": csrf,
            "username": ADMIN_USERNAME,
            "password": "WrongPassword",
        }, environ_overrides={"REMOTE_ADDR": admin_test_ip})
        self.assertEqual(locked_login.status_code, 429)

        # Valid admin login redirects to dashboard
        login_res = self.client.post("/admin/login", data={
            "csrf_token": csrf,
            "username": ADMIN_USERNAME,
            "password": "Admin@123"
        }, follow_redirects=False)
        self.assertEqual(login_res.status_code, 302)
        self.assertTrue(login_res.headers["Location"].endswith("/admin/dashboard"))

        dash_res = self.client.get("/admin/dashboard")
        self.assertEqual(dash_res.status_code, 200)
        self.assertIn(b"Waste Helper \xc2\xb7 Administrator Control Center", dash_res.data)
        self.assertNotIn(b"Diverted Landfill", dash_res.data)
        self.assertNotIn(b"language-select", dash_res.data)
        self.assertNotIn(b"admin-connection-status", dash_res.data)
        self.assertNotIn(b">Online<", dash_res.data)
        self.assertIn(b"/static/css/admin.css", dash_res.data)
        self.assertIn(b"Change password", dash_res.data)
        self.assertIn(b"Postpone", dash_res.data)
        self.assertIn(b"Collection requests", dash_res.data)
        self.assertIn(b"Waste analytics", dash_res.data)

        # Browser-admin postponement requires CSRF and updates the same request workflow.
        from database import get_next_valid_collection_date
        initial_date = get_next_valid_collection_date("Wet Waste", after_date=date.today())
        next_date = get_next_valid_collection_date("Wet Waste", after_date=initial_date)
        request_id = save_request(
            None,
            "Browser Admin Test",
            "9876543210",
            "Mosale Hosahalli, Hassan",
            "Wet Waste",
            initial_date,
            "Browser admin postpone test",
        )
        bad_csrf = self.client.post(f"/admin/postpone-request/{request_id}", data={"new_date": next_date})
        self.assertEqual(bad_csrf.status_code, 400)
        with self.client.session_transaction() as sess:
            postpone_csrf = sess["csrf_token"]
        invalid_day = (date.fromisoformat(initial_date) + timedelta(days=1)).isoformat()
        invalid_day_res = self.client.post(f"/admin/postpone-request/{request_id}", data={
            "csrf_token": postpone_csrf,
            "new_date": invalid_day,
            "scheduled_time": "7:30 AM - 9:00 AM",
        }, follow_redirects=True)
        self.assertEqual(invalid_day_res.status_code, 200)
        self.assertIn(b"scheduled for this waste stream", invalid_day_res.data)
        postpone_res = self.client.post(f"/admin/postpone-request/{request_id}", data={
            "csrf_token": postpone_csrf,
            "new_date": next_date,
            "scheduled_time": "7:30 AM - 9:00 AM",
            "reason": "Vehicle maintenance",
        })
        self.assertEqual(postpone_res.status_code, 302)
        conn = get_connection()
        postponed_row = conn.execute("SELECT status, collection_date FROM collection_requests WHERE id = ?", (request_id,)).fetchone()
        conn.execute("DELETE FROM collection_requests WHERE id = ?", (request_id,))
        conn.commit()
        conn.close()
        self.assertEqual(postponed_row["status"], "Approved")
        self.assertEqual(postponed_row["collection_date"], next_date)

        csv_res = self.client.get("/admin/export-csv")
        self.assertEqual(csv_res.status_code, 200)
        self.assertIn(b"Request ID,Resident Name", csv_res.data)

        # GET cannot mutate the admin session, and POST logout requires CSRF.
        self.assertEqual(self.client.get("/admin/logout").status_code, 405)
        invalid_logout = self.client.post("/admin/logout", data={}, follow_redirects=False)
        self.assertEqual(invalid_logout.status_code, 400)
        self.assertEqual(self.client.get("/admin/dashboard").status_code, 200)

        with self.client.session_transaction() as sess:
            logout_csrf = sess["csrf_token"]
        out_res = self.client.post("/admin/logout", data={"csrf_token": logout_csrf}, follow_redirects=False)
        self.assertEqual(out_res.status_code, 302)
        after_out = self.client.get("/admin/dashboard", follow_redirects=False)
        self.assertEqual(after_out.status_code, 302)

    def test_19_browser_admin_password_change_persists(self):
        import tempfile
        from unittest.mock import patch

        original_hash = app_module.ADMIN_PASSWORD_HASH
        original_env_hash = os.environ.get("ADMIN_PASSWORD_HASH")
        client = app.test_client()
        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                override_path = os.path.join(temp_dir, "admin-password.override.hash")
                with patch.object(app_module, "ADMIN_PASSWORD_OVERRIDE_FILE", override_path):
                    client.get("/admin")
                    with client.session_transaction() as sess:
                        csrf = sess["csrf_token"]
                    login_res = client.post("/admin/login", data={
                        "csrf_token": csrf,
                        "username": ADMIN_USERNAME,
                        "password": "Admin@123",
                    })
                    self.assertEqual(login_res.status_code, 302)
                    with client.session_transaction() as sess:
                        csrf = sess["csrf_token"]
                    change_res = client.post("/admin/change-password", data={
                        "csrf_token": csrf,
                        "current_password": "Admin@123",
                        "new_password": "NewSecurePassword@2026",
                        "confirm_password": "NewSecurePassword@2026",
                    })
                    self.assertEqual(change_res.status_code, 302)
                    self.assertTrue(os.path.isfile(override_path))
                    self.assertTrue(verify_password(app_module._get_admin_password_hash(), "NewSecurePassword@2026"))
                    self.assertFalse(verify_password(app_module._get_admin_password_hash(), "Admin@123"))
        finally:
            app_module.ADMIN_PASSWORD_HASH = original_hash
            if original_env_hash is None:
                os.environ.pop("ADMIN_PASSWORD_HASH", None)
            else:
                os.environ["ADMIN_PASSWORD_HASH"] = original_env_hash

    def test_20_request_creation_does_not_award_points(self):
        import time
        from database import get_next_valid_collection_date

        stamp = int(time.time() * 1000)
        username = f"no_points_{stamp}"
        phone = f"8{stamp % 1_000_000_000:09d}"
        pwd_hash, salt = hash_password("NoPointsTest@2026")
        register_user("No Points Tester", phone, "Mosale Hosahalli, Hassan", username, pwd_hash, salt)
        user_row = get_user_by_username(username)

        connection = get_connection()
        starting_points = connection.execute(
            "SELECT eco_points FROM users WHERE id = ?", (user_row["id"],)
        ).fetchone()["eco_points"]
        connection.close()

        first_date = get_next_valid_collection_date("Wet Waste", after_date=date.today())
        second_date = get_next_valid_collection_date("Wet Waste", after_date=first_date)
        save_request(
            user_row["id"], "No Points Tester", phone, "Mosale Hosahalli, Hassan",
            "Wet Waste", first_date, "Direct request test",
        )
        batch_sync_requests(user_row["id"], "No Points Tester", phone, "Mosale Hosalli, Hassan", [{
            "client_uuid": f"no_points_sync_{stamp}",
            "waste_type": "Wet Waste",
            "collection_date": second_date,
            "instructions": "Offline request test",
        }])

        connection = get_connection()
        ending_points = connection.execute(
            "SELECT eco_points FROM users WHERE id = ?", (user_row["id"],)
        ).fetchone()["eco_points"]
        connection.execute("DELETE FROM collection_requests WHERE user_id = ?", (user_row["id"],))
        connection.commit()
        connection.close()
        self.assertEqual(ending_points, starting_points)

        with self.client.session_transaction() as sess:
            sess["user_id"] = user_row["id"]
            sess["user_name"] = "No Points Tester"
        user_dashboard = self.client.get("/user-dashboard")
        self.assertEqual(user_dashboard.status_code, 200)
        self.assertNotIn(b"Eco-Karma Points", user_dashboard.data)
        self.assertNotIn(b"Diverted from Landfill", user_dashboard.data)
        self.assertNotIn(b"Community Badge", user_dashboard.data)
        self.assertNotIn(b"Carbon Prevented", user_dashboard.data)

    def test_21_resident_can_update_phone_and_address(self):
        import time

        stamp = int(time.time() * 1000)
        username = f"profile_user_{stamp}"
        phone = f"9{stamp % 1_000_000_000:09d}"
        new_phone = f"8{(stamp + 1) % 1_000_000_000:09d}"
        pwd_hash, salt = hash_password("ProfileTest@2026")
        register_user(
            "Profile Tester",
            phone,
            "House 1, Mosale Hosahalli, 573212",
            username,
            pwd_hash,
            salt,
        )
        user_row = get_user_by_username(username)

        with self.client.session_transaction() as sess:
            sess["user_id"] = user_row["id"]
            sess["user_name"] = user_row["name"]
        dashboard = self.client.get("/user-dashboard")
        self.assertEqual(dashboard.status_code, 200)
        self.assertIn(b"More Options", dashboard.data)
        self.assertIn(b"Update Contact Details", dashboard.data)
        with self.client.session_transaction() as sess:
            csrf = sess["csrf_token"]

        bad_csrf = self.client.post("/user-profile", data={
            "phone": new_phone,
            "address": "House 2, Mosale Hosahalli, 573212",
        })
        self.assertEqual(bad_csrf.status_code, 400)

        update_response = self.client.post("/user-profile", data={
            "csrf_token": csrf,
            "phone": new_phone,
            "address": "House 2, Mosale Hosahalli, 573212",
        })
        self.assertEqual(update_response.status_code, 302)
        connection = get_connection()
        updated_user = connection.execute(
            "SELECT phone, address, phone_verified FROM users WHERE id = ?", (user_row["id"],)
        ).fetchone()
        connection.close()
        self.assertEqual(updated_user["phone"], new_phone)
        self.assertEqual(updated_user["address"], "House 2, Mosale Hosahalli, 573212")
        self.assertEqual(updated_user["phone_verified"], 0)


    def test_22_shared_language_switcher_markup(self):
        import re
        from database import get_connection

        public_pages = ["/", "/awareness", "/classification", "/schedules", "/user-login", "/register"]
        snippets = []
        for path in public_pages:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)
            html = response.data.decode("utf-8")
            matches = re.findall(r'<div class="lang-switcher">[\s\S]*?</div>', html)
            self.assertEqual(len(matches), 1, path)
            snippets.append(matches[0])
        self.assertTrue(all(snippet == snippets[0] for snippet in snippets))

    def test_23_offline_username_password_provisioning(self):
        import base64
        import hashlib
        import time
        uname = f"offline_login_{int(time.time() * 1000)}"
        password = "OfflinePass@123"
        pwd_hash, salt = hash_password(password)
        register_user("Offline Resident", "9876504321", "Mosale Hosahalli 573212", uname, pwd_hash, salt)
        user_row = get_user_by_username(uname)

        with self.client.session_transaction() as sess:
            sess["csrf_token"] = "offline-provision-csrf"
            sess["user_id"] = user_row["id"]
            sess["user_name"] = user_row["name"]

        bad_username = self.client.post("/api/offline-provision", json={
            "csrf_token": "offline-provision-csrf", "username": "different_resident", "password": password
        })
        self.assertEqual(bad_username.status_code, 403)

        bad_password = self.client.post("/api/offline-provision", json={
            "csrf_token": "offline-provision-csrf", "username": uname, "password": "WrongPass@123"
        })
        self.assertEqual(bad_password.status_code, 403)

        provision = self.client.post("/api/offline-provision", json={
            "csrf_token": "offline-provision-csrf", "username": uname, "password": password
        })
        self.assertEqual(provision.status_code, 200)
        data = provision.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["username"], uname)
        self.assertIn("snapshot", data)
        self.assertGreater(data["expires_at"], int(time.time() * 1000))

        salt_bytes = base64.b64decode(data["salt"])
        offline_key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, 150000, dklen=32)
        verifier = base64.b64encode(hashlib.sha256(offline_key).digest()).decode("ascii")
        self.assertEqual(verifier, data["verifier"])

        offline_login_client = self.app.test_client()
        offline_login = offline_login_client.get("/offline-login")
        self.assertEqual(offline_login.status_code, 200)
        self.assertIn(b"existing username and password", offline_login.data)

        unauthenticated = self.app.test_client()
        denied = unauthenticated.post("/api/offline-provision", json={
            "csrf_token": "none", "username": uname, "password": password
        })
        self.assertEqual(denied.status_code, 401)

