from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

from app.core.config import settings
from app.core.db import Base
from app.models import User, Alert  # noqa: F401 -- must import so Base knows about them

# Alembic's Config object -- gives access to values from alembic.ini.
config = context.config

# Point Alembic at our real database URL from app settings, instead of
# hardcoding it inside alembic.ini. This way, connection config lives in
# exactly one place (app/core/config.py).
config.set_main_option("sqlalchemy.url", settings.database_url)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# This is what makes autogenerate work: Alembic compares this metadata
# (built from our SQLAlchemy model classes) against the real schema
# currently in Postgres, and writes the difference as a migration file.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Generate SQL scripts without a live DB connection (rarely used directly)."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Connect to the real database and apply/generate migrations. This is the normal path."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
