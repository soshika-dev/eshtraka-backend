"""Product entity.

Represents a sellable item with a unique SKU and slug.  Prices are stored
as a Money value object to avoid floating point issues.  Attributes can
include arbitrary key/value pairs for product specifications.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional

from app.domain.value_objects.money import Money
from app.domain.value_objects.sku import SKU


@dataclass
class Product:
    id: Optional[int]
    sku: SKU
    slug: str
    title: str
    description: str
    price: Money
    stock_qty: int
    is_active: bool = True
    attributes: Dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.stock_qty < 0:
            raise ValueError("stock_qty cannot be negative")
