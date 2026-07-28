from apps.extensions import db
from .base import BaseModel


class Cart(BaseModel):
    __tablename__ = "carts"

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True
    )

    user = db.relationship(
        "User",
        back_populates="cart"
    )

    items = db.relationship(
        "CartItem",
        back_populates="cart",
        cascade="all, delete-orphan",
        lazy=True
    )

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items)

    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items)

    def __repr__(self):
        return f"<Cart User={self.user_id}>"