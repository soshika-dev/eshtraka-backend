"""Use case for paying for an order."""

from __future__ import annotations

from dataclasses import dataclass

from app.infrastructure.db.repositories.order_repo_impl import OrderRepository
from app.domain.services.order_service import OrderService
from app.application.ports.payment_gateway import IPaymentGateway


@dataclass
class PayOrderUseCase:
    order_repo: OrderRepository
    order_service: OrderService
    payment_gateway: IPaymentGateway

    def execute(self, user_id: int, order_id: int):
        order = self.order_repo.get_by_id_and_user(order_id, user_id)
        payment = self.payment_gateway.pay(order)
        if payment.status == payment.status.SUCCEEDED:
            self.order_service.mark_paid(order)
        self.order_repo.save(order)
        return payment
