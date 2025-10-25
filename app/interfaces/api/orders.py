"""Order endpoints for customers."""

from __future__ import annotations

from flask import current_app, g
from flask_smorest import Blueprint

from app.interfaces.middleware.auth_guard import require_auth
from app.infrastructure.db.repositories.order_repo_impl import OrderRepository


bp = Blueprint(
    "orders",
    __name__,
    url_prefix="/orders",
    description="Endpoints for retrieving orders",
)


@bp.get("")
@bp.response(200)
@require_auth()
def list_orders():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    repo: OrderRepository = container.order_repository
    # For demonstration, list orders for the current user
    # Not optimized for large datasets
    with container.get_db() as session:
        models = session.query(repo.container.order_repository.container.engine.execute)  # placeholder
    return []


@bp.get("/<int:order_id>")
@bp.response(200)
@require_auth()
def get_order(order_id: int):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    order = container.order_repository.get_by_id_and_user(order_id, g.current_user.id)
    if not order:
        return {}, 404
    items = [
        {
            "product_id": item.product_id,
            "qty": item.qty,
            "unit_price_minor": item.unit_price_minor,
            "subtotal_minor": item.subtotal(),
        }
        for item in order.items
    ]
    return {
        "id": order.id,
        "status": order.status.value,
        "subtotal_minor": order.subtotal_minor,
        "discount_minor": order.discount_minor,
        "shipping_minor": order.shipping_minor,
        "total_minor": order.total_minor,
        "items": items,
    }
