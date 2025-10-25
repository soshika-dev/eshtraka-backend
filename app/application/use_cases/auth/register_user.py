"""Use case for registering new users."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from app.application.dto.user_dto import UserCreateDTO, UserDTO
from app.application.ports.user_repo import IUserRepository
from app.infrastructure.security.password_hasher import PasswordHasher
from app.domain.entities.user import User, UserRole
from app.domain.value_objects.phone import Phone


@dataclass
class RegisterUserUseCase:
    user_repo: IUserRepository
    password_hasher: PasswordHasher

    def execute(self, dto: UserCreateDTO) -> UserDTO:
        # Check if user exists
        if dto.email and self.user_repo.get_by_email(dto.email):
            raise ValueError("User with this email already exists")
        if dto.phone and self.user_repo.get_by_phone(dto.phone):
            raise ValueError("User with this phone already exists")
        # Create domain user
        phone_vo = Phone(dto.phone) if dto.phone else None
        user = User(id=None, email=dto.email, phone=phone_vo, role=UserRole.CUSTOMER)
        hashed_pw = self.password_hasher.hash_password(dto.password)
        created = self.user_repo.create(user, hashed_pw)
        return UserDTO.from_orm(created)
