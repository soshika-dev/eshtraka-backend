"""SKU (Stock Keeping Unit) value object.

Represents a unique identifier for a product variant.  A simple wrapper
around a string with basic validation to ensure it is non-empty and
uppercase.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SKU:
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("SKU cannot be empty")
        object.__setattr__(self, "value", self.value.upper())

    def __str__(self) -> str:
        return self.value
