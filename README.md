# Santhosh Portfolio

Personal portfolio website with a React/Vite frontend, FastAPI backend, Supabase database and Supabase Auth-protected admin workspace.

## Project structure

- `frontend/` — React, Vite and Supabase Auth client
- `backend/` — FastAPI API and Supabase server client
- `render.yaml` — Render backend service blueprint

## Local development

### 1. Backend

Use Python 3.11 or newer (Python 3.12 is a safe default for the Supabase dependency set).

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Fill in `backend/.env`:

- `SUPABASE_URL`: Project URL from Supabase Project Settings → API
- `SUPABASE_SERVICE_ROLE_KEY`: server-only service-role key from Supabase Project Settings → API
- `ADMIN_USER_ID`: UUID of the administrator from Supabase → Authentication → Users
- `CORS_ORIGINS`: comma-separated frontend origins, e.g. `http://localhost:5173`

Never put the service-role key in the frontend or commit the real `.env` file.

Start the API from the `backend` directory:

```powershell
python -m uvicorn app.main:app --reload
```

API health: http://127.0.0.1:8000/api/health  
API documentation: http://127.0.0.1:8000/docs

### 2. Frontend

In a second terminal:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Set the frontend `.env` values:

- `VITE_API_BASE_URL=http://localhost:8000`
- `VITE_SUPABASE_URL`: same Supabase project URL
- `VITE_SUPABASE_ANON_KEY`: publishable/anon key only; never use the service-role key

Open the Vite URL printed in the terminal (normally http://localhost:5173).

## Admin access

1. Create the administrator account in Supabase Authentication → Users (or use the existing account).
2. Copy that user's UUID into backend `ADMIN_USER_ID`.
3. Configure the frontend Supabase URL and anon key.
4. Configure backend Supabase URL and service-role key.
5. Restart the backend after changing environment variables.
6. Sign in at `/admin/login` with the same Supabase account.

The frontend checks `GET /api/admin/me` after sign-in. The backend validates the Supabase access token and compares the verified user UUID with `ADMIN_USER_ID`. A logged-in non-admin user cannot access the admin workspace or protected write endpoints.

## Deployment

For Render, set the environment variables shown in `render.yaml`. Set `CORS_ORIGINS` to the exact deployed frontend origin(s), comma-separated. For the frontend host, set `VITE_API_BASE_URL` to the deployed backend URL and set the Supabase URL and anon key. Vite environment variables are embedded at build time, so redeploy the frontend after changing them.

## Troubleshooting

- **Supabase import error:** activate the intended backend virtual environment and run `python -m pip install -r requirements.txt`; check for a local file or folder named `supabase.py` or `supabase` that could shadow the installed package.
- **Admin access not configured (503):** set `ADMIN_USER_ID` to the exact Supabase Auth user UUID in the backend environment.
- **Admin access forbidden (403):** sign in with the Supabase account whose UUID matches `ADMIN_USER_ID`.
- **CORS error:** add the exact frontend origin (scheme + host + port) to backend `CORS_ORIGINS`.
- **Frontend API requests fail after deployment:** set `VITE_API_BASE_URL` to the backend's public URL and rebuild/redeploy the frontend.

## Security notes

- Do not commit `.env`, API keys, access tokens, database passwords or service-role keys.
- Keep the Supabase service-role key exclusively in the backend environment.
- Use only the Supabase anon/publishable key in the browser.
