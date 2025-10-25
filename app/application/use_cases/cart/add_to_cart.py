"""Use case for adding a product to a cart."""

from __future__ import annotations

from dataclasses import dataclass

from app.application.ports.product_repo import IProductRepository
from app.infrastructure.db.repositories.cart_repo_impl import CartRepository
from app.domain.exceptions import NotFoundError, InsufficientInventoryError


@dataclass
class AddToCartUseCase:
    product_repo: IProductRepository
    cart_repo: CartRepository

    def execute(self, user_id: int, product_slug: str, qty: int) -> None:
        product = self.product_repo.get_by_slug(product_slug)
        if not product:
            raise NotFoundError("Product not found")
        if product.stock_qty < qty:
            raise InsufficientInventoryError("Not enough stock")
        cart = self.cart_repo.get_or_create_cart(user_id)
        cart.add_item(product, qty)
        self.cart_repo.save(cart)
