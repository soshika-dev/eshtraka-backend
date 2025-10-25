"""Domain events for orders.

In a richer application, these events could be published to a message bus
when orders are created, paid, or cancelled.  Here they are simple marker
classes used by the application layer for side effects (e.g. sending
emails).
"""

from dataclasses import dataclass


@dataclass
class OrderCreated:
    order_id: int
    user_id: int


@dataclass
class OrderPaid:
    order_id: int
    user_id: int
