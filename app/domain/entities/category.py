"""Category entity.

Categories form a tree; each category can have a parent.  The slug is
unique and used in product URLs.  For simplicity, we only model the
minimal fields here.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Category:
    id: Optional[int]
    slug: str
    name: str
    parent_id: Optional[int] = None
    is_active: bool = True
