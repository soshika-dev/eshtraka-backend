"""Payment gateway abstraction."""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.domain.entities.order import Order
from app.domain.entities.payment import Payment


class IPaymentGateway(ABC):
    @abstractmethod
    def pay(self, order: Order) -> Payment:
        """Execute a payment for the given order and return a Payment record."""
        raise NotImplementedError
