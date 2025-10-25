"""Use case for retrieving a single product by slug."""

from __future__ import annotations

from dataclasses import dataclass

from app.application.dto.product_dto import ProductDTO
from app.application.ports.product_repo import IProductRepository
from app.domain.exceptions import NotFoundError


@dataclass
class GetProductUseCase:
    product_repo: IProductRepository

    def execute(self, slug: str) -> ProductDTO:
        product = self.product_repo.get_by_slug(slug)
        if not product:
            raise NotFoundError("Product not found")
        return ProductDTO(
            id=product.id,
            sku=str(product.sku),
            slug=product.slug,
            title=product.title,
            description=product.description,
            price_minor=product.price.amount,
            currency=product.price.currency,
            stock_qty=product.stock_qty,
            is_active=product.is_active,
            attributes=product.attributes,
        )
