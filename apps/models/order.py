from apps.extensions import db
from .base import BaseModel
from apps.utils.enums import (
    OrderStatus,
    PaymentStatus,
    PaymentMethod,
)


class Order(BaseModel):

    __tablename__ = "orders"

    order_number = db.Column(
        db.String(30),
        unique=True,
        nullable=False,
        index=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "users.id",
            ondelete="RESTRICT"
        ),
        nullable=False,
        index=True
    )

    address_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "addresses.id",
            ondelete="RESTRICT"
        ),
        nullable=False
    )

    coupon_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "coupons.id",
            ondelete="SET NULL"
        ),
        nullable=True
    )


    subtotal = db.Column(
        db.Numeric(10,2),
        nullable=False,
        default=0
    )


    discount_amount = db.Column(
        db.Numeric(10,2),
        nullable=False,
        default=0
    )


    shipping_charge = db.Column(
        db.Numeric(10,2),
        nullable=False,
        default=0
    )


    total_amount = db.Column(
        db.Numeric(10,2),
        nullable=False,
        default=0
    )


    status = db.Column(
        db.Enum(OrderStatus),
        nullable=False,
        default=OrderStatus.PENDING,
        index=True
    )


    payment_status = db.Column(
        db.Enum(PaymentStatus),
        nullable=False,
        default=PaymentStatus.PENDING,
        index=True
    )


    payment_method = db.Column(
        db.Enum(PaymentMethod),
        nullable=False
    )


    notes = db.Column(
        db.Text
    )


    # Relationships

    user = db.relationship(
        "User",
        back_populates="orders"
    )


    address = db.relationship(
        "Address",
        back_populates="orders"
    )


    coupon = db.relationship(
        "Coupon"
    )


    items = db.relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan",
        lazy="select"
    )


    __table_args__ = (

        db.CheckConstraint(
            "subtotal >= 0",
            name="check_order_subtotal"
        ),

        db.CheckConstraint(
            "discount_amount >= 0",
            name="check_order_discount"
        ),

        db.CheckConstraint(
            "shipping_charge >= 0",
            name="check_order_shipping"
        ),

        db.CheckConstraint(
            "total_amount >= 0",
            name="check_order_total"
        ),
    )


    def __repr__(self):
        return f"<Order {self.order_number}>"