from apps.extensions import db
from .base import BaseModel


class ProductImage(BaseModel):
    __tablename__ = "product_images"

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    image_url = db.Column(
        db.String(500),
        nullable=False
    )

    alt_text = db.Column(
        db.String(255),
        nullable=True
    )

    is_primary = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    sort_order = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )

    product = db.relationship(
        "Product",
        back_populates="images"
    )

    __table_args__ = (
        db.CheckConstraint(
            "sort_order >= 0",
            name="ck_product_image_sort_order"
        ),
    )

    def __repr__(self):
        return f"<ProductImage {self.id} - Product {self.product_id}>"