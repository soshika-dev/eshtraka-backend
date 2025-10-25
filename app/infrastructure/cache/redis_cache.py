"""Redis cache implementation."""

from __future__ import annotations

import json
from typing import Any, Optional

import redis

from app.application.ports.cache_port import ICache
from app.config.settings import Settings


class RedisCache(ICache):
    def __init__(self, settings: Settings) -> None:
        url = settings.redis_url or f"redis://{settings.redis_host}:{settings.redis_port}/{settings.redis_db}"
        self.client = redis.Redis.from_url(url)

    def get(self, key: str) -> Optional[Any]:
        data = self.client.get(key)
        if data is None:
            return None
        try:
            return json.loads(data)
        except json.JSONDecodeError:
            return data

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        data = json.dumps(value)
        if ttl:
            self.client.setex(key, ttl, data)
        else:
            self.client.set(key, data)

    def delete(self, key: str) -> None:
        self.client.delete(key)


class InMemoryCache(ICache):
    """Simple in-memory cache for development/testing when Redis is disabled."""

    def __init__(self) -> None:
        self.store: dict[str, Any] = {}

    def get(self, key: str) -> Optional[Any]:
        return self.store.get(key)

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        self.store[key] = value

    def delete(self, key: str) -> None:
        if key in self.store:
            del self.store[key]
