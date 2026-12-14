# Waste Helper

## Local development

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set all secrets. Flask does not load `.env` automatically; set variables in the shell or run with an environment loader.
4. Initialize/migrate SQLite automatically by starting the app.
5. Start the resident app: `python app.py` (development) or double-click `start_app.bat` on Windows, or run `waitress-serve --listen=127.0.0.1:5000 app:app`.
6. Open `http://localhost:5000` only for local development.

Browser geolocation requires HTTPS or `localhost`. Ordinary remote HTTP origins will not provide accurate GPS permissions.

## Google Maps & GPS Setup

1. Create a project in Google Cloud Console and **enable billing** (Google Maps Platform requires billing configuration and may incur usage charges beyond free-tier credits; it is not permanently free).
2. Enable **Maps JavaScript API**, **Geocoding API**, and **Places API**.
3. Create an API key and restrict it by **HTTP referrer** (e.g., `http://localhost:5000/*` and your production domain) and by APIs enabled.
4. Set `GOOGLE_MAPS_API_KEY=your-key-here` in `.env` (or your environment).
5. If `GOOGLE_MAPS_API_KEY` is omitted or offline, the app gracefully falls back to an interactive OpenStreetMap / offline pin grid without crashing.

## Environment variables

- `SECRET_KEY`: required resident-session secret.
- `ADMIN_SESSION_SECRET`: required desktop-admin session secret.
- `ADMIN_USERNAME`: administrator username.
- `ADMIN_PASSWORD_HASH`: Werkzeug-compatible password hash. Generate with `python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('a-long-random-password'))"`.
- `ADMIN_DESKTOP_CLIENT_TOKEN`: random shared token for the desktop console and loopback server.
- `SESSION_COOKIE_SECURE=true` for HTTPS deployments.
- `APP_ENV=production` enables production secret checks.
- Optional `GEMINI_API_KEY`, `OPENAI_API_KEY`, `CLAUDE_API_KEY`, and `GOOGLE_MAPS_API_KEY`.

Do not place API keys or password hashes into templates or JavaScript. The Google Maps key, if used, should be restricted by HTTP referrer and APIs enabled.

## Desktop administrator

Set `ADMIN_DESKTOP_CLIENT_TOKEN` and `ADMIN_PASSWORD_HASH` before starting `python admin_desktop.py`. The admin API binds only to `127.0.0.1:5001`; public browser admin routes remain disabled.

## Database and backups

SQLite is sufficient for small deployments, but PostgreSQL is recommended for concurrent/high-availability production use. Back up `database/waste_management.db` after stopping writes: `Copy-Item database/waste_management.db database/waste_management.backup.db`. Restore by stopping the app, replacing the database file, and restarting. Test restoration in a copy. Startup performs additive SQLite migrations and does not delete existing columns.

## HTTPS/deployment

Recommended: TLS reverse proxy (IIS, Caddy, or Nginx) to Waitress/Gunicorn. Set `SESSION_COOKIE_SECURE=true`, use an HTTPS origin, and configure correct proxy headers. Linux: `gunicorn --bind 0.0.0.0:$PORT app:app`; Windows: `waitress-serve --listen=0.0.0.0:5000 app:app`.

## Local AI (recommended)

EcoBot is offline-first and can use a local [Ollama](https://ollama.com/) model for material-specific answers:

1. Install Ollama and start it locally.
2. Pull a model, for example: `ollama pull llama3.2`.
3. Set `AI_PROVIDER=local`, `LOCAL_AI_URL=http://127.0.0.1:11434`, and optionally `LOCAL_AI_MODEL=llama3.2`.
4. Restart the app. If Ollama is unavailable or no model is configured, EcoBot automatically uses the built-in local waste-classification engine.

`AI_PROVIDER=hybrid` tries local Ollama, then configured cloud providers, then the built-in engine. Cloud keys are optional and remain server-side.

## Architecture & Future Mobile-App API Reference

The backend is cleanly separated from templates so a future mobile client can reuse all core services without rebuilding business logic:

- `app.py`: Resident web routes & JSON REST API endpoints
- `database.py`: SQLite schema, safe migrations, user/request persistence, 30-day completed retention
- `ai_service.py`: Local-first waste expert system, multilingual NLU, optional Ollama/cloud routing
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
| `/api/chat` | `POST` | Optional Session | Smart conversational AI & app-aware guidance |
| `/api/classify` | `GET` | Public | Single-item waste classification (`?item=...&lang=en`) |
| `/api/search` | `GET` | Public | Unified waste search (`?q=...&lang=en`) |
| `/api/classify-image` | `POST` | Public | Image/filename waste classification |
| `/request` | `POST` | Session + CSRF | Submit collection request with GPS & `formatted_address` |
| `/api/sync-requests` | `POST` | Session + CSRF | Batch-sync offline-buffered requests (idempotent via `client_uuid`) |
| `/api/notifications` | `GET` | Session | Fetch notifications & trigger auto-postpone check |
| `/api/notifications/mark-read` | `POST` | Session + CSRF | Mark notifications as read |
