from apps.extensions import db
from .base import BaseModel


class Wishlist(BaseModel):
    __tablename__ = "wishlists"

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    user = db.relationship(
        "User",
        back_populates="wishlist_items"
    )

    product = db.relationship(
        "Product",
        back_populates="wishlist_items"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "product_id",
            name="uq_user_wishlist_product"
        ),
    )

    def __repr__(self):
        return f"<Wishlist User={self.user_id} Product={self.product_id}>"