"""Cache port abstraction.

Provides get/set operations with optional TTL for caching responses and
storing temporary values like OTP codes.  Implementations include Redis
cache and an in-memory fallback.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Optional


class ICache(ABC):
    @abstractmethod
    def get(self, key: str) -> Optional[Any]:
        raise NotImplementedError

    @abstractmethod
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        raise NotImplementedError

    @abstractmethod
    def delete(self, key: str) -> None:
        raise NotImplementedError
