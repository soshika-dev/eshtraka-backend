"""SQLAlchemy model for coupons."""

from __future__ import annotations

from datetime import datetime
from sqlalchemy import Column, DateTime, Enum, Float, Integer, String

from app.domain.entities.coupon import CouponType
from app.infrastructure.db.base import Base


class CouponModel(Base):
    __tablename__ = "coupons"
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(50), unique=True, nullable=False)
    type = Column(Enum(CouponType), nullable=False)
    value = Column(Float, nullable=False)
    min_order_minor = Column(Integer, nullable=True)
    max_discount_minor = Column(Integer, nullable=True)
    starts_at = Column(DateTime, nullable=True)
    ends_at = Column(DateTime, nullable=True)
    usage_limit = Column(Integer, nullable=True)
    used_count = Column(Integer, default=0)
