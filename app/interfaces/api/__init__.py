"""API package.

This package defines Flask blueprints for the various domains of the API.
Each blueprint groups related endpoints and uses Flask‑Smorest to declare
request/response schemas.  The blueprints are registered in `app/main.py`.
"""

from flask_smorest import Blueprint

# Blueprints are defined in their respective modules and imported here for registration
from .auth import bp as auth_bp
from .catalog import bp as catalog_bp
from .cart import bp as cart_bp
from .checkout import bp as checkout_bp
from .orders import bp as orders_bp

__all__ = [
    "auth_bp",
    "catalog_bp",
    "cart_bp",
    "checkout_bp",
    "orders_bp",
]
