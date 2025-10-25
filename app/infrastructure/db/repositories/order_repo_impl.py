"""SQLAlchemy implementation of the order repository."""

from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.domain.entities.order import Order, OrderItem, OrderStatus
from app.infrastructure.db.models.order_model import OrderModel, OrderItemModel


class OrderRepository:
    def __init__(self, container: "Container") -> None:  # type: ignore[name-defined]
        self.container = container

    def _model_to_entity(self, model: OrderModel) -> Order:
        items = [
            OrderItem(product_id=item.product_id, qty=item.qty, unit_price_minor=item.unit_price_minor)
            for item in model.items
        ]
        return Order(
            id=model.id,
            user_id=model.user_id,
            status=model.status,
            currency=model.currency,
            items=items,
            subtotal_minor=model.subtotal_minor,
            discount_minor=model.discount_minor,
            shipping_minor=model.shipping_minor,
            total_minor=model.total_minor,
        )

    def create(self, order: Order) -> Order:
        with self.container.get_db() as session:
            model = OrderModel(
                user_id=order.user_id,
                status=order.status,
                currency=order.currency,
                subtotal_minor=order.subtotal_minor,
                discount_minor=order.discount_minor,
                shipping_minor=order.shipping_minor,
                total_minor=order.total_minor,
            )
            session.add(model)
            session.flush()
            # Add items
            for item in order.items:
                session.add(
                    OrderItemModel(
                        order_id=model.id,
                        product_id=item.product_id,
                        qty=item.qty,
                        unit_price_minor=item.unit_price_minor,
                    )
                )
            session.commit()
            session.refresh(model)
            return self._model_to_entity(model)

    def get_by_id_and_user(self, order_id: int, user_id: int) -> Order:
        with self.container.get_db() as session:
            model = (
                session.query(OrderModel)
                .filter(OrderModel.id == order_id, OrderModel.user_id == user_id)
                .first()
            )
            return self._model_to_entity(model) if model else None  # type: ignore

    def save(self, order: Order) -> None:
        with self.container.get_db() as session:
            model = session.get(OrderModel, order.id)
            if not model:
                return
            model.status = order.status
            model.subtotal_minor = order.subtotal_minor
            model.discount_minor = order.discount_minor
            model.shipping_minor = order.shipping_minor
            model.total_minor = order.total_minor
            session.commit()
