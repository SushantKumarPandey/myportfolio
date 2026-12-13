# Portfolio Fullstack — Sushant Kumar Pandey

Production-style fullstack portfolio: Vue.js + TypeScript + Vite + Tailwind CSS frontend,
FastAPI + SQLAlchemy + Alembic + PostgreSQL backend, Docker Compose for local development.

## Architecture
```
Browser
  │  HTTPS
  ▼
Frontend (Vue 3 + TypeScript + Vite + Tailwind CSS, Pinia)
  components/ views/ stores/ services/ data/
  │  REST /api/*  (Vite proxy in dev, reverse proxy in prod)
  ▼
Backend (FastAPI + Pydantic)
  api/ (routers) → services/ (business logic) → db/ (SQLAlchemy session)
  models/ (ORM)  schemas/ (request/response DTOs)  core/ (config, security)
  │
  ▼
PostgreSQL (projects, experience, skills, chat_messages, contact_requests)
```
AI chat: local retrieval over seeded portfolio data (no external API key, no hallucinated facts).
A real LLM/image provider can later be added behind `backend/app/services/chat_service.py`
with keys only in backend environment variables — never in the frontend.

## Run locally
```bash
cp .env.example .env
docker compose up --build
# Frontend http://localhost:5173   Backend http://localhost:8000/docs
```
Without Docker: backend `uvicorn app.main:app --reload` (needs PostgreSQL or set
DATABASE_URL to sqlite for a quick smoke test), frontend `npm install && npm run dev`.

## Database
Alembic migrations in `backend/alembic/`. Seed confirmed profile data:
`python -m app.db.seed` (idempotent).

## Tests
`cd backend && pytest`
