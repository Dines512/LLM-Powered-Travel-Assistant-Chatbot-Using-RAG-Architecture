# Deployment Guide

## Local run (recommended for development)

1. `uvicorn backend_main:app --reload --host 0.0.0.0 --port 8000`
2. `streamlit run frontend_app.py`

## Deploy backend to cloud

### Render (example)

- Create a new service from GitHub repo.
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn backend_main:app --host 0.0.0.0 --port 8000`
- Add environment variables for secrets.

### Streamlit Cloud (frontend-only)

- Create Streamlit app and point to `frontend_app.py`.
- Ensure backend URL is configurable (not hardcoded to localhost).

## Production notes

- Do not deploy with `allow_origins = ['*']` in CORS unless necessary.
- Add auth to `/chat` and rate limiting.
- Optionally create `config.py` to change backend host via environment variable.

## Health check

- `/health` endpoint returns JSON with `status` and `document_loaded`.

## API Visibility

Public repo code does not expose running endpoint. Users need to host backend themselves unless you supply a public URL.
