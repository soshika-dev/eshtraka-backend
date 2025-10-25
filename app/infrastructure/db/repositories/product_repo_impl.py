"""SQLAlchemy implementation of the product repository."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.application.ports.product_repo import IProductRepository
from app.domain.entities.product import Product
from app.domain.value_objects.money import Money
from app.domain.value_objects.sku import SKU
from app.infrastructure.db.models.product_model import ProductModel


class ProductRepository(IProductRepository):
    def __init__(self, container: "Container") -> None:  # type: ignore[name-defined]
        self.container = container

    def _model_to_entity(self, model: ProductModel) -> Product:
        return Product(
            id=model.id,
            sku=SKU(model.sku),
            slug=model.slug,
            title=model.title,
            description=model.description,
            price=Money(amount=model.price_minor, currency=model.currency),
            stock_qty=model.stock_qty,
            is_active=model.is_active,
            attributes=model.attributes or {},
        )

    def get_by_id(self, product_id: int) -> Optional[Product]:
        with self.container.get_db() as session:
            model = session.get(ProductModel, product_id)
            return self._model_to_entity(model) if model else None

    def list(self, skip: int = 0, limit: int = 20) -> List[Product]:
        with self.container.get_db() as session:
            models = session.query(ProductModel).offset(skip).limit(limit).all()
            return [self._model_to_entity(m) for m in models]

    def get_by_slug(self, slug: str) -> Optional[Product]:
        with self.container.get_db() as session:
            model = session.query(ProductModel).filter(ProductModel.slug == slug).first()
            return self._model_to_entity(model) if model else None

    def search(self, query: str, limit: int = 20) -> List[Product]:
        with self.container.get_db() as session:
            models = (
                session.query(ProductModel)
                .filter(ProductModel.title.ilike(f"%{query}%"))
                .limit(limit)
                .all()
            )
            return [self._model_to_entity(m) for m in models]
