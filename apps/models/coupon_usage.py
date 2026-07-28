from apps.extensions import db
from apps.models.base import BaseModel


class CouponUsage(BaseModel):
    __tablename__ = "coupon_usages"

    coupon_id = db.Column(
        db.Integer,
        db.ForeignKey("coupons.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id", ondelete="SET NULL"),
        nullable=True,
        unique=True
    )

    discount_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=0
    )

    coupon = db.relationship(
        "Coupon",
        back_populates="usages"
    )

    user = db.relationship(
        "User",
        back_populates="coupon_usages"
    )

    order = db.relationship(
        "Order"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "coupon_id",
            "user_id",
            name="uq_coupon_user"
        ),
    )

    def __repr__(self):
        return (
            f"<CouponUsage coupon={self.coupon_id} "
            f"user={self.user_id}>"
        )