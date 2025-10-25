"""SQLAlchemy models for carts and cart items."""

from __future__ import annotations

from sqlalchemy import Column, Enum, ForeignKey, Integer, String, DateTime, func
from sqlalchemy.orm import relationship

from app.domain.entities.cart import CartStatus
from app.infrastructure.db.base import Base


class CartModel(Base):
    __tablename__ = "carts"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False)
    status = Column(Enum(CartStatus), default=CartStatus.DRAFT)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    items = relationship("CartItemModel", back_populates="cart", cascade="all, delete-orphan")


class CartItemModel(Base):
    __tablename__ = "cart_items"
    id = Column(Integer, primary_key=True, autoincrement=True)
    cart_id = Column(Integer, ForeignKey("carts.id", ondelete="CASCADE"))
    product_id = Column(Integer, ForeignKey("products.id"))
    qty = Column(Integer, nullable=False)
    unit_price_minor = Column(Integer, nullable=False)
    cart = relationship("CartModel", back_populates="items")
