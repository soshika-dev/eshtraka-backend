"""Use case for refreshing access tokens."""

from __future__ import annotations

from dataclasses import dataclass

from app.infrastructure.security.jwt_tokens import JWTManager


@dataclass
class RefreshTokenUseCase:
    jwt_manager: JWTManager

    def execute(self, refresh_token: str) -> str:
        user = self.jwt_manager.decode_refresh_token(refresh_token)
        # Create new access token.  Optionally, refresh token rotation could be implemented
        return self.jwt_manager.create_access_token(user)
