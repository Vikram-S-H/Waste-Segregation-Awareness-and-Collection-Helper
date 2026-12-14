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

from app import app
from config import ADMIN_USERNAME, ADMIN_PASSWORD_HASH
from security import hash_password, verify_password, generate_csrf_token, validate_csrf_token, validate_username, validate_password_strength
from ai_service import process_ai_chat
from database import (
    get_connection,
    register_user,
    get_user_by_username,
    batch_sync_requests,
    record_login_failure,
    reset_login_failures,
    is_account_locked,
    get_admin_analytics,
    get_user_eco_stats,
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

    def test_03_ai_service_multi_language(self):
        # English query
        res_en = process_ai_chat("Where do I throw used batteries?", lang="en")
        self.assertIn("Hazardous", res_en["reply"])

        # Hindi query
        res_hi = process_ai_chat("गीला कचरा कब लिया जाता है?", lang="hi")
        self.assertIn("कचरा", res_hi["reply"])

        # Kannada query
        res_kn = process_ai_chat("ಹಸಿ ಕಸದ ವೇಳಾಪಟ್ಟಿ ಏನು?", lang="kn")
        self.assertIn("ಕಸ", res_kn["reply"])

        # API endpoint test
        api_res = self.client.post("/api/chat", json={
            "message": "When is wet waste collected?",
            "language": "en"
        })
        self.assertEqual(api_res.status_code, 200)
        data = api_res.get_json()
        self.assertIn("reply", data)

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
        # 1. Any web browser attempting to access admin routes on app.py is strictly blocked (HTTP 403)
        res_login = self.client.get("/portal-admin/login")
        self.assertEqual(res_login.status_code, 403)
        self.assertIn(b"Admin Browser Access Disabled", res_login.data)

        res_dash = self.client.get("/portal-admin/dashboard")
        self.assertEqual(res_dash.status_code, 403)
        self.assertIn(b"Administrator Access Prohibited in Browser", res_dash.data)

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

    def test_07_eco_points_and_request_cancellation(self):
        # Test stats calculation
        stats = get_user_eco_stats(1)
        self.assertIn("points", stats)
        self.assertIn("badge", stats)
        self.assertIn("kg_diverted", stats)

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

        # Test CSV Export via admin_server
        import admin_server
        admin_client = admin_server.admin_app.test_client()
        headers = {"X-Admin-Client-Token": "WasteHelper-VSCode-Admin-Console-Secured-2026"}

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
        # 1. Previously unsupported common item: 'computer' and natural-language variants
        for q in ["computer", "What type of waste is a computer?", "When should I dispose an old laptop?", "is computer wet or dry waste?"]:
            res = process_ai_chat(q, lang="en")
            self.assertIn("Hazardous", res["reply"], f"Failed on query: {q}")
            self.assertIn("E-Waste", res["reply"], f"Failed E-Waste check on: {q}")
            self.assertIn("Disposal Instructions", res["reply"])
            self.assertIn("Collection Window", res["reply"])

        # 2. Typo & compound word tolerance
        for q in ["computr", "labtop", "laptopcharger", "batery"]:
            res = process_ai_chat(q, lang="en")
            self.assertIn("Hazardous", res["reply"], f"Typo/compound failed on: {q}")

        # 3. Modifiers & nuanced items
        self.assertIn("Non-Recyclable", process_ai_chat("greasy cardboard box", lang="en")["reply"])
        self.assertIn("Wet Waste", process_ai_chat("dry leaves", lang="en")["reply"])
        self.assertIn("Dry Waste", process_ai_chat("old shoes and clothes", lang="en")["reply"])
        self.assertIn("Broken Glass", process_ai_chat("broken glass", lang="en")["reply"])
        self.assertIn("Cooking Oil", process_ai_chat("cooking oil", lang="en")["reply"])

        # 4. Multi-item query spanning distinct streams
        multi_res = process_ai_chat("computer and banana peel", lang="en")["reply"]
        self.assertIn("Hazardous", multi_res)
        self.assertIn("Wet Waste", multi_res)

        # 5. FAQ guards (should NOT mistake 'book a pickup' for paper 'book' or 'how to compost' for bin item)
        self.assertIn("Request Collection", process_ai_chat("how to book a pickup?", lang="en")["reply"])
        self.assertIn("Composting Tips", process_ai_chat("How to make compost?", lang="en")["reply"])

        # 6. Completely unlisted / novel item still gets full structured waste guidance (no dead-end)
        novel_res = process_ai_chat("xylophone", lang="en")["reply"]
        self.assertIn("Xylophone", novel_res)
        self.assertIn("Disposal Instructions", novel_res)
        self.assertIn("Collection Window", novel_res)
        self.assertIn("Dry Waste", novel_res)

        # 7. Multilingual support (EN/HI/KN) including native script items
        res_hi = process_ai_chat("कंप्यूटर", lang="hi")["reply"]
        self.assertIn("खतरनाक कचरा", res_hi)
        self.assertIn("निपटान निर्देश", res_hi)

        res_kn = process_ai_chat("ಕಂಪ್ಯೂಟರ್", lang="kn")["reply"]
        self.assertIn("ಅಪಾಯಕಾರಿ ಕಸ", res_kn)
        self.assertIn("ವಿಲೇವಾರಿ ಸೂಚನೆ", res_kn)

        # 8. Flask API endpoints (/api/chat & /api/classify)
        chat_res = self.client.post("/api/chat", json={"message": "computer", "language": "en"})
        self.assertEqual(chat_res.status_code, 200)
        self.assertIn("Hazardous", chat_res.get_json()["reply"])

        cls_comp = self.client.get("/api/classify?item=computer")
        self.assertEqual(cls_comp.status_code, 200)
        comp_data = cls_comp.get_json()
        self.assertTrue(comp_data["found"])
        self.assertIn("Hazardous", comp_data["category"])
        self.assertEqual(comp_data["badge_class"], "cat-haz")

        cls_wet = self.client.get("/api/classify?item=banana%20peel")
        self.assertEqual(cls_wet.status_code, 200)
        self.assertEqual(cls_wet.get_json()["badge_class"], "cat-wet")

        cls_novel = self.client.get("/api/classify?item=xylophone")
        self.assertEqual(cls_novel.status_code, 200)
        self.assertTrue(cls_novel.get_json()["found"])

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
        self.assertEqual(pp_data["status"], "Postponed")
        self.assertEqual(pp_data["collection_date"], next_valid)
        self.assertEqual(pp_data["scheduled_time"], "7:30 AM - 9:00 AM")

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

    def test_15_ai_routing_ollama_image_and_security_guards(self):
        from unittest.mock import patch
        import ai_service
        import admin_server

        # 1. Concrete waste item with schedule word must classify item, NOT hijack to schedule FAQ
        paint_res = process_ai_chat("When is paint collected?", lang="en")
        self.assertIn("Hazardous", paint_res["reply"])
        self.assertEqual(paint_res["status"], "classified")

        # Pure process/schedule FAQ still routes to FAQ
        sched_res = process_ai_chat("When is wet waste collected?", lang="en")
        self.assertEqual(sched_res["status"], "faq")

        # /api/classify returns both 'days' and 'collection_window'
        cls_res = self.client.get("/api/classify?item=polyethylene")
        self.assertEqual(cls_res.status_code, 200)
        cls_json = cls_res.get_json()
        self.assertTrue(cls_json["found"])
        self.assertIn("Dry Waste", cls_json["category"])
        self.assertIn("days", cls_json)
        self.assertTrue(bool(cls_json["days"]))

        # 2. Ollama primary local AI delegation for unlisted/novel items
        with patch.object(ai_service, "_call_ollama", return_value='{"category_key": "non_recyclable", "instructions": "Dispose via special composite waste."}'):
            ollama_cls = ai_service.classify_waste_item("fiberglass surfboard", lang="en", provider="local")
            self.assertEqual(ollama_cls["provider"], "ollama")
            self.assertEqual(ollama_cls["category_key"], "non_recyclable")

        with patch.object(ai_service, "_call_ollama", return_value="Local Ollama classification guidance."):
            ollama_chat = ai_service.process_ai_chat("How to handle fiberglass surfboard?", provider="local", lang="en")
            self.assertEqual(ollama_chat["provider"], "ollama")
            self.assertIn("Local Ollama", ollama_chat["reply"])

        # 3. Optional cloud fallback in hybrid mode when Ollama returns None
        with patch.object(ai_service, "_call_ollama", return_value=None), \
             patch.object(ai_service, "_call_cloud_ai", return_value=("Cloud guidance.", "gemini")):
            cloud_chat = ai_service.process_ai_chat("How to handle fiberglass surfboard?", provider="hybrid", lang="en")
            self.assertEqual(cloud_chat["provider"], "gemini")

        # 4. Image classification endpoint (/api/classify-image)
        img_none = self.client.post("/api/classify-image", json={"image": "ZmFrZQ==", "filename": "IMG_20261206.jpg", "lang": "en"})
        self.assertEqual(img_none.status_code, 200)
        self.assertFalse(img_none.get_json()["found"])

        img_seed = self.client.post("/api/classify-image", json={"image": "ZmFrZQ==", "filename": "banana_peel_photo.jpg", "lang": "en"})
        self.assertEqual(img_seed.status_code, 200)
        self.assertTrue(img_seed.get_json()["found"])
        self.assertEqual(img_seed.get_json()["category_key"], "wet")

        with patch.object(ai_service, "_call_ollama", return_value='{"is_waste": true, "item": "Plastic Bottle", "category_key": "dry", "instructions": "Rinse and place in blue bin."}'):
            img_ai = self.client.post("/api/classify-image", json={"image": "ZmFrZQ==", "filename": "scan.jpg", "lang": "en"})
            self.assertEqual(img_ai.status_code, 200)
            self.assertTrue(img_ai.get_json()["found"])
            self.assertEqual(img_ai.get_json()["provider"], "ollama-vision")

        # 5. Security & payload type guards (no 500s on non-dict JSON or non-string CSRF)
        with self.client.session_transaction() as sess:
            sess["user_id"] = 1
            sess["csrf_token"] = "valid-csrf"

        bad_csrf = self.client.post("/request", json={"csrf_token": 12345, "waste_type": "Wet Waste", "date": date.today().isoformat()})
        self.assertEqual(bad_csrf.status_code, 400)

        list_chat = self.client.post("/api/chat", json=["invalid", "list"])
        self.assertEqual(list_chat.status_code, 400)

        list_sync = self.client.post("/api/sync-requests", json=["invalid"])
        self.assertEqual(list_sync.status_code, 400)

        admin_client = admin_server.admin_app.test_client()
        headers = {"X-Admin-Client-Token": os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"]}
        bad_admin = admin_client.post("/admin-login", headers=headers, json=["not-a-dict"])
        self.assertEqual(bad_admin.status_code, 400)

        # 6. Dashboard submitted banner & schedules links
        dash_sub = self.client.get("/user-dashboard?status=submitted")
        self.assertEqual(dash_sub.status_code, 200)
        self.assertIn(b"submitted successfully", dash_sub.data)
        self.assertIn(b"dashboard-csrf-token", dash_sub.data)

        sched_page = self.client.get("/schedules")
        self.assertEqual(sched_page.status_code, 200)
        self.assertIn(b"Book Wet Waste Pickup", sched_page.data)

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

        res1 = self.client.post("/register", data={
            "csrf_token": csrf,
            "name": f"Sharath {ts}",
            "phone": phone1,
            "address": "House 5, Mosalehosahalli, Hassan",
            "username": uname,
            "password": "EcoUser@2026",
            "confirm_password": "EcoUser@2026",
        }, follow_redirects=False)
        self.assertEqual(res1.status_code, 302)

        avail_after = self.client.get(f"/api/register-check?username={uname.lower()}").get_json()
        self.assertFalse(avail_after["checks"]["username"]["available"])
        self.assertIn("already taken", avail_after["checks"]["username"]["message"])

        res_dup = self.client.post("/register", data={
            "csrf_token": csrf,
            "name": f"Other {ts}",
            "phone": phone2,
            "address": "House 6, Mosalehosahalli, Hassan",
            "username": uname.lower(),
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
        self.assertIn(b"Detect My Current Location", req_page.data)
        self.assertIn(b"Confirm This Collection Location", req_page.data)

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

        # Workflow 4: Conversational AI, context follow-up, and app-aware status
        g_res = self.client.post("/api/chat", json={"message": "Hi", "language": "en"}).get_json()
        self.assertIn("Welcome", g_res["reply"])

        peel_res = self.client.post("/api/chat", json={"message": "Where should I throw vegetable peels?", "language": "en"}).get_json()
        self.assertIn("Wet Waste", peel_res["reply"])

        follow_res = self.client.post("/api/chat", json={
            "message": "Give me five examples",
            "language": "en",
            "history": [
                {"role": "user", "text": "What is wet waste?"},
                {"role": "bot", "text": "Wet waste includes biodegradable materials."}
            ]
        }).get_json()
        self.assertIn("vegetable peels", follow_res["reply"].lower())

        status_res = self.client.post("/api/chat", json={"message": "What is my request status?", "language": "en"}).get_json()
        self.assertIn("Wet Waste", status_res["reply"])
