from apps.extensions import db
from .base import BaseModel


class CartItem(BaseModel):
    __tablename__ = "cart_items"

    cart_id = db.Column(
        db.Integer,
        db.ForeignKey("carts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    variant_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "product_variants.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    quantity = db.Column(
        db.Integer,
        nullable=False,
        default=1
    )

    unit_price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    cart = db.relationship(
        "Cart",
        back_populates="items"
    )

    variant = db.relationship(
        "ProductVariant",
        back_populates="cart_items"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "cart_id",
            "variant_id",
            name="uq_cart_variant"
        ),
        db.CheckConstraint(
            "quantity > 0",
            name="ck_cart_item_quantity"
        ),
    )

    @property
    def subtotal(self):
        return self.unit_price * self.quantity

    def __repr__(self):
        return (
            f"<CartItem "
            f"Cart={self.cart_id} "
            f"Variant={self.variant_id}>"
        )