# Market Alerts — Phase 1

Real-time market price alerts, built to learn FastAPI, SQLAlchemy, Alembic, and Postgres.

This phase gets the backend skeleton running: a FastAPI app, connected to a
real Postgres database, with two tables (`users`, `alerts`) managed through
Alembic migrations. No price feed, WebSockets, or Redis yet — that's Phase 2+.

## Prerequisites

- Python 3.11+
- Docker + Docker Compose

## Setup

1. **Start Postgres:**

   ```bash
   docker-compose up -d
   ```

   This runs Postgres in the background. Check it's healthy with
   `docker ps` — you should see `market-alerts-db` running.

2. **Create a virtual environment and install dependencies:**

   ```bash
   cd server
   python3 -m venv venv
   source venv/bin/activate      # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up your environment file:**

   ```bash
   cp .env.example .env
   ```

   The default values already match `docker-compose.yml`, so you shouldn't
   need to change anything for local dev.

4. **Generate and run your first migration:**

   ```bash
   alembic revision --autogenerate -m "create users and alerts tables"
   alembic upgrade head
   ```

   The first command inspects your model classes (`User`, `Alert`) and
   writes a migration file describing how to create those tables. The
   second command actually applies it to Postgres. Open the generated
   file in `alembic/versions/` afterward and read it — it's plain,
   readable Python, and it's worth understanding what it did before
   moving on.

5. **Run the API:**

   ```bash
   uvicorn app.main:app --reload
   ```

   `--reload` restarts the server automatically when you save a file —
   the FastAPI equivalent of `nodemon`.

6. **Test it:**

   - `http://localhost:8000/health` → `{"status": "ok"}`
   - `http://localhost:8000/health/db` → `{"status": "ok", "database": "connected"}`
   - `http://localhost:8000/docs` → FastAPI's auto-generated interactive
     API docs. This is generated automatically from your route
     definitions and type hints — no extra setup required. Worth
     exploring; it's one of FastAPI's best features.

## What to actually understand before moving to Phase 2

Don't just get this running — make sure you can explain:

- Why Alembic exists (what problem it solves that MongoDB never had)
- What `Depends(get_db)` is doing in `main.py`
- Why `ForeignKey("users.id")` on the `Alert` model matters
- What happens if you change a model and forget to run
  `alembic revision --autogenerate` before starting the app

If any of those are fuzzy, that's the actual signal to slow down here —
not a reason to feel behind. This is genuinely different from Express/Mongoose,
and the goal is being able to talk through these decisions in an interview,
not just having the repo exist.

## Next: Phase 2

Add an async background task that polls a price API and writes to Redis,
plus a native FastAPI WebSocket endpoint to push prices to connected clients.
