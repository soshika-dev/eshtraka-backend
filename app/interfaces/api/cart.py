"""Cart endpoints."""

from __future__ import annotations

from flask import current_app, g, request
from flask_smorest import Blueprint, abort
from pydantic import BaseModel

from app.interfaces.middleware.auth_guard import require_auth
from app.application.use_cases.cart.add_to_cart import AddToCartUseCase
from app.application.use_cases.cart.remove_from_cart import RemoveFromCartUseCase
from app.application.use_cases.cart.view_cart import ViewCartUseCase


bp = Blueprint(
    "cart",
    __name__,
    url_prefix="/cart",
    description="Shopping cart endpoints",
)


class AddItemRequest(BaseModel):
    slug: str
    qty: int


@bp.get("")
@bp.response(200)
@require_auth()
def get_cart():  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = ViewCartUseCase(container.cart_repository)
    cart = usecase.execute(g.current_user.id)
    # Convert cart to simple dict for now
    items = []
    for item in cart.items:
        items.append(
            {
                "product_id": item.product.id,
                "product_title": item.product.title,
                "qty": item.qty,
                "unit_price_minor": item.unit_price,
                "subtotal_minor": item.subtotal(),
            }
        )
    return {"id": cart.id, "user_id": cart.user_id, "status": cart.status.value, "items": items, "total_minor": cart.total()}


@bp.post("/items")
@bp.arguments(AddItemRequest)
@bp.response(204)
@require_auth()
def add_item(args):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = AddToCartUseCase(container.product_repository, container.cart_repository)
    try:
        usecase.execute(g.current_user.id, args["slug"], args["qty"])
        return "", 204
    except Exception as exc:
        abort(400, message=str(exc))


@bp.delete("/items/<int:product_id>")
@bp.response(204)
@require_auth()
def remove_item(product_id: int):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = RemoveFromCartUseCase(container.cart_repository)
    usecase.execute(g.current_user.id, product_id)
    return "", 204
