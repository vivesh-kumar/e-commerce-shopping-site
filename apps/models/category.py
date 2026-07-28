from apps.extensions import db
from .base import BaseModel


class Category(BaseModel):
    __tablename__ = "categories"

    name = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    slug = db.Column(
        db.String(180),
        nullable=False,
        unique=True,
        index=True
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    image = db.Column(
        db.String(255),
        nullable=True
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    products = db.relationship(
        "Product",
        back_populates="category",
        lazy=True,
        cascade="all, delete"
    )

    def __repr__(self):
        return f"<Category {self.name}>"