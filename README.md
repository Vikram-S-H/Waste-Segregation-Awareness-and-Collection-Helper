# Waste Helper

## Local development

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set the secrets you need. `config.py` loads the project `.env` file automatically.
4. Initialize/migrate SQLite automatically by starting the app.
5. Start the resident app: `python app.py` (development), double-click `start_app.bat` on Windows, or run `waitress-serve --listen=127.0.0.1:5000 app:app`.
6. Open `http://127.0.0.1:5000` for the resident site. Open `http://127.0.0.1:5000/admin` for the browser-based administrator login and dashboard. Keep the resident app running; the desktop console is not required for browser access.

Browser geolocation requires HTTPS or `localhost`. Ordinary remote HTTP origins will not provide accurate GPS permissions.

## Google Maps & GPS Setup

1. Create a project in Google Cloud Console and **enable billing** (Google Maps Platform requires billing configuration and may incur usage charges beyond free-tier credits; it is not permanently free).
2. Enable **Maps JavaScript API**, **Geocoding API**, and **Places API**.
3. Create an API key and restrict it by **HTTP referrer** (e.g., `http://localhost:5000/*` and your production domain) and by APIs enabled.
4. Set `GOOGLE_MAPS_API_KEY=your-key-here` in `.env` (or your environment).
5. For a zero-cost setup, leave `GOOGLE_MAPS_API_KEY` empty. The app falls back to OpenStreetMap / an offline pin grid. Only configure Google Maps if you understand its billing and usage terms.

## Environment variables

- `SECRET_KEY`: required resident-session secret.
- `ADMIN_SESSION_SECRET`: required in production for secure server-side administrator session signing.
- `ADMIN_USERNAME`: administrator username.
- `ADMIN_PASSWORD_HASH`: Werkzeug-compatible password hash. Leave it blank locally to use the bundled `.admin_password.hash`; set a real hash in production. Generate one with `python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('a-long-random-password'))"`.
- `ADMIN_DESKTOP_CLIENT_TOKEN`: random shared token for the desktop console and loopback server.
- `SESSION_COOKIE_SECURE=true` for HTTPS deployments.
- `DATABASE_PATH`: optional absolute path to the SQLite database file, useful when a hosting provider supplies persistent storage.
- `APP_ENV=production` enables production secret checks.
- Optional `GOOGLE_MAPS_API_KEY` (Google Maps may require billing; the map has a fallback when no key is configured).

Do not place API keys or password hashes into templates or JavaScript. The Google Maps key, if used, should be restricted by HTTP referrer and APIs enabled.

## Privacy and repository safety

The local project database and `.admin_password.hash` are private. The database contains resident records and contact/location details; the password file contains an administrator password hash. Keep this ZIP private and do not commit either file to a public repository. The `.gitignore` excludes future database and secret files. If an existing Git repository already tracks the database, run `git rm --cached database/waste_management.db` before pushing (this keeps the local file but removes it from Git tracking). Rotate the administrator password if this project archive has been shared outside your trusted devices.

## Browser administrator

The browser admin portal is served by the resident app at `/admin`. It uses the existing administrator login and dashboard templates. Use the dashboard's **Change Password** button to update the admin password; the new Werkzeug hash is stored in the git-ignored `.admin_password.override.hash` file and takes precedence over the configured hash. If no override exists, credentials come from `ADMIN_USERNAME` and `ADMIN_PASSWORD_HASH` (or the local `.admin_password.hash` fallback). Do not commit the hash or share the password. Admin login uses CSRF validation, a database-backed five-attempt source-IP lockout, a one-hour session lifetime, and CSRF-protected POST logout. For HTTPS deployments, set `SESSION_COOKIE_SECURE=true`.

## Optional VS Code desktop administrator

The separate desktop console and its API remain available if needed. The API binds only to `127.0.0.1:5001` and requires `ADMIN_DESKTOP_CLIENT_TOKEN`; it is not needed to open the browser portal at `/admin`.

## Database and backups

SQLite is sufficient for local development and small single-instance use. `DATABASE_PATH` can point to a mounted persistent volume. The current application uses SQLite directly; it does not yet include a PostgreSQL adapter. Back up `database/waste_management.db` after stopping writes: `Copy-Item database/waste_management.db database/waste_management.backup.db`. Restore by stopping the app, replacing the database file, and restarting. Test restoration in a copy. Startup performs additive SQLite migrations and does not delete existing columns.

## Free Render deployment

A starter Render Blueprint is included in `render.yaml`. Connect the repository to Render and deploy the Blueprint. When prompted, provide `ADMIN_PASSWORD_HASH` as a secret environment variable. Generate a Werkzeug hash locally with:

```powershell
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('YourStrongAdminPassword'))"
```

