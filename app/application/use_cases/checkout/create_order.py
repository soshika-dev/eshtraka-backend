"""Use case for creating an order from a cart."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from app.application.ports.user_repo import IUserRepository
from app.infrastructure.db.repositories.cart_repo_impl import CartRepository
from app.infrastructure.db.repositories.order_repo_impl import OrderRepository
from app.infrastructure.db.repositories.coupon_repo_impl import CouponRepository
from app.domain.entities.order import Order
from app.domain.services.order_service import OrderService


@dataclass
class CreateOrderUseCase:
    user_repo: IUserRepository
    cart_repo: CartRepository
    order_repo: OrderRepository
    coupon_repo: CouponRepository
    order_service: OrderService

    def execute(self, user_id: int, coupon_code: Optional[str] = None) -> Order:
        # Fetch cart
        cart = self.cart_repo.get_or_create_cart(user_id)
        # Retrieve coupon if provided
        coupon = None
        if coupon_code:
            coupon = self.coupon_repo.get_by_code(coupon_code)
        order = self.order_service.create_order(user_id, cart, coupon)
        # Persist order and mark cart as ordered
        persisted = self.order_repo.create(order)
        cart.status = cart.status.ORDERED  # type: ignore[attr-defined]
        self.cart_repo.save(cart)
        return persisted
