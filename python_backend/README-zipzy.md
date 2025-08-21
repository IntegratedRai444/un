# Zipzy — The Remote Delivery Superapp (Backend)

Zipzy is a modular delivery platform built like a coding framework.
This backend provides the Zipzy API mounted under `/zipzy` within the existing FastAPI app.

## Quickstart

1. Create a venv and install dependencies:

```bash
cd /workspace/python_backend
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

2. Run the server:

```bash
python run.py
```

3. Open docs:

- Swagger: http://localhost:8000/docs
- Zipzy health: http://localhost:8000/zipzy/health

## Configuration

- `ZIPZY_DATABASE_URL` (default: `sqlite:///./zipzy.db`)

## Endpoints (MVP)

- `GET /zipzy/health`
- `GET /zipzy/categories/`
- `GET /zipzy/vendors/`
- `POST /zipzy/vendors/`
- `GET /zipzy/items/`
- `POST /zipzy/items/`
- `GET /zipzy/orders/`
- `POST /zipzy/orders/`
- `GET /zipzy/deliveries/`
- `POST /zipzy/deliveries/`
- `GET /zipzy/gamification/`

## Notes

- Built with FastAPI + SQLModel.
- SQLite by default; switch to Postgres/MySQL with `ZIPZY_DATABASE_URL`.