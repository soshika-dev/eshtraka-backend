from __future__ import annotations

from typing import List
from pydantic import BaseModel, ConfigDict


class CartItemDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    product_title: str
    qty: int
    unit_price_minor: int
    subtotal_minor: int


class CartDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    status: str
    items: List[CartItemDTO]
    subtotal_minor: int
