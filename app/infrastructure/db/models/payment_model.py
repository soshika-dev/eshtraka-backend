"""SQLAlchemy model for payments."""

from __future__ import annotations

from sqlalchemy import Column, Enum, ForeignKey, Integer, String
from app.domain.entities.payment import PaymentStatus
from app.infrastructure.db.base import Base


class PaymentModel(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    provider = Column(String(50), nullable=False)
    amount_minor = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(Enum(PaymentStatus), nullable=False)
    reference = Column(String(255), nullable=True)
