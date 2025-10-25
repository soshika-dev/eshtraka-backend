"""Phone number value object.

Simple wrapper around a string to enforce basic formatting.  For the sake
of this demonstration, we perform a minimal check to ensure that the
number contains only digits and has a minimum length.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Phone:
    number: str

    def __post_init__(self) -> None:
        if not self.number.isdigit() or len(self.number) < 10:
            raise ValueError("Invalid phone number")

    def __str__(self) -> str:
        return self.number
