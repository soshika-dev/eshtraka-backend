"""Payment entity.

Represents a payment attempt for an order.  The status is updated by the
payment gateway implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class PaymentStatus(str, Enum):
    PENDING = "pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"


@dataclass
class Payment:
    id: Optional[int]
    order_id: int
    provider: str
    amount_minor: int
    currency: str
    status: PaymentStatus
    reference: Optional[str] = None
