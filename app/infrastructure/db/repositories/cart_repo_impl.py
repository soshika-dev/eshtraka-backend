"""SQLAlchemy implementation of the cart repository."""

from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.domain.entities.cart import Cart, CartItem, CartStatus
from app.domain.entities.product import Product
from app.domain.value_objects.money import Money
from app.infrastructure.db.models.cart_model import CartModel, CartItemModel
from app.infrastructure.db.models.product_model import ProductModel


class CartRepository:
    def __init__(self, container: "Container") -> None:  # type: ignore[name-defined]
        self.container = container

    def _model_to_entity(self, model: CartModel) -> Cart:
        items = []
        for item_model in model.items:
            # Fetch product via session to convert to domain entity
            prod = self.container.product_repository.get_by_id(item_model.product_id)
            items.append(CartItem(product=prod, qty=item_model.qty, unit_price=item_model.unit_price_minor))
        return Cart(id=model.id, user_id=model.user_id, status=model.status, items=items)

    def get_or_create_cart(self, user_id: int) -> Cart:
        with self.container.get_db() as session:
            cart_model = (
                session.query(CartModel)
                .filter(CartModel.user_id == user_id, CartModel.status == CartStatus.DRAFT)
                .first()
            )
            if cart_model:
                return self._model_to_entity(cart_model)
            # Create new cart
            cart_model = CartModel(user_id=user_id, status=CartStatus.DRAFT)
            session.add(cart_model)
            session.commit()
            session.refresh(cart_model)
            return self._model_to_entity(cart_model)

    def save(self, cart: Cart) -> None:
        with self.container.get_db() as session:
            # Load or create cart model
            cart_model = None
            if cart.id:
                cart_model = session.get(CartModel, cart.id)
            if not cart_model:
                cart_model = CartModel(user_id=cart.user_id, status=cart.status)
                session.add(cart_model)
                session.flush()
                cart.id = cart_model.id
            # Clear existing items
            session.query(CartItemModel).filter(CartItemModel.cart_id == cart.id).delete()
            # Add new items
            for item in cart.items:
                session.add(
                    CartItemModel(
                        cart_id=cart.id,
                        product_id=item.product.id,
                        qty=item.qty,
                        unit_price_minor=item.unit_price,
                    )
                )
            cart_model.status = cart.status
            session.commit()

    def delete(self, cart_id: int) -> None:
        with self.container.get_db() as session:
            session.query(CartModel).filter(CartModel.id == cart_id).delete()
            session.commit()
