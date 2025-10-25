"""Use case for searching products by keyword."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from app.application.dto.product_dto import ProductDTO
from app.application.ports.product_repo import IProductRepository


@dataclass
class SearchProductsUseCase:
    product_repo: IProductRepository

    def execute(self, query: str, limit: int = 20) -> List[ProductDTO]:
        products = self.product_repo.search(query=query, limit=limit)
        return [
            ProductDTO(
                id=p.id,
                sku=str(p.sku),
                slug=p.slug,
                title=p.title,
                description=p.description,
                price_minor=p.price.amount,
                currency=p.price.currency,
                stock_qty=p.stock_qty,
                is_active=p.is_active,
                attributes=p.attributes,
            )
            for p in products
        ]
