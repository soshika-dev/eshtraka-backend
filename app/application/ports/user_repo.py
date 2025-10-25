"""Abstract repository for users."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from app.domain.entities.user import User


class IUserRepository(ABC):
    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        raise NotImplementedError

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[User]:
        raise NotImplementedError

    @abstractmethod
    def get_by_phone(self, phone: str) -> Optional[User]:
        raise NotImplementedError

    @abstractmethod
    def create(self, user: User, hashed_password: str) -> User:
        raise NotImplementedError
