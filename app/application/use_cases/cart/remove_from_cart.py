"""Use case for removing an item from the cart."""

from __future__ import annotations

from dataclasses import dataclass

from app.infrastructure.db.repositories.cart_repo_impl import CartRepository
from app.domain.exceptions import NotFoundError


@dataclass
class RemoveFromCartUseCase:
    cart_repo: CartRepository

    def execute(self, user_id: int, product_id: int) -> None:
        cart = self.cart_repo.get_or_create_cart(user_id)
        if not cart:
            raise NotFoundError("Cart not found")
        cart.remove_item(product_id)
        self.cart_repo.save(cart)
