"""SQLAlchemy model for products."""

from __future__ import annotations

from sqlalchemy import Boolean, Column, Integer, String, JSON
from app.infrastructure.db.base import Base


class ProductModel(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    sku = Column(String(50), unique=True, nullable=False)
    slug = Column(String(255), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(String(2000), nullable=False)
    price_minor = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    stock_qty = Column(Integer, nullable=False, default=0)
    is_active = Column(Boolean, default=True)
    attributes = Column(JSON, nullable=False, default={})
