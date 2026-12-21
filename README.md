# Santhosh Patil — AI Engineering Portfolio

A responsive, dark-themed personal portfolio with a public project showcase and a private content-management area.

## Stack
- **Frontend:** React, Vite, Tailwind CSS, React Router
- **API:** FastAPI (Python)
- **Data and identity:** Supabase PostgreSQL + Supabase Auth
- **Hosting:** Vercel (frontend) and Render (API)

## Repository layout
- `frontend/` — public portfolio and protected admin interface
- `backend/` — REST API, admin authorization and Supabase access
- `backend/supabase/schema.sql` — database schema and row-level security policies
- `render.yaml` — Render service blueprint
- `frontend/vercel.json` — SPA route fallback for Vercel

## Supabase setup
1. Create a Supabase project.
2. Open **SQL Editor** and run the complete contents of `backend/supabase/schema.sql`.
3. Run `backend/supabase/seed.sql` to insert starter categories, skills, profile content and sample projects. The project links are intentionally blank until real URLs are added.
4. In **Authentication → Users**, create the administrator login.
5. Copy that user's UUID. It is the value for backend `ADMIN_USER_ID`.
5. Keep the Supabase **service_role** key private. It belongs only in the backend environment, never in frontend variables or source control.

## Environment variables

### Frontend — `frontend/.env`
Copy `frontend/.env.example` and set:

| Variable | Purpose |
| --- | --- |
| `VITE_SUPABASE_URL` | Supabase project URL |
| `VITE_SUPABASE_ANON_KEY` | Supabase publishable/anon key |
| `VITE_API_BASE_URL` | Deployed API origin, e.g. your Render service URL (no trailing slash) |

### Backend — `backend/.env`
Copy `backend/.env.example` and set:

| Variable | Purpose |
| --- | --- |
| `SUPABASE_URL` | Same Supabase project URL |
| `SUPABASE_SERVICE_ROLE_KEY` | Private service-role key |
| `ADMIN_USER_ID` | UUID of the administrator Auth user |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins, including the Vercel production URL |

Never commit either `.env` file or share service-role credentials.

## Run locally

### API
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

The Vite development server runs the frontend. Set `VITE_API_BASE_URL` to the local API origin if the frontend and API use different origins.

## Deployment
1. Deploy the API on Render using the repository's `render.yaml`. Add the backend environment variables in Render.
2. Deploy `frontend/` as the Vercel project root. Add the three frontend environment variables in Vercel.
3. Set backend `CORS_ORIGINS` to the exact Vercel origin, then redeploy the API.
4. Sign in at `/admin/login` using the Supabase administrator account.
5. Update the profile's public email and social links, then add real project repository/demo URLs and screenshots as available. Starter content is inserted by `seed.sql`; use the admin dashboard to edit it.

## Admin capabilities
- Supabase-authenticated admin login with backend-side admin UUID authorization
- Create, edit, publish/draft and delete projects
- Manage project categories and skill groups
- Update public profile and links
- Read, mark and delete contact messages

## Database starter data
`backend/supabase/seed.sql` is safe to re-run for categories and projects by their unique slugs. It inserts the starter skills and only creates a profile row when none exists. Edit the starter project descriptions and profile from the admin dashboard before treating them as final public content.

## Verification
GitHub Actions runs a frontend production build and Python backend compile check for pushes and pull requests. A successful CI run verifies those checks; it does not replace configuring Supabase or testing the deployed services end-to-end.

## Current limitations before launch
- Real Supabase project credentials and administrator UUID must be configured in hosting environments.
- Replace the sample email and social/profile details with confirmed public contact information.
- Add production abuse protection (rate limiting and CAPTCHA or equivalent) to the public contact endpoint before sharing the site widely.
- Add real repository/demo links and project screenshots where available. Sample projects intentionally do not contain fabricated URLs.
