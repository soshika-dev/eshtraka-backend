"""SQLAlchemy implementation of the coupon repository."""

from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.domain.entities.coupon import Coupon, CouponType
from app.infrastructure.db.models.coupon_model import CouponModel


class CouponRepository:
    def __init__(self, container: "Container") -> None:  # type: ignore[name-defined]
        self.container = container

    def _model_to_entity(self, model: CouponModel) -> Coupon:
        return Coupon(
            id=model.id,
            code=model.code,
            type=model.type,
            value=model.value,
            min_order_minor=model.min_order_minor,
            max_discount_minor=model.max_discount_minor,
            starts_at=model.starts_at,
            ends_at=model.ends_at,
            usage_limit=model.usage_limit,
            used_count=model.used_count,
        )

    def get_by_code(self, code: str) -> Optional[Coupon]:
        with self.container.get_db() as session:
            model = session.query(CouponModel).filter(CouponModel.code == code).first()
            return self._model_to_entity(model) if model else None
