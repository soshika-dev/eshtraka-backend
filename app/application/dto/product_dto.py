from __future__ import annotations

from typing import Dict, Optional

from pydantic import BaseModel, Field, ConfigDict


class ProductDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sku: str
    slug: str
    title: str
    description: str
    price_minor: int
    currency: str
    stock_qty: int
    is_active: bool = True
    attributes: Dict[str, str] = Field(default_factory=dict)
    main_image_url: Optional[str] = None
