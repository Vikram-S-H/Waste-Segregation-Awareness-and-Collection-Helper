import os
import sys
import time
import secrets
import subprocess
from urllib.parse import quote_plus
import requests
import customtkinter as ctk
from tkinter import messagebox, filedialog
import webbrowser
from werkzeug.security import generate_password_hash
import tkinter.simpledialog as simpledialog

# Application appearance
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Main window
root = ctk.CTk()
root.title("Waste Helper | VS Code Administrator Console")
root.geometry("1260x760")
root.minsize(1080, 680)
root.configure(fg_color="#f0fdf4")

ADMIN_SERVER_URL = "http://127.0.0.1:5001"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CLIENT_TOKEN_FILE = os.path.join(SCRIPT_DIR, ".admin_desktop.token")
VSCODE_CLIENT_TOKEN = os.environ.get("ADMIN_DESKTOP_CLIENT_TOKEN", "").strip()
if not VSCODE_CLIENT_TOKEN:
    if os.path.isfile(CLIENT_TOKEN_FILE):
        with open(CLIENT_TOKEN_FILE, "r", encoding="utf-8") as token_file:
            VSCODE_CLIENT_TOKEN = token_file.read().strip()
if not VSCODE_CLIENT_TOKEN:
    VSCODE_CLIENT_TOKEN = secrets.token_hex(32)
    with open(CLIENT_TOKEN_FILE, "w", encoding="utf-8") as token_file:
        token_file.write(VSCODE_CLIENT_TOKEN)
    try:
        os.chmod(CLIENT_TOKEN_FILE, 0o600)
    except OSError:
        pass
os.environ["ADMIN_DESKTOP_CLIENT_TOKEN"] = VSCODE_CLIENT_TOKEN
os.environ.setdefault("ADMIN_USERNAME", "admin")

PASSWORD_HASH_FILE = os.path.join(SCRIPT_DIR, ".admin_password.hash")
PASSWORD_OVERRIDE_FILE = os.path.join(SCRIPT_DIR, ".admin_password.override.hash")
ONE_TIME_ADMIN_PASSWORD = ""
ADMIN_PASSWORD_HASH = ""
if os.path.isfile(PASSWORD_OVERRIDE_FILE):
    with open(PASSWORD_OVERRIDE_FILE, "r", encoding="utf-8") as hash_file:
        ADMIN_PASSWORD_HASH = hash_file.read().strip()
if not ADMIN_PASSWORD_HASH:
    ADMIN_PASSWORD_HASH = os.environ.get("ADMIN_PASSWORD_HASH", "")
if not ADMIN_PASSWORD_HASH:
    if os.path.isfile(PASSWORD_HASH_FILE):
        with open(PASSWORD_HASH_FILE, "r", encoding="utf-8") as hash_file:
            ADMIN_PASSWORD_HASH = hash_file.read().strip()
    else:
        ONE_TIME_ADMIN_PASSWORD = secrets.token_urlsafe(12)
        ADMIN_PASSWORD_HASH = generate_password_hash(ONE_TIME_ADMIN_PASSWORD)
        with open(PASSWORD_HASH_FILE, "w", encoding="utf-8") as hash_file:
            hash_file.write(ADMIN_PASSWORD_HASH)
        try:
            os.chmod(PASSWORD_HASH_FILE, 0o600)
        except OSError:
            pass
os.environ["ADMIN_PASSWORD_HASH"] = ADMIN_PASSWORD_HASH

api_session = requests.Session()
api_session.headers.update({
    "X-Admin-Client-Token": VSCODE_CLIENT_TOKEN,
    "Content-Type": "application/json"
})

