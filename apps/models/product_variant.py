from apps.extensions import db
from .base import BaseModel


class ProductVariant(BaseModel):
    __tablename__ = "product_variants"

    product_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "products.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )

    sku = db.Column(
        db.String(100),
        unique=True,
        nullable=False,
        index=True
    )

    color = db.Column(
        db.String(50),
        nullable=False,
        index=True
    )

    size = db.Column(
        db.String(20),
        nullable=False,
        index=True
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    stock = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    product = db.relationship(
        "Product",
        back_populates="variants"
    )
    cart_items = db.relationship(
        "CartItem",
        back_populates="variant",
        cascade="all, delete-orphan",
        lazy=True
    )
    order_items = db.relationship(
        "OrderItem",
        back_populates="variant"
    )

    __table_args__ = (

        db.UniqueConstraint(
            "product_id",
            "color",
            "size",
            name="uq_product_variant"
        ),

        db.CheckConstraint(
            "price >= 0",
            name="ck_variant_price"
        ),

        db.CheckConstraint(
            "stock >= 0",
            name="ck_variant_stock"
        ),
    )

    def __repr__(self):
        return (
            f"<Variant "
            f"{self.product_id} "
            f"{self.color} "
            f"{self.size}>"
        )