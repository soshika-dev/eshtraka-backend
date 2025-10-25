"""Authentication guard middleware and decorators."""

from __future__ import annotations

from functools import wraps
from typing import Any, Callable, Optional

from flask import current_app, g, request, abort


def require_auth(role: Optional[str] = None) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator to require a valid access token and optionally a specific role."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                abort(401, message="Missing Authorization header")
            token = auth_header.split(" ", 1)[1]
            try:
                container = current_app.config["container"]
                user = container.jwt_manager.decode_access_token(token)
            except Exception:
                abort(401, message="Invalid token")
            if role and user.role != role:
                abort(403, message="Forbidden")
            g.current_user = user
            return fn(*args, **kwargs)

        return wrapper

    return decorator
