"""Use case for viewing a cart."""

from __future__ import annotations

from dataclasses import dataclass

from app.infrastructure.db.repositories.cart_repo_impl import CartRepository
from app.domain.exceptions import NotFoundError


@dataclass
class ViewCartUseCase:
    cart_repo: CartRepository

    def execute(self, user_id: int):
        cart = self.cart_repo.get_or_create_cart(user_id)
        if not cart:
            raise NotFoundError("Cart not found")
        return cart
