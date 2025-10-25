"""Dummy payment gateway.

Simulates payment processing by always succeeding and returning a Payment
record.  In a real system, this would integrate with an external
payment provider and handle callbacks.
"""

from __future__ import annotations

from app.application.ports.payment_gateway import IPaymentGateway
from app.domain.entities.order import Order
from app.domain.entities.payment import Payment, PaymentStatus


class DummyPaymentGateway(IPaymentGateway):
    def pay(self, order: Order) -> Payment:
        # Always succeed for demonstration
        return Payment(
            id=None,
            order_id=order.id,
            provider="dummy",
            amount_minor=order.total_minor,
            currency=order.currency,
            status=PaymentStatus.SUCCEEDED,
            reference="DUMMY123",
        )
