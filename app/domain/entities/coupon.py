"""Coupon entity.

Discount coupons can be percentage based or fixed amount.  Validation
ensures that the coupon is within its validity window and hasn't exceeded
its usage limit.  The `apply_to` method computes the discount given an
order subtotal.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class CouponType(str, Enum):
    PERCENT = "percent"
    FIXED = "fixed"


@dataclass
class Coupon:
    id: Optional[int]
    code: str
    type: CouponType
    value: float  # percent (e.g. 10 for 10%) or minor units if fixed
    min_order_minor: Optional[int] = None
    max_discount_minor: Optional[int] = None
    starts_at: Optional[datetime] = None
    ends_at: Optional[datetime] = None
    usage_limit: Optional[int] = None
    used_count: int = 0

    def is_active(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.utcnow()
        if self.starts_at and now < self.starts_at:
            return False
        if self.ends_at and now > self.ends_at:
            return False
        if self.usage_limit is not None and self.used_count >= self.usage_limit:
            return False
        return True

    def apply_to(self, subtotal: int) -> int:
        """Compute discount (in minor units) based on subtotal."""
        if not self.is_active():
            return 0
        if self.min_order_minor and subtotal < self.min_order_minor:
            return 0
        discount = 0
        if self.type == CouponType.PERCENT:
            discount = int(subtotal * (self.value / 100.0))
        else:
            discount = int(self.value)
        if self.max_discount_minor:
            discount = min(discount, self.max_discount_minor)
        return discount
