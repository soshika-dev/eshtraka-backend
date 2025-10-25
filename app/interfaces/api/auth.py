"""Authentication endpoints."""

from __future__ import annotations

from flask import current_app, request
from flask_smorest import Blueprint, abort
from pydantic import BaseModel, EmailStr
from typing import Optional

from app.application.dto.user_dto import UserCreateDTO
from app.application.use_cases.auth.register_user import RegisterUserUseCase
from app.application.use_cases.auth.login_password import LoginPasswordUseCase
from app.application.use_cases.auth.refresh_token import RefreshTokenUseCase


bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    description="Authentication and user management endpoints",
)


# ---------- Pydantic request models (used manually, NOT passed to Smorest) ----------

class RegisterRequest(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: Optional[str] = None  # allow OTP path later if needed


class LoginRequest(BaseModel):
    identifier: str
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


# ---------- Routes ----------

@bp.post("/register")
@bp.response(201)  # no Pydantic schema here
def register():  # type: ignore[no-untyped-def]
    """Register a new user."""
    container = current_app.config["container"]

    # Parse & validate with Pydantic manually
    payload = RegisterRequest(**(request.get_json(silent=True) or {}))

    usecase = RegisterUserUseCase(container.user_repository, container.password_hasher)
    try:
        user_dto = usecase.execute(UserCreateDTO(**payload.model_dump()))
        # Return a plain dict so Smorest doesn't try to instantiate schemas
        return user_dto.model_dump()
    except ValueError as exc:
        abort(400, message=str(exc))


@bp.post("/login")
@bp.response(200)  # no Pydantic schema here
def login():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    data = LoginRequest(**(request.get_json(silent=True) or {}))

    usecase = LoginPasswordUseCase(
        container.user_repository, container.password_hasher, container.jwt_manager
    )
    try:
        access, refresh = usecase.execute(data.identifier, data.password)
        return {"access_token": access, "refresh_token": refresh}
    except ValueError as exc:
        abort(401, message=str(exc))


@bp.post("/refresh")
@bp.response(200)  # no Pydantic schema here
def refresh():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    data = RefreshRequest(**(request.get_json(silent=True) or {}))

    usecase = RefreshTokenUseCase(container.jwt_manager)
    try:
        new_access = usecase.execute(data.refresh_token)
        return {"access_token": new_access, "refresh_token": data.refresh_token}
    except Exception:
        abort(401, message="Invalid token")
