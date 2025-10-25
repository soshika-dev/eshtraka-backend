from __future__ import annotations

from typing import List
from pydantic import BaseModel, ConfigDict


class OrderItemDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: int
    qty: int
    unit_price_minor: int
    subtotal_minor: int


class OrderDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    status: str
    currency: str
    items: List[OrderItemDTO]
    subtotal_minor: int
    discount_minor: int
    shipping_minor: int
    total_minor: int
