"""Cart entity.

Represents a shopping cart belonging to a user.  Items are stored as a list
of cart items.  The status indicates whether the cart has been checked out.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional

from app.domain.entities.product import Product


class CartStatus(str, Enum):
    DRAFT = "draft"
    ORDERED = "ordered"


@dataclass
class CartItem:
    product: Product
    qty: int
    unit_price: int  # minor units

    def subtotal(self) -> int:
        return self.qty * self.unit_price


@dataclass
class Cart:
    id: Optional[int]
    user_id: int
    status: CartStatus = CartStatus.DRAFT
    items: List[CartItem] = field(default_factory=list)

    def add_item(self, product: Product, qty: int) -> None:
        for item in self.items:
            if item.product.id == product.id:
                item.qty += qty
                return
        self.items.append(CartItem(product=product, qty=qty, unit_price=product.price.amount))

    def remove_item(self, product_id: int) -> None:
        self.items = [item for item in self.items if item.product.id != product_id]

    def total(self) -> int:
        return sum(item.subtotal() for item in self.items)
