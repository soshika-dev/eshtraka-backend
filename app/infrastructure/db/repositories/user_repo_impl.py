"""SQLAlchemy implementation of the user repository."""

from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.application.ports.user_repo import IUserRepository
from app.domain.entities.user import User, UserRole
from app.domain.value_objects.phone import Phone
from app.infrastructure.db.models.user_model import UserModel


class UserRepository(IUserRepository):
    def __init__(self, container: "Container") -> None:  # type: ignore[name-defined]
        self.container = container

    def _model_to_entity(self, model: UserModel) -> User:
        return User(
            id=model.id,
            email=model.email,
            phone=Phone(model.phone) if model.phone else None,
            role=model.role,
            is_active=model.is_active,
            created_at=model.created_at,
        )

    def get_by_id(self, user_id: int) -> Optional[User]:
        with self.container.get_db() as session:
            model = session.get(UserModel, user_id)
            return self._model_to_entity(model) if model else None

    def get_by_email(self, email: str) -> Optional[User]:
        with self.container.get_db() as session:
            model = session.query(UserModel).filter(UserModel.email == email).first()
            return self._model_to_entity(model) if model else None

    def get_by_phone(self, phone: str) -> Optional[User]:
        with self.container.get_db() as session:
            model = session.query(UserModel).filter(UserModel.phone == phone).first()
            return self._model_to_entity(model) if model else None

    def create(self, user: User, hashed_password: str) -> User:
        with self.container.get_db() as session:
            model = UserModel(
                email=user.email,
                phone=str(user.phone) if user.phone else None,
                hashed_password=hashed_password,
                role=user.role,
                is_active=user.is_active,
                created_at=user.created_at,
            )
            session.add(model)
            session.commit()
            session.refresh(model)
            return self._model_to_entity(model)

    # Additional helper for password verification
    def get_hashed_password(self, user_id: int) -> str:
        with self.container.get_db() as session:
            model = session.get(UserModel, user_id)
            return model.hashed_password if model else ""
