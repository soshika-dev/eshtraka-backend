"""Simple dependency injection container.

This container wires up all the components needed by the application: database
session factory, repositories, services, payment gateways and more.  It is
constructed at application startup and passed to the Flask app via
`app.config` so that blueprints and use cases can access the dependencies.
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.settings import Settings
from app.domain.services.order_service import OrderService
from app.infrastructure.db.base import Base
from app.infrastructure.db.repositories.user_repo_impl import UserRepository
from app.infrastructure.db.repositories.product_repo_impl import ProductRepository
from app.infrastructure.db.repositories.cart_repo_impl import CartRepository
from app.infrastructure.db.repositories.order_repo_impl import OrderRepository
from app.infrastructure.db.repositories.coupon_repo_impl import CouponRepository
from app.infrastructure.security.password_hasher import PasswordHasher
from app.infrastructure.security.jwt_tokens import JWTManager
from app.infrastructure.providers.payment.dummy_gateway import DummyPaymentGateway
from app.infrastructure.cache.redis_cache import RedisCache, InMemoryCache


class Container:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        # Set up the database engine and session factory
        connection_str = (
            f"mysql+pymysql://{settings.db_user}:{settings.db_password}@"
            f"{settings.db_host}:{settings.db_port}/{settings.db_name}"
        )
        self.engine = create_engine(connection_str, echo=settings.db_echo, pool_size=settings.db_pool_size)
        self.SessionLocal = sessionmaker(bind=self.engine, expire_on_commit=False)

        # Repositories (lazy)
        self._user_repo: Optional[UserRepository] = None
        self._product_repo: Optional[ProductRepository] = None
        self._cart_repo: Optional[CartRepository] = None
        self._order_repo: Optional[OrderRepository] = None
        self._coupon_repo: Optional[CouponRepository] = None

        # Cache
        if settings.redis_enabled:
            self.cache = RedisCache(settings)
        else:
            self.cache = InMemoryCache()

        # Services
        self.order_service = OrderService()
        self.password_hasher = PasswordHasher()
        self.jwt_manager = JWTManager(settings)
        self.payment_gateway = DummyPaymentGateway()

    def get_db(self):
        """Provide a database session context manager."""
        return self.SessionLocal()

    @property
    def user_repository(self) -> UserRepository:
        if not self._user_repo:
            self._user_repo = UserRepository(self)
        return self._user_repo

    @property
    def product_repository(self) -> ProductRepository:
        if not self._product_repo:
            self._product_repo = ProductRepository(self)
        return self._product_repo

    @property
    def cart_repository(self) -> CartRepository:
        if not self._cart_repo:
            self._cart_repo = CartRepository(self)
        return self._cart_repo

    @property
    def order_repository(self) -> OrderRepository:
        if not self._order_repo:
            self._order_repo = OrderRepository(self)
        return self._order_repo

    @property
    def coupon_repository(self) -> CouponRepository:
        if not self._coupon_repo:
            self._coupon_repo = CouponRepository(self)
        return self._coupon_repo
