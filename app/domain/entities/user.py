"""User entity.

Represents a system user with authentication credentials and role.  The
domain model does not contain hashed passwords; those are persisted in
infrastructure models.  Roles control access to various endpoints.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from app.domain.value_objects.phone import Phone


class UserRole(str, Enum):
    ADMIN = "admin"
    STAFF = "staff"
    CUSTOMER = "customer"


@dataclass
class User:
    id: Optional[int]
    email: Optional[str] = None
    phone: Optional[Phone] = None
    role: UserRole = UserRole.CUSTOMER
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self) -> None:
        if not self.email and not self.phone:
            raise ValueError("User must have either an email or phone")
