# Importing the model modules here ensures that whenever anything does
# `from app.models import ...`, both User and Alert get registered on
# Base's metadata. This matters for Alembic -- if a model is never
# imported anywhere, Alembic won't know it exists and won't include it
# when auto-generating migrations.
from app.models.user import User  # noqa: F401
from app.models.alert import Alert  # noqa: F401
