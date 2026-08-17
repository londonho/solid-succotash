from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.db import Base


class Alert(Base):
    """
    Represents a single price alert a user has set, e.g.
    "notify me when BTC crosses $70,000".
    """

    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    # ForeignKey is how relational databases express "this row belongs to
    # that row" -- the equivalent of storing an ObjectId reference in
    # MongoDB, except Postgres will actually enforce that the referenced
    # user exists, and will stop you from deleting a user that still has
    # alerts pointing at them (unless you tell it not to).
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    symbol = Column(String, nullable=False)         # e.g. "BTC", "AAPL"
    target_price = Column(Float, nullable=False)
    direction = Column(String, nullable=False)       # "above" or "below"
    is_triggered = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    owner = relationship("User", back_populates="alerts")
