from apps.extensions import db
from .base import BaseModel


class OrderItem(BaseModel):
    __tablename__ = "order_items"

    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    product_name = db.Column(
        db.String(200),
        nullable=False
    )

    product_sku = db.Column(
        db.String(50),
        nullable=False
    )

    unit_price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        nullable=False
    )

    total_price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )
    variant_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "product_variants.id",
            ondelete="SET NULL"
        ),
            nullable=True,
            index=True
        )

    color = db.Column(
        db.String(50),
        nullable=False
    )

    size = db.Column(
        db.String(20),
        nullable=False
    )

    order = db.relationship(
        "Order",
        back_populates="items"
    )

    product = db.relationship(
        "Product",
        back_populates="order_items"
    )

    variant = db.relationship(
        "ProductVariant",
        back_populates="order_items"
    )

    __table_args__ = (
        db.CheckConstraint(
            "quantity > 0",
            name="ck_order_item_quantity"
        ),
        db.CheckConstraint(
            "unit_price >= 0",
            name="ck_order_item_unit_price"
        ),
        db.CheckConstraint(
            "total_price >= 0",
            name="ck_order_item_total_price"
        ),
    )

    def __repr__(self):
        return (
            f"<OrderItem "
            f"Order={self.order_id} "
            f"Product={self.product_name}>"
        )