from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.domain.entities.user import UserRole


class UserDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: UserRole = Field(default=UserRole.CUSTOMER)
    is_active: bool = True
    created_at: datetime


class UserCreateDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: Optional[str] = None  # password OR OTP path
