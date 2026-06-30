# VulnShop

WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

VulnShop is a deliberately vulnerable full-stack training application for local SAST, secret scanning, dependency scanning, IaC scanning, and configuration scanning.

This repository contains fake placeholder secrets and intentionally insecure code. It must never be deployed to production.

## Stack

- Frontend: React + TypeScript
- Backend: FastAPI
- Database: SQLite
- Local orchestration: Docker Compose

## Local Run

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

```bash
cd frontend
npm install
npm start
```

## Scanner Targets

- Secret detection: `backend/app/config.py`, `.env.example`, `configs/`, `secrets/`
- Dependency scanning: `requirements.txt`, `frontend/package.json`, `frontend/package-lock.json`, `poetry.lock`, `go.sum`
- IaC scanning: `Dockerfile`, `docker-compose.yml`, `k8s/`, `terraform/`, `.github/workflows/`
- SAST: `backend/app/routes/`, `backend/app/services/`, `frontend/src/`

## Safety

Every insecure section is marked with `INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING`. All credentials are fake placeholders.
