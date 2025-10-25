"""Use case for password login."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

from app.application.ports.user_repo import IUserRepository
from app.infrastructure.security.password_hasher import PasswordHasher
from app.infrastructure.security.jwt_tokens import JWTManager
from app.domain.entities.user import User


@dataclass
class LoginPasswordUseCase:
    user_repo: IUserRepository
    password_hasher: PasswordHasher
    jwt_manager: JWTManager

    def execute(self, identifier: str, password: str) -> Tuple[str, str]:
        # identifier can be email or phone
        user: Optional[User] = None
        if "@" in identifier:
            user = self.user_repo.get_by_email(identifier)
        else:
            user = self.user_repo.get_by_phone(identifier)
        if not user:
            raise ValueError("Invalid credentials")
        if not self.password_hasher.verify_password(password, self.user_repo.get_hashed_password(user.id)):
            raise ValueError("Invalid credentials")
        # Generate tokens
        access_token = self.jwt_manager.create_access_token(user)
        refresh_token = self.jwt_manager.create_refresh_token(user)
        return access_token, refresh_token
