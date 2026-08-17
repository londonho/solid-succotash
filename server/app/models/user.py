from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.db import Base


class User(Base):
    """
    Looks similar to a Mongoose schema, but this class IS the table
    definition -- there's no separate "schema" object. Each Column()
    below maps directly to a column in the `users` table in Postgres.
    """

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # This creates a Python-side link to a user's alerts. It does NOT
    # create a new column -- it's a convenience so you can write
    # `user.alerts` in Python and get a list of related Alert rows back,
    # instead of writing a manual join every time you need them.
    alerts = relationship("Alert", back_populates="owner")
