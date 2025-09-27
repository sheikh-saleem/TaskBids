# TaskBid — Micro Task Marketplace for $10 Gigs

TaskBid is a web platform where buyers post $10 micro-tasks and sellers bid to complete them. Real card payments are processed via Stripe, with a $1 platform fee deducted per transaction.

## Tech Stack
- Backend: Django + DRF + JWT (SimpleJWT), MongoDB (djongo), Stripe
- Frontend: React (Vite), Stripe Elements
- Deploy: Docker + Gunicorn (backend); cloud-ready for Render/Heroku/Cloud Run

## Monorepo Structure
- `backend/` — Django REST API (MongoDB, Stripe)
- `frontend/` — React app (buyer/seller dashboards)

## Environment Variables (.env)
Copy `.env.example` to `.env` and adjust values:

```
SECRET_KEY=change-me
DEBUG=1
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000

# MongoDB
MONGODB_URI=mongodb://localhost:27017
MONGO_DB_NAME=taskbid

# Stripe
STRIPE_SECRET_KEY=sk_test_xxx
STRIPE_WEBHOOK_SECRET=whsec_xxx

# Frontend
FRONTEND_URL=http://localhost:5173
```

## Backend: Setup & Run
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cp .env.example .env

# MongoDB should be running locally or set MONGODB_URI to your cluster

# Django migrations
python backend/manage.py makemigrations
python backend/manage.py migrate

# Create superuser (optional)
python backend/manage.py createsuperuser

# Run API
python backend/manage.py runserver 0.0.0.0:8000
```

API base URL (dev): `http://localhost:8000/`

Key endpoints:
- `POST /api/auth/register/` — Register as buyer or seller
- `POST /api/auth/token/` — Obtain JWT access/refresh
- `GET  /api/auth/me/` — Current user profile
- `GET/POST /api/tasks/` — List open or create tasks (buyer)
- `POST /api/bids/` — Place bid (seller)
- `POST /api/bids/{id}/accept/` — Accept a bid (buyer)
- `POST /api/payments/create-intent/` — Stripe PaymentIntent for accepted bid
- `POST /api/payments/webhook/` — Stripe webhook handler

## Frontend: Setup & Run (after scaffold)
```
cd frontend
npm install
npm run dev
```

Set `VITE_API_URL=http://localhost:8000` and `VITE_STRIPE_PK=pk_test_xxx` in `frontend/.env`.

## Deployment
- `backend/Dockerfile` and `backend/Procfile` included for container and Heroku-style deploy.
- Provide environment variables in your platform.

## Notes
- Payments are processed in Stripe Test Mode by default. Use test cards like `4242 4242 4242 4242`.
- Platform fee logic: $1 fee is computed server-side; Stripe collects the full $10; we record $1 fee and $9 net internally.
