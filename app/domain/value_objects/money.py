"""Money value object.

Stores an amount in the smallest currency units (e.g. Iranian Rial).  The
currency code is stored separately to avoid ambiguity.  All arithmetic
operations return new instances and do not mutate existing objects.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Money:
    amount: int
    currency: str

    def __post_init__(self) -> None:
        if self.amount < 0:
            raise ValueError("Money amount cannot be negative")
        if not self.currency:
            raise ValueError("Currency must be provided")

    def add(self, other: "Money") -> "Money":
        self._ensure_same_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def subtract(self, other: "Money") -> "Money":
        self._ensure_same_currency(other)
        if other.amount > self.amount:
            raise ValueError("Cannot subtract more than current amount")
        return Money(self.amount - other.amount, self.currency)

    def multiply(self, factor: int) -> "Money":
        return Money(self.amount * factor, self.currency)

    def _ensure_same_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise ValueError("Currencies must match for arithmetic operations")

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"
