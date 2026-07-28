from datetime import datetime
from apps.utils.enums import DiscountType
from apps.extensions import db
from .base import BaseModel


class Coupon(BaseModel):
    __tablename__ = "coupons"

    code = db.Column(
        db.String(50),
        unique=True,
        nullable=False,
        index=True
    )

    description = db.Column(
        db.String(255),
        nullable=True
    )

    discount_type = db.Column(
        db.Enum(DiscountType),
        nullable=False
    ) # percentage | fixed

    discount_value = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    minimum_order_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=0
    )

    maximum_discount = db.Column(
        db.Numeric(10, 2),
        nullable=True
    )

    usage_limit = db.Column(
        db.Integer,
        nullable=True
    )
    usages = db.relationship(
        "CouponUsage",
        back_populates="coupon",
        cascade="all, delete-orphan",
        lazy=True
    )

    used_count = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    usage_limit_per_user = db.Column(
        db.Integer,
        nullable=False,
        default=1
    )

    starts_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    expires_at = db.Column(
        db.DateTime,
        nullable=True
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    __table_args__ = (
        db.CheckConstraint(
            "discount_value >= 0",
            name="ck_coupon_discount_value"
        ),
        db.CheckConstraint(
            "minimum_order_amount >= 0",
            name="ck_coupon_minimum_order"
        ),
        db.CheckConstraint(
            "used_count >= 0",
            name="ck_coupon_used_count"
        ),
    )

    @property
    def is_expired(self):
        return (
            self.expires_at is not None
            and datetime.utcnow() > self.expires_at
        )

    @property
    def is_valid(self):
        if not self.is_active:
            return False

        if self.is_expired:
            return False

        if self.usage_limit is not None:
            return self.used_count < self.usage_limit

        return True

    def __repr__(self):
        return f"<Coupon {self.code}>"