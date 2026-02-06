Branch: fix/objectid-serialization-and-dockerfile

Commit message:
Fix: stringify Mongo ObjectId in API routes; upgrade pip in Dockerfile; expose Vite host

Summary:
- Convert MongoDB `_id` to string in `backend/routes/sales.py`, `backend/routes/analytics.py`, and `backend/routes/inventory.py` to avoid FastAPI JSON serialization errors.
- Upgrade `pip`, `setuptools`, and `wheel` inside `backend/Dockerfile` before installing `requirements.txt` so binary wheels (pydantic-core etc.) are used and Rust build is avoided.
- Expose Vite dev server by setting `server.host = true` in `frontend/vite.config.js` so the dev server binds to 0.0.0.0 in container environments.

Files changed (patches included in `ready_fixes.patch` and individual patch files):
- `backend/Dockerfile`
- `backend/routes/sales.py`
- `backend/routes/analytics.py`
- `backend/routes/inventory.py`
- `frontend/vite.config.js`

Testing / Verification steps:
1. Build and run services with Docker Compose:

```bash
# from repo root
cd "frontend/New folder"
docker-compose build --no-cache
docker-compose up -d
```

2. Wait until `mongodb`, `backend`, and `frontend` are healthy. Verify endpoints:

```bash
curl http://localhost:8000/api/health
curl http://localhost:8000/api/sales
curl http://localhost:8000/api/analytics/dashboard
curl http://localhost:8000/api/inventory/summary
```

- All API responses must return JSON without serialization errors and `_id` fields should be strings.
- Frontend should be reachable at `http://localhost:5173/`.

3. Run the DB seed script (optional):

```bash
# exec into backend container
docker compose exec backend python init_sample_data.py
```

Suggested reviewers:
- Backend maintainer / person who owns `backend/` folder
- DevOps or the person who manages Docker/CI

Notes:
- If applying patches via `git apply` fails, manually update the files using the patch content and commit.
- Commit and push from a machine with `git` installed.
