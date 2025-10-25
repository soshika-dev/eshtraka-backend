"""Celery application configuration.

The Celery app is optional and enabled via the `CELERY_ENABLED` flag in
settings.  Tasks can be defined elsewhere in the codebase and imported
here to ensure registration.
"""

from __future__ import annotations

import os
from celery import Celery

from app.config.settings import get_settings

settings = get_settings()

celery_app = Celery(
    "ecommerce",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

# Auto-discover tasks in a tasks submodule when present
celery_app.conf.autodiscover_tasks(['app'])
