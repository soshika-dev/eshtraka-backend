"""Abstract repository for products."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.entities.product import Product


class IProductRepository(ABC):
    @abstractmethod
    def list(self, skip: int = 0, limit: int = 20) -> List[Product]:
        raise NotImplementedError

    @abstractmethod
    def get_by_slug(self, slug: str) -> Optional[Product]:
        raise NotImplementedError

    @abstractmethod
    def search(self, query: str, limit: int = 20) -> List[Product]:
        raise NotImplementedError
