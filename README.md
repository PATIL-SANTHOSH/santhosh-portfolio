# Santhosh Patil — Portfolio

A full-stack personal portfolio for an AI/ML engineer.

## Architecture
- `frontend/`: React + Vite + Tailwind CSS portfolio and admin interface
- `backend/`: FastAPI REST API
- Supabase: PostgreSQL, authentication and object storage

## Local development
### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Copy each `.env.example` to `.env` and fill in your own credentials. Never commit secrets.

## Current status
Foundation and interface scaffold. Supabase-backed CRUD and production authentication require project configuration.
