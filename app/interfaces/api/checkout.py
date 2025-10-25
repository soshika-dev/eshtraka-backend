"""Checkout endpoints."""

from __future__ import annotations

from flask import current_app, g
from flask_smorest import Blueprint, abort
from pydantic import BaseModel

from app.interfaces.middleware.auth_guard import require_auth
from app.application.use_cases.checkout.create_order import CreateOrderUseCase
from app.application.use_cases.checkout.pay_order import PayOrderUseCase


bp = Blueprint(
    "checkout",
    __name__,
    url_prefix="/checkout",
    description="Checkout and payment endpoints",
)


class CreateOrderRequest(BaseModel):
    coupon_code: str | None = None


class CreateOrderResponse(BaseModel):
    order_id: int
    total_minor: int


@bp.post("/create-order")
@bp.arguments(CreateOrderRequest)
@bp.response(201)
@require_auth()
def create_order(args):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = CreateOrderUseCase(
        user_repo=container.user_repository,
        cart_repo=container.cart_repository,
        order_repo=container.order_repository,
        coupon_repo=container.coupon_repository,
        order_service=container.order_service,
    )
    order = usecase.execute(g.current_user.id, args.get("coupon_code"))
    return {"order_id": order.id, "total_minor": order.total_minor}


class PayOrderRequest(BaseModel):
    order_id: int


class PayOrderResponse(BaseModel):
    payment_status: str


@bp.post("/pay")
@bp.arguments(PayOrderRequest)
@bp.response(200)
@require_auth()
def pay_order(args):  # type: ignore[no-untyped-def]
    container = current_app.config["container"]
    usecase = PayOrderUseCase(
        order_repo=container.order_repository,
        order_service=container.order_service,
        payment_gateway=container.payment_gateway,
    )
    payment = usecase.execute(g.current_user.id, args["order_id"])
    return {"payment_status": payment.status.value}
