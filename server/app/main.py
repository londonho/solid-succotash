from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models import User, Alert  # noqa: F401 -- imported so Alembic can discover them

app = FastAPI(title="Market Alerts API")


@app.get("/health")
def health_check():
    """
    A basic liveness check. Doesn't touch the database at all -- just
    confirms the API process itself is up and responding.
    """
    return {"status": "ok"}


@app.get("/health/db")
def health_check_db(db: Session = Depends(get_db)):
    """
    Confirms the app can actually reach Postgres, not just that the API
    server is running.

    `Depends(get_db)` is FastAPI's dependency injection system: it calls
    get_db(), waits for it to `yield` a session, hands that session to
    this function as `db`, runs this function, and then resumes get_db()
    (running its `finally` block) to close the session -- all
    automatically, per request.
    """
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