# Auto-start admin_server.py if not already running on port 5001
server_process = None
def ensure_server_running():
    global server_process

    def is_ready():
        try:
            res = requests.get(
                f"{ADMIN_SERVER_URL}/",
                headers={"X-Admin-Client-Token": VSCODE_CLIENT_TOKEN},
                timeout=1,
            )
            return res.status_code == 200
        except requests.exceptions.RequestException:
            return False

    if is_ready():
        return True

    try:
        server_path = os.path.join(SCRIPT_DIR, "admin_server.py")
        server_environment = os.environ.copy()
        server_environment["ADMIN_DESKTOP_CLIENT_TOKEN"] = VSCODE_CLIENT_TOKEN
        server_environment["ADMIN_USERNAME"] = os.environ.get("ADMIN_USERNAME", "admin")
        server_environment["ADMIN_PASSWORD_HASH"] = os.environ.get("ADMIN_PASSWORD_HASH", "")
        server_process = subprocess.Popen(
            [sys.executable, server_path],
            cwd=SCRIPT_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=server_environment,
        )

        for _ in range(20):
            time.sleep(0.25)
            if is_ready():
                return True

        if server_process.poll() is not None:
            print(f"Server auto-start stopped with exit code {server_process.poll()}.")
        else:
            print("Server process started but did not become ready on port 5001.")
        return False
    except Exception as e:
        print(f"Server auto-start notice: {e}")
        return False

ensure_server_running()

if ONE_TIME_ADMIN_PASSWORD:
    messagebox.showinfo(
        "One-Time Administrator Setup",
        f"Username: admin\nTemporary password: {ONE_TIME_ADMIN_PASSWORD}\n\nSave this password now. It will not be shown again."
    )

# Main Container frame
container = ctk.CTkFrame(root, fg_color="transparent")
container.pack(fill="both", expand=True, padx=20, pady=20)


def show_login_screen():
    for widget in container.winfo_children():
        widget.destroy()

    main_frame = ctk.CTkFrame(container, fg_color="white", corner_radius=20)
    main_frame.pack(fill="both", expand=True, padx=10, pady=10)

    # Left welcome panel
    left_frame = ctk.CTkFrame(main_frame, fg_color="#0f172a", corner_radius=18, width=440)
    left_frame.pack(side="left", fill="both", expand=False, padx=12, pady=12)
    left_frame.pack_propagate(False)

    welcome = ctk.CTkLabel(
        left_frame,
        text="WASTE\nHELPER",
        font=("Arial", 38, "bold"),
        text_color="white",
        justify="left"
    )
    welcome.pack(anchor="w", padx=35, pady=(90, 15))

    badge = ctk.CTkLabel(
        left_frame,
        text="💻 EXCLUSIVE VS CODE DESKTOP CONSOLE",
        font=("Arial", 11, "bold"),
        text_color="#38bdf8",
        justify="left"
    )
    badge.pack(anchor="w", padx=35, pady=(0, 15))

    description = ctk.CTkLabel(
        left_frame,
        text="Restricted Administrative Control Center\n\n• Web Browser Access Disabled\n• 4-Step Cryptographic Verification\n• Single Admin Authority\n• Offline Queue Monitor\n• 1-Click Municipal CSV Export",
        font=("Arial", 14),
        text_color="#cbd5e1",
        justify="left"
    )
    description.pack(anchor="w", padx=35)

    # Right login section
    right_frame = ctk.CTkFrame(main_frame, fg_color="white", corner_radius=18)
    right_frame.pack(side="right", fill="both", expand=True, padx=35, pady=40)

    heading = ctk.CTkLabel(
        right_frame,
        text="Admin Sign In",
        font=("Arial", 28, "bold"),
        text_color="#0f172a"
    )
    heading.pack(pady=(45, 8))

    subheading = ctk.CTkLabel(
        right_frame,
        text="Enter authorized administrator credentials",
        font=("Arial", 13),
        text_color="#64748b"
    )
    subheading.pack(pady=(0, 25))

    username_entry = ctk.CTkEntry(
        right_frame,
        placeholder_text="Admin Username",
        width=320,
        height=48,
        corner_radius=10,
        font=("Arial", 14)
    )
    username_entry.pack(pady=10)
    username_entry.insert(0, "admin")

    password_entry = ctk.CTkEntry(
        right_frame,
        placeholder_text="Admin Password",
        show="*",
        width=320,
        height=48,
        corner_radius=10,
        font=("Arial", 14)
    )
    password_entry.pack(pady=10)

    def execute_login():
        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:
            messagebox.showwarning("Missing Credentials", "Please enter both username and password.")
            return

        ensure_server_running()

        try:
            response = api_session.post(
                f"{ADMIN_SERVER_URL}/admin-login",
                json={"username": username, "password": password},
                timeout=5
            )
            try:
                data = response.json()
            except ValueError:
                data = {}
            if not isinstance(data, dict):
                data = {"success": False, "message": "Unexpected response from the local admin server."}

            if response.status_code == 200 and data.get("success"):
                messagebox.showinfo("Authenticated", "Welcome to the Waste Helper VS Code Admin Console!")
                show_dashboard_screen()
            else:
                messagebox.showerror("Access Denied", data.get("message", "Invalid login details."))
        except requests.exceptions.RequestException as e:
            messagebox.showerror(
                "Connection Notice",
                f"Connecting to local admin backend...\nError: {e}\nPlease verify admin_server.py is running on port 5001."
            )

    login_button = ctk.CTkButton(
        right_frame,
        text="SECURE SIGN IN",
        width=320,
        height=48,
        corner_radius=10,
        font=("Arial", 15, "bold"),
        fg_color="#0f766e",
        hover_color="#115e59",
        command=execute_login
    )
    login_button.pack(pady=25)
    username_entry.bind("<Return>", lambda _event: execute_login())
    password_entry.bind("<Return>", lambda _event: execute_login())


