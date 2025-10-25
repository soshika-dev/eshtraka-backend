"""SQLAlchemy models for orders and order items."""

from __future__ import annotations

from sqlalchemy import Column, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.domain.entities.order import OrderStatus
from app.infrastructure.db.base import Base


class OrderModel(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False)
    status = Column(Enum(OrderStatus), nullable=False)
    currency = Column(String(3), nullable=False)
    subtotal_minor = Column(Integer, nullable=False)
    discount_minor = Column(Integer, nullable=False)
    shipping_minor = Column(Integer, nullable=False)
    total_minor = Column(Integer, nullable=False)
    items = relationship("OrderItemModel", back_populates="order", cascade="all, delete-orphan")


class OrderItemModel(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id", ondelete="CASCADE"))
    product_id = Column(Integer, ForeignKey("products.id"))
    qty = Column(Integer, nullable=False)
    unit_price_minor = Column(Integer, nullable=False)
    order = relationship("OrderModel", back_populates="items")
