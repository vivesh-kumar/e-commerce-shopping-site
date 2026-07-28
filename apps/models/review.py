from sqlalchemy import CheckConstraint
from apps.extensions import db
from apps.models.base import BaseModel


class Review(BaseModel):
    __tablename__ = "reviews"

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

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    title = db.Column(
        db.String(150),
        nullable=True
    )

    comment = db.Column(
        db.Text,
        nullable=True
    )

    is_verified_purchase = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    is_approved = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="reviews"
    )

    product = db.relationship(
        "Product",
        back_populates="reviews"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "product_id",
            name="uq_review_user_product"
        ),
        CheckConstraint(
            "rating >= 1 AND rating <= 5",
            name="ck_review_rating"
        ),
    )

    def __repr__(self):
        return f"<Review {self.rating}⭐>"