def show_dashboard_screen():
    for widget in container.winfo_children():
        widget.destroy()

    top_bar = ctk.CTkFrame(container, fg_color="#0f172a", corner_radius=12, height=60)
    top_bar.pack(fill="x", padx=5, pady=(0, 15))

    title_label = ctk.CTkLabel(
        top_bar,
        text="🛡️ Waste Helper Collector Console | Pilot Area: Mosalehosahalli",
        font=("Arial", 17, "bold"),
        text_color="white"
    )
    title_label.pack(side="left", padx=20, pady=12)

    def change_password():
        current_password = simpledialog.askstring("Change Administrator Password", "Enter current password:", parent=root, show="*")
        if not current_password:
            return

        new_password = simpledialog.askstring("Change Administrator Password", "Enter new password (12+ characters):", parent=root, show="*")
        if not new_password:
            return

        confirm_password = simpledialog.askstring("Change Administrator Password", "Confirm new password:", parent=root, show="*")
        if confirm_password != new_password:
            messagebox.showerror("Password Not Changed", "The new password and confirmation do not match.")
            return

        try:
            response = api_session.post(
                f"{ADMIN_SERVER_URL}/admin-change-password",
                json={"current_password": current_password, "new_password": new_password},
                timeout=5,
            )
            data = response.json()
            if response.status_code == 200 and data.get("success"):
                messagebox.showinfo("Password Changed", "Your administrator password has been changed successfully.")
            else:
                messagebox.showerror("Password Not Changed", data.get("message", "Could not change password."))
        except requests.exceptions.RequestException as exc:
            messagebox.showerror("Password Not Changed", str(exc))

    password_btn = ctk.CTkButton(
        top_bar,
        text="🔑 CHANGE PASSWORD",
        width=150,
        height=34,
        fg_color="#475569",
        hover_color="#334155",
        font=("Arial", 12, "bold"),
        command=change_password,
    )
    password_btn.pack(side="right", padx=5, pady=12)

    def logout():
        try:
            api_session.post(f"{ADMIN_SERVER_URL}/admin-logout", timeout=3)
        except Exception:
            pass
        show_login_screen()

    logout_btn = ctk.CTkButton(
        top_bar,
        text="LOGOUT",
        width=90,
        height=34,
        fg_color="#dc2626",
        hover_color="#b91c1c",
        font=("Arial", 12, "bold"),
        command=logout
    )
    logout_btn.pack(side="right", padx=15, pady=12)

    refresh_btn = ctk.CTkButton(
        top_bar,
        text="🔄 REFRESH",
        width=95,
        height=34,
        fg_color="#16a34a",
        hover_color="#15803d",
        font=("Arial", 12, "bold"),
        command=lambda: load_dashboard_data()
    )
    refresh_btn.pack(side="right", padx=5, pady=12)

    def export_csv_action():
        try:
            res = api_session.get(f"{ADMIN_SERVER_URL}/admin-export-csv", timeout=5)
            if res.status_code == 200:
                data = res.json()
                csv_text = data.get("csv_content", "")
                default_name = data.get("filename", "community_waste_requests.csv")
                save_path = filedialog.asksaveasfilename(
                    defaultextension=".csv",
                    initialfile=default_name,
                    filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
                )
                if save_path:
                    with open(save_path, "w", encoding="utf-8") as f:
                        f.write(csv_text)
                    messagebox.showinfo("Export Successful", f"Saved collection requests CSV to:\n{save_path}")
            else:
                messagebox.showerror("Export Failed", "Could not generate CSV report.")
        except Exception as e:
            messagebox.showerror("Export Error", str(e))

    export_btn = ctk.CTkButton(
        top_bar,
        text="📥 EXPORT CSV",
        width=110,
        height=34,
        fg_color="#0284c7",
        hover_color="#0369a1",
        font=("Arial", 12, "bold"),
        command=export_csv_action
    )
    export_btn.pack(side="right", padx=5, pady=12)

    # KPI Banner Frame
    kpi_frame = ctk.CTkFrame(container, fg_color="white", corner_radius=12)
    kpi_frame.pack(fill="x", padx=5, pady=(0, 10))

    kpi_total = ctk.CTkLabel(kpi_frame, text="Total: 0", font=("Arial", 14, "bold"), text_color="#0f172a")
    kpi_total.pack(side="left", padx=14, pady=12)

    kpi_users = ctk.CTkLabel(kpi_frame, text="👥 Users: 0", font=("Arial", 14, "bold"), text_color="#0f766e")
    kpi_users.pack(side="left", padx=14, pady=12)

    kpi_pending = ctk.CTkLabel(kpi_frame, text="Pending: 0", font=("Arial", 14, "bold"), text_color="#d97706")
    kpi_pending.pack(side="left", padx=18, pady=12)

    kpi_postponed = ctk.CTkLabel(kpi_frame, text="Postponed: 0", font=("Arial", 14, "bold"), text_color="#ea580c")
    kpi_postponed.pack(side="left", padx=18, pady=12)

    kpi_approved = ctk.CTkLabel(kpi_frame, text="Approved: 0", font=("Arial", 14, "bold"), text_color="#2563eb")
    kpi_approved.pack(side="left", padx=18, pady=12)

    kpi_completed = ctk.CTkLabel(kpi_frame, text="Completed: 0", font=("Arial", 14, "bold"), text_color="#16a34a")
    kpi_completed.pack(side="left", padx=18, pady=12)

    analytics_label = ctk.CTkLabel(kpi_frame, text="Wet: 0% | Dry: 0% | Haz: 0%", font=("Arial", 12), text_color="#64748b")
    analytics_label.pack(side="right", padx=20, pady=12)

    # Scrollable area for requests
    scroll_frame = ctk.CTkScrollableFrame(container, fg_color="white", corner_radius=14)
    scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)

    def _extract_error(res, fallback):
        try:
            return res.json().get("message", fallback)
        except ValueError:
            return f"{fallback} (HTTP {res.status_code})"

    def approve_request(item):
        req_id = item["id"]
        dialog = ctk.CTkToplevel(root)
        dialog.title(f"Approve Pickup #{req_id}")
        dialog.geometry("420x270")
        dialog.transient(root)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text=f"Approve Request #{req_id} ({item['waste_type']})",
            font=("Arial", 15, "bold"),
            text_color="#0f172a"
        ).pack(pady=(18, 4))
        ctk.CTkLabel(
            dialog,
            text=f"Resident: {item['name']} • Date: {item['collection_date']}",
            font=("Arial", 12),
            text_color="#475569"
        ).pack(pady=(0, 12))

        ctk.CTkLabel(dialog, text="Scheduled Pickup Time Window:", font=("Arial", 12, "bold")).pack(anchor="w", padx=30)
        time_entry = ctk.CTkEntry(dialog, width=360, height=38, placeholder_text="e.g. 7:00 AM - 9:00 AM")
        time_entry.pack(padx=30, pady=(4, 14))
        time_entry.insert(0, item.get("scheduled_time") or "7:00 AM - 9:00 AM")

        def confirm_approve():
            sched_time = time_entry.get().strip()
            try:
                res = api_session.post(
                    f"{ADMIN_SERVER_URL}/update-request/{req_id}",
                    json={"scheduled_time": sched_time},
                    timeout=8
                )
                if res.status_code == 200:
                    data = res.json()
                    dialog.destroy()
                    messagebox.showinfo("Approved & Notified", data.get("message", f"Request #{req_id} approved!"))
                    load_dashboard_data()
                else:
                    messagebox.showerror("Error", _extract_error(res, "Approval failed."))
            except Exception as e:
                messagebox.showerror("Connection Error", str(e))

        btn_row = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_row.pack(pady=10)
        ctk.CTkButton(btn_row, text="Approve & Send Alert", fg_color="#16a34a", hover_color="#15803d", command=confirm_approve).pack(side="left", padx=6)
        ctk.CTkButton(btn_row, text="Cancel", fg_color="#64748b", hover_color="#475569", command=dialog.destroy).pack(side="left", padx=6)

    def postpone_request_dialog(item):
        req_id = item["id"]
        dialog = ctk.CTkToplevel(root)
        dialog.title(f"Postpone Pickup #{req_id}")
        dialog.geometry("440x360")
        dialog.transient(root)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text=f"Postpone Request #{req_id} ({item['waste_type']})",
            font=("Arial", 15, "bold"),
            text_color="#9a3412"
        ).pack(pady=(16, 4))
        ctk.CTkLabel(
            dialog,
            text=f"Current Date: {item['collection_date']} • Resident: {item['name']}",
            font=("Arial", 12),
            text_color="#475569"
        ).pack(pady=(0, 10))

        ctk.CTkLabel(dialog, text="New Collection Date (YYYY-MM-DD):", font=("Arial", 12, "bold")).pack(anchor="w", padx=30)
        date_entry = ctk.CTkEntry(dialog, width=380, height=36, placeholder_text="YYYY-MM-DD")
        date_entry.pack(padx=30, pady=(4, 10))
        date_entry.insert(0, item.get("suggested_next_date") or item["collection_date"])

        ctk.CTkLabel(dialog, text="Updated Pickup Time Window:", font=("Arial", 12, "bold")).pack(anchor="w", padx=30)
        time_entry = ctk.CTkEntry(dialog, width=380, height=36, placeholder_text="e.g. 8:00 AM - 10:00 AM")
        time_entry.pack(padx=30, pady=(4, 10))
        time_entry.insert(0, item.get("scheduled_time") or "7:00 AM - 9:00 AM")

        ctk.CTkLabel(dialog, text="Reason for Postponement:", font=("Arial", 12, "bold")).pack(anchor="w", padx=30)
        reason_entry = ctk.CTkEntry(dialog, width=380, height=36, placeholder_text="e.g. Route rescheduled / Heavy rain")
        reason_entry.pack(padx=30, pady=(4, 14))
        reason_entry.insert(0, "Rescheduled by administrator.")

        def confirm_postpone():
            try:
                res = api_session.post(
                    f"{ADMIN_SERVER_URL}/postpone-request/{req_id}",
                    json={
                        "new_date": date_entry.get().strip(),
                        "scheduled_time": time_entry.get().strip(),
                        "reason": reason_entry.get().strip()
                    },
                    timeout=8
                )
                if res.status_code == 200:
                    data = res.json()
                    dialog.destroy()
                    messagebox.showinfo("Postponed & Notified", data.get("message", f"Request #{req_id} postponed!"))
                    load_dashboard_data()
                else:
                    messagebox.showerror("Error", _extract_error(res, "Postpone failed."))
            except Exception as e:
                messagebox.showerror("Connection Error", str(e))

        btn_row = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_row.pack(pady=8)
        ctk.CTkButton(btn_row, text="Postpone & Notify User", fg_color="#ea580c", hover_color="#c2410c", command=confirm_postpone).pack(side="left", padx=6)
        ctk.CTkButton(btn_row, text="Cancel", fg_color="#64748b", hover_color="#475569", command=dialog.destroy).pack(side="left", padx=6)

    def update_time_dialog(item):
        req_id = item["id"]
        dialog = ctk.CTkToplevel(root)
        dialog.title(f"Update Pickup Time #{req_id}")
        dialog.geometry("420x250")
        dialog.transient(root)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text=f"Update Pickup Time for #{req_id}",
            font=("Arial", 15, "bold"),
            text_color="#0f172a"
        ).pack(pady=(18, 4))
        ctk.CTkLabel(
            dialog,
            text=f"{item['waste_type']} • Date: {item['collection_date']}",
            font=("Arial", 12),
            text_color="#475569"
        ).pack(pady=(0, 12))

        ctk.CTkLabel(dialog, text="New Pickup Time Window:", font=("Arial", 12, "bold")).pack(anchor="w", padx=30)
        time_entry = ctk.CTkEntry(dialog, width=360, height=38, placeholder_text="e.g. 8:30 AM - 10:30 AM")
        time_entry.pack(padx=30, pady=(4, 14))
        time_entry.insert(0, item.get("scheduled_time") or "7:00 AM - 9:00 AM")

        def confirm_time():
            try:
                res = api_session.post(
                    f"{ADMIN_SERVER_URL}/update-schedule-time/{req_id}",
                    json={"scheduled_time": time_entry.get().strip()},
                    timeout=8
                )
                if res.status_code == 200:
                    data = res.json()
                    dialog.destroy()
                    messagebox.showinfo("Time Updated", data.get("message", "Schedule time updated!"))
                    load_dashboard_data()
                else:
                    messagebox.showerror("Error", _extract_error(res, "Update failed."))
            except Exception as e:
                messagebox.showerror("Connection Error", str(e))

        btn_row = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_row.pack(pady=8)
        ctk.CTkButton(btn_row, text="Save & Notify User", fg_color="#0284c7", hover_color="#0369a1", command=confirm_time).pack(side="left", padx=6)
        ctk.CTkButton(btn_row, text="Cancel", fg_color="#64748b", hover_color="#475569", command=dialog.destroy).pack(side="left", padx=6)

    def open_in_maps(location):
        base_url = "https://www.google.com/maps/search/?api=1"
        webbrowser.open(f"{base_url}&query={quote_plus(str(location))}")

    def load_dashboard_data():
        for w in scroll_frame.winfo_children():
            w.destroy()

        try:
            # Load analytics
            res_a = api_session.get(f"{ADMIN_SERVER_URL}/admin-analytics", timeout=5)
            if res_a.status_code == 200:
                a = res_a.json().get("analytics", {})
                kpi_users.configure(text=f"👥 Users: {a.get('total_residents', 0)}")
                analytics_label.configure(
                    text=f"🌱 Wet: {a.get('wet_pct', 0)}%  |  ♻️ Dry: {a.get('dry_pct', 0)}%  |  ⚠️ Haz: {a.get('haz_pct', 0)}%"
                )

            # Load requests
            res = api_session.get(f"{ADMIN_SERVER_URL}/admin-requests", timeout=5)
            if res.status_code != 200:
                ctk.CTkLabel(scroll_frame, text="Failed to load requests from server.").pack(pady=20)
                return

            reqs = res.json().get("requests", [])
            
            # Update KPI counts
            p_cnt = sum(1 for r in reqs if r["status"] == "Pending")
            pp_cnt = sum(1 for r in reqs if r["status"] == "Postponed")
            a_cnt = sum(1 for r in reqs if r["status"] == "Approved")
            c_cnt = sum(1 for r in reqs if r["status"] == "Completed")

            kpi_total.configure(text=f"Total: {len(reqs)}")
            kpi_pending.configure(text=f"⏳ Pending: {p_cnt}")
            kpi_postponed.configure(text=f"🗓️ Postponed: {pp_cnt}")
            kpi_approved.configure(text=f"🚚 Approved: {a_cnt}")
            kpi_completed.configure(text=f"✅ Completed: {c_cnt}")

            if not reqs:
                ctk.CTkLabel(scroll_frame, text="No collection requests submitted yet.", font=("Arial", 14)).pack(pady=40)
                return

            # Header row
            header_row = ctk.CTkFrame(scroll_frame, fg_color="#f1f5f9", height=42, corner_radius=8)
            header_row.pack(fill="x", padx=10, pady=5)

            ctk.CTkLabel(header_row, text="ID", width=40, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Resident", width=115, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Phone", width=95, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Waste Type", width=115, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Pickup Location", width=230, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Date & Time", width=150, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Source", width=95, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Status", width=85, font=("Arial", 12, "bold")).pack(side="left", padx=4)
            ctk.CTkLabel(header_row, text="Actions", width=165, font=("Arial", 12, "bold")).pack(side="right", padx=12)

            for item in reqs:
                row = ctk.CTkFrame(scroll_frame, fg_color="#fafaf9", corner_radius=8)
                row.pack(fill="x", padx=10, pady=4)

                ctk.CTkLabel(row, text=f"#{item['id']}", width=40).pack(side="left", padx=4, pady=8)
                ctk.CTkLabel(row, text=item['name'][:16], width=115, anchor="w").pack(side="left", padx=4)
                ctk.CTkLabel(row, text=item['phone'], width=95, anchor="w").pack(side="left", padx=4)
                ctk.CTkLabel(row, text=item['waste_type'], width=115, font=("Arial", 12, "bold"), text_color="#15803d", anchor="w").pack(side="left", padx=4)

                lat = item.get('latitude')
                lng = item.get('longitude')
                loc_acc = item.get('location_accuracy')
                location_label = item.get('formatted_address') or item.get('location_label') or ''
                address_text = item.get('address') or ''
                if lat is not None and lng is not None:
                    acc_note = f" (±{round(float(loc_acc))}m)" if loc_acc is not None else ""
                    location_text = f"📍 {float(lat):.5f}, {float(lng):.5f}{acc_note}"
                    if location_label:
                        location_text += f"\n{location_label[:42]}"
                    maps_url = item.get('maps_url') or f"https://www.google.com/maps?q={lat},{lng}"
                else:
                    display_addr = location_label or address_text or 'Registered Address'
                    location_text = f"🏠 {display_addr[:42]}"
                    maps_url = (
                        f"https://www.google.com/maps/search/?api=1&query={quote_plus(display_addr)}"
                        if display_addr != 'Registered Address' else ""
                    )

                location_button = ctk.CTkButton(
                    row,
                    text=location_text,
                    width=230,
                    height=46,
                    fg_color="#ecfdf5" if maps_url else "#f1f5f9",
                    hover_color="#d1fae5" if maps_url else "#e2e8f0",
                    text_color="#166534" if maps_url else "#475569",
                    font=("Arial", 10),
                    command=(lambda url=maps_url: webbrowser.open(url)) if maps_url else None
                )
                location_button.pack(side="left", padx=4, pady=5)

                sched_time = item.get("scheduled_time") or ""
                prev_date = item.get("previous_date") or ""
                date_display = f"{item['collection_date']}\n⏰ {sched_time}"
                if prev_date:
                    date_display += f"\n(was {prev_date})"
                ctk.CTkLabel(row, text=date_display, width=150, font=("Arial", 11), justify="left", anchor="w").pack(side="left", padx=4)

                src_text = "⚡ Offline" if item.get("sync_source") == "offline_buffer" else "Direct Cloud"
                src_color = "#d97706" if item.get("sync_source") == "offline_buffer" else "#64748b"
                ctk.CTkLabel(row, text=src_text, width=95, font=("Arial", 11), text_color=src_color).pack(side="left", padx=4)

                status_val = item['status']
                status_color = (
                    "#d97706" if status_val == "Pending"
                    else ("#ea580c" if status_val == "Postponed"
                          else ("#2563eb" if status_val == "Approved" else "#16a34a"))
                )
                ctk.CTkLabel(row, text=status_val, width=85, font=("Arial", 12, "bold"), text_color=status_color).pack(side="left", padx=4)

                action_box = ctk.CTkFrame(row, fg_color="transparent", width=165)
                action_box.pack(side="right", padx=10, pady=6)

                if status_val in ("Pending", "Postponed"):
                    ctk.CTkButton(
                        action_box,
                        text="Approve",
                        width=76,
                        height=28,
                        fg_color="#16a34a",
                        hover_color="#15803d",
                        font=("Arial", 11, "bold"),
                        command=lambda it=item: approve_request(it)
                    ).pack(side="left", padx=3)
                    ctk.CTkButton(
                        action_box,
                        text="Postpone",
                        width=78,
                        height=28,
                        fg_color="#ea580c",
                        hover_color="#c2410c",
                        font=("Arial", 11, "bold"),
                        command=lambda it=item: postpone_request_dialog(it)
                    ).pack(side="left", padx=3)
                elif status_val == "Approved":
                    ctk.CTkButton(
                        action_box,
                        text="Set Time",
                        width=76,
                        height=28,
                        fg_color="#0284c7",
                        hover_color="#0369a1",
                        font=("Arial", 11, "bold"),
                        command=lambda it=item: update_time_dialog(it)
                    ).pack(side="left", padx=3)
                    ctk.CTkButton(
                        action_box,
                        text="Postpone",
                        width=78,
                        height=28,
                        fg_color="#ea580c",
                        hover_color="#c2410c",
                        font=("Arial", 11, "bold"),
                        command=lambda it=item: postpone_request_dialog(it)
                    ).pack(side="left", padx=3)
                else:
                    ctk.CTkLabel(action_box, text="—", width=155).pack()

        except Exception as e:
            ctk.CTkLabel(scroll_frame, text=f"Error loading dashboard: {e}", text_color="red").pack(pady=20)

    load_dashboard_data()

    pilot_notice = ctk.CTkFrame(container, fg_color="#ecfeff", corner_radius=10)
    pilot_notice.pack(fill="x", padx=5, pady=(0, 10))
    ctk.CTkLabel(
        pilot_notice,
        text="Trial assignment: Mosalehosahalli / MH Halli  •  Collector coverage will expand to more localities soon",
        font=("Arial", 12, "bold"),
        text_color="#155e75"
    ).pack(padx=16, pady=10)


# Start with Login screen
show_login_screen()

def on_close():
    global server_process
    if server_process:
        try:
            server_process.terminate()
        except Exception:
            pass
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)

if __name__ == "__main__":
    root.mainloop()
