"""Order entity.

Represents a confirmed purchase.  An order is created from a cart at
checkout.  Status transitions are controlled by the payment gateway and
order service.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional

from app.domain.value_objects.money import Money


class OrderStatus(str, Enum):
    CREATED = "created"
    PAID = "paid"
    FAILED = "failed"
    CANCELLED = "cancelled"
    FULFILLED = "fulfilled"


@dataclass
class OrderItem:
    product_id: int
    qty: int
    unit_price_minor: int

    def subtotal(self) -> int:
        return self.qty * self.unit_price_minor


@dataclass
class Order:
    id: Optional[int]
    user_id: int
    status: OrderStatus
    currency: str
    items: List[OrderItem] = field(default_factory=list)
    subtotal_minor: int = 0
    discount_minor: int = 0
    shipping_minor: int = 0
    total_minor: int = 0

    def compute_totals(self) -> None:
        self.subtotal_minor = sum(item.subtotal() for item in self.items)
        self.total_minor = self.subtotal_minor - self.discount_minor + self.shipping_minor
