"""Logging setup for the application.

Structured logging is configured here via the stdlib's `logging` module and
`structlog`.  Each request is tagged with a unique request ID for easier
tracing.  Logs are output in JSON format by default.

Use `configure_logging(settings)` at app start to configure handlers.
"""

import logging
import sys
from typing import Any, Dict

import structlog


def configure_logging(settings: "Settings") -> None:  # noqa: F821
    """Configure the root logger and structlog.

    Parameters
    ----------
    settings: Settings
        The application settings (unused presently but reserved for
        future toggles).
    """
    # Configure the basic logging for the root logger
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(message)s",
    )

    def add_request_id(logger: logging.Logger, method: str, event_dict: Dict[str, Any]) -> Dict[str, Any]:
        """Add a request_id to the log record if present in contextvars.

        If no request ID is set, it is simply omitted.  The Flask app
        attaches the `request_id` to the context for each request via
        middleware.
        """
        from flask import g

        request_id = getattr(g, "request_id", None)
        if request_id:
            event_dict["request_id"] = request_id
        return event_dict

    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            add_request_id,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        cache_logger_on_first_use=True,
    )