The free web service may sleep when idle and take time to wake. Its filesystem is ephemeral, so the default SQLite database is **not durable on Render Free** and resident records can be lost after a restart or redeploy. The application supports `DATABASE_PATH` so a host that provides a persistent volume can store the SQLite file there; Render persistent disks are not included in the free plan. Do not treat this free deployment as production storage for real resident records.

For local development, leave `DATABASE_PATH` unset to keep using `database/waste_management.db`.

## HTTPS/deployment

Recommended: TLS reverse proxy (IIS, Caddy, or Nginx) to Waitress/Gunicorn. Set `SESSION_COOKIE_SECURE=true`, use an HTTPS origin, and configure correct proxy headers. Linux: `gunicorn --bind 0.0.0.0:$PORT app:app`; Windows: `waitress-serve --listen=0.0.0.0:5000 app:app`.

## Free rule-based waste assistant (no API key)

The built-in assistant in `ai_service.py` uses a local Python rules and knowledge catalogue. It works without external model services, API keys, model downloads, or an AI subscription. It supports English, Hindi, and Kannada for common waste items, disposal guidance, greetings, and the project's configured collection schedules. Unknown items trigger a clarification question rather than a guessed classification.

This is a rule-based expert helper, not a generative language model. It cannot reliably classify every novel item or understand arbitrary open-ended questions. Image pixels are not analysed; the optional image endpoint can only provide a suggestion when the filename itself contains a recognized waste-item name. Users should enter the item name or material for reliable text-based guidance.

## Architecture & Future Mobile-App API Reference

The backend is cleanly separated from templates so a future mobile client can reuse all core services without rebuilding business logic:

- `app.py`: Resident web routes & JSON REST API endpoints
- `database.py`: SQLite schema, safe migrations, user/request persistence, 30-day completed retention
- `ai_service.py`: Multilingual deterministic rule-based waste assistant and classification guidance
- `security.py`: PBKDF2 password hashing, CSRF validation, username & password strength policies
- `config.py`: Environment & `.env` loader (no hardcoded secrets)
- `admin_server.py` & `admin_desktop.py`: Isolated loopback admin API (`127.0.0.1:5001`) & desktop console

### Resident JSON API Endpoints

| Endpoint | Method | Auth | Purpose |
|---|---|---|---|
| `/api/health` | `GET` | Public | Service & database health check |
| `/api/ping` | `GET` | Public | Connectivity heartbeat for offline sync |
| `/api/session-state` | `GET` | Session | Authenticated state & CSRF token |
| `/api/register-check` | `GET` | Public | Live username, name, phone availability |
| `/api/chat` | `POST` | Optional Session | Rule-based conversation & app-aware waste guidance |
| `/api/classify` | `GET` | Public | Single-item waste classification (`?item=...&lang=en`) |
| `/api/search` | `GET` | Public | Unified waste search (`?q=...&lang=en`) |
| `/api/classify-image` | `POST` | Public | Filename-based suggestion only; uploaded image pixels are not analysed |
| `/request` | `POST` | Session + CSRF | Submit collection request with GPS & `formatted_address` |
| `/api/sync-requests` | `POST` | Session + CSRF | Batch-sync offline-buffered requests (idempotent via `client_uuid`) |
| `/api/notifications` | `GET` | Session | Fetch notifications & trigger auto-postpone check |
| `/api/notifications/mark-read` | `POST` | Session + CSRF | Mark notifications as read |


## Email OTP setup (free Gmail SMTP)

Email verification, forgot-password OTP, change-password OTP, and legacy-account email verification use Gmail SMTP directly (Python standard library; no paid email API). To enable delivery locally:

1. Copy `.env.example` to `.env` in the project root.
2. Enable Google 2-Step Verification on a dedicated Gmail account.
3. Create a Google App Password and put it in `MAIL_APP_PASSWORD` (remove spaces).
4. Set `MAIL_USERNAME` and `MAIL_DEFAULT_SENDER` to that Gmail address. Keep `.env` private; it is ignored by Git.
5. Replace the `SECRET_KEY` placeholder in `.env` with a long random secret and keep it stable between restarts (sessions and OTP challenges rely on it).
6. Restart Flask. OTP codes expire in 10 minutes; incorrect attempts and resend requests are limited.

The Gmail account's sending limits and Google's anti-abuse rules still apply. Public hosting must allow outbound SMTP to `smtp.gmail.com` on port 587 (or 465). The application will display a configuration/delivery error if SMTP is not set up; email OTP cannot be delivered until valid Gmail settings are provided.

## Feedback workflow

Residents can submit feedback in their dashboard. The admin can mark each item as viewed (which creates an in-app user notification) and send a response. Residents can see the viewed confirmation and admin response in their dashboard.
