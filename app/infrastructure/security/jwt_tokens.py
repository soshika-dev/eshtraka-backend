"""JWT token utilities.

This manager creates and decodes access and refresh tokens using PyJWT.
Tokens carry the user ID and role.  Refresh tokens are distinguished by a
`type` claim.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict

import jwt

from app.config.settings import Settings
from app.domain.entities.user import User


class JWTManager:
    def __init__(self, settings: Settings) -> None:
        self.secret = settings.jwt_secret
        self.algorithm = "HS256"
        self.access_exp_minutes = 30
        self.refresh_exp_days = 7

    def create_access_token(self, user: User) -> str:
        payload = self._base_payload(user)
        payload.update({"exp": datetime.utcnow() + timedelta(minutes=self.access_exp_minutes), "type": "access"})
        return jwt.encode(payload, self.secret, algorithm=self.algorithm)

    def create_refresh_token(self, user: User) -> str:
        payload = self._base_payload(user)
        payload.update({"exp": datetime.utcnow() + timedelta(days=self.refresh_exp_days), "type": "refresh"})
        return jwt.encode(payload, self.secret, algorithm=self.algorithm)

    def _base_payload(self, user: User) -> Dict[str, Any]:
        return {"sub": user.id, "role": user.role.value}

    def decode_refresh_token(self, token: str) -> User:
        payload = jwt.decode(token, self.secret, algorithms=[self.algorithm])
        if payload.get("type") != "refresh":
            raise ValueError("Invalid token type")
        # Minimal stub user with ID; role is available but not used here
        return User(id=payload.get("sub"), role=payload.get("role"))  # type: ignore[arg-type]

    def decode_access_token(self, token: str) -> User:
        payload = jwt.decode(token, self.secret, algorithms=[self.algorithm])
        if payload.get("type") != "access":
            raise ValueError("Invalid token type")
        return User(id=payload.get("sub"), role=payload.get("role"))  # type: ignore[arg-type]
