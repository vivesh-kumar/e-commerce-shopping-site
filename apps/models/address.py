from apps.extensions import db
from .base import BaseModel


class Address(BaseModel):
    __tablename__ = "addresses"

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    phone = db.Column(
        db.String(20),
        nullable=False
    )

    address_line_1 = db.Column(
        db.String(255),
        nullable=False
    )

    address_line_2 = db.Column(
        db.String(255),
        nullable=True
    )

    landmark = db.Column(
        db.String(150),
        nullable=True
    )

    city = db.Column(
        db.String(100),
        nullable=False
    )

    state = db.Column(
        db.String(100),
        nullable=False
    )

    country = db.Column(
        db.String(100),
        nullable=False,
        default="India"
    )

    postal_code = db.Column(
        db.String(20),
        nullable=False
    )

    address_type = db.Column(
        db.String(20),
        nullable=False,
        default="home"
    )

    is_default = db.Column(
        db.Boolean,
        nullable=False,
        default=False
    )

    user = db.relationship(
        "User",
        back_populates="addresses"
    )
    orders = db.relationship(
        "Order",
        back_populates="address",
        lazy=True
    )

    def __repr__(self):
        return f"<Address {self.full_name} - {self.city}>"