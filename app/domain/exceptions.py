"""Custom exceptions used across the domain layer.

These exceptions represent business rule violations and are raised when
invalid operations are attempted.  They should be caught in the application
layer and translated into appropriate HTTP responses.
"""

class DomainError(Exception):
    """Base class for domain-level exceptions."""


class ValidationError(DomainError):
    """Raised when an entity or value object fails validation."""


class NotFoundError(DomainError):
    """Raised when a requested entity cannot be found."""


class InsufficientInventoryError(DomainError):
    """Raised when a product does not have enough stock to satisfy a request."""
