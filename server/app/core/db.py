from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings

# The engine manages the actual connection pool to Postgres. Think of it as
# the equivalent of a MongoDB client instance in Mongoose -- except
# SQLAlchemy is explicit about connection pooling since relational
# databases don't manage connections the same implicit way MongoDB does.
engine = create_engine(settings.database_url)

# SessionLocal is a factory for database sessions. Each request in FastAPI
# gets its own session -- this is different from Mongoose, where you
# usually just import a model and query it directly from anywhere.
# SQLAlchemy wants you to be explicit about the "unit of work" (a session)
# you're operating in, which is what makes transactions predictable.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class every ORM model inherits from. SQLAlchemy uses
# it to keep track of all your table definitions, which is what lets
# Alembic compare "what the code says the schema should be" against "what
# the database actually has" and auto-generate migrations.
Base = declarative_base()


def get_db():
    """
    FastAPI dependency that provides one database session per request and
    guarantees it gets closed afterward, even if the request raises an
    exception. You'll see this used as `db: Session = Depends(get_db)`
    in route functions -- FastAPI calls this function, hands your route
    the yielded session, and runs the `finally` block when the request
    is done.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
