# ScamShield

ScamShield is a full-stack fake job and scam detection platform with a Django REST backend and a React frontend. It combines a trainable TF-IDF + Logistic Regression classifier, rule-based checks, and domain verification to generate a fraud score with explanations.

## What is included

- Django REST API with JWT auth and `User` / `Admin` roles
- `POST /api/v1/analyze-job/` endpoint
- Trainable TF-IDF + Logistic Regression baseline classifier with saved artifacts
- Rule-based checks for payment, urgency, salary, and suspicious language
- Domain verification for free-email and mismatch detection
- PostgreSQL + Redis-ready setup with SQLite/LocMem fallback for quick local use
- React dashboard for registration, login, analysis, and history
- Docker and `docker-compose` support

## Project structure

- `backend/`: Django backend
- `frontend/`: React frontend
- `docker-compose.yml`: full local stack

## Run locally without Docker

### Backend

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py train_scam_model
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

### Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open `http://127.0.0.1:5173`

## Run with Docker

```powershell
docker compose up --build
```

Open:

- Frontend: `http://127.0.0.1:5173`
- Backend: `http://127.0.0.1:8000`

## Main API endpoints

- `POST /api/v1/auth/register/`
- `POST /api/v1/auth/login/`
- `POST /api/v1/auth/refresh/`
- `GET /api/v1/auth/me/`
- `POST /api/v1/analyze-job/`
- `GET /api/v1/job-checks/`
- `POST /api/v1/reports/`

Versionless aliases are also available under `/api/...`, including `POST /api/analyze-job/`.

## Example request

```json
{
  "job_description": "Urgent hiring. Pay registration fee before joining. Earn 500000 per month.",
  "company_name": "Bright Future Careers",
  "email": "brightfuturejobs@gmail.com",
  "url": "https://brightfuturecareers.example"
}
```

## Example response

```json
{
  "fraud_score": 82,
  "risk_level": "High",
  "flags": [
    "Requests payment",
    "Unrealistic salary"
  ],
  "explanation": "This job contains multiple scam indicators across language patterns, rule-based checks, and domain validation."
}
```
