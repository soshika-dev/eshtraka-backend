"""Order service.

Contains business logic for creating and paying orders.  Use cases in the
application layer should orchestrate operations but delegate domain
decisions to this service.  This implementation is intentionally simple
and omits full inventory checks or event dispatching for brevity.
"""

from __future__ import annotations

from typing import List

from app.domain.entities.cart import Cart
from app.domain.entities.coupon import Coupon
from app.domain.entities.order import Order, OrderItem, OrderStatus


class OrderService:
    def create_order(self, user_id: int, cart: Cart, coupon: Coupon | None = None) -> Order:
        """Create an order from a cart applying an optional coupon."""
        items: List[OrderItem] = [
            OrderItem(product_id=item.product.id, qty=item.qty, unit_price_minor=item.unit_price)
            for item in cart.items
        ]
        order = Order(
            id=None,
            user_id=user_id,
            status=OrderStatus.CREATED,
            currency=cart.items[0].product.price.currency if cart.items else "IRR",
            items=items,
        )
        order.compute_totals()
        if coupon:
            order.discount_minor = coupon.apply_to(order.subtotal_minor)
            order.compute_totals()
        return order

    def mark_paid(self, order: Order) -> None:
        order.status = OrderStatus.PAID
