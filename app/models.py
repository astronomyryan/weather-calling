"""SQLAlchemy ORM models."""

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
)

from .db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String, nullable=False)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    opt_in = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class SentAlert(Base):
    __tablename__ = "sent_alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_id = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    sent_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        UniqueConstraint("alert_id", "user_id", name="uq_alert_user"),
        Index("ix_sent_alerts_alert_id", "alert_id"),
    )


Index("ix_users_phone", User.phone)
Index("ix_users_opt_in", User.opt_in)
