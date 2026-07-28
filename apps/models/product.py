from apps.extensions import db
from .base import BaseModel


class Product(BaseModel):
    __tablename__ = "products"

    name = db.Column(
        db.String(200),
        nullable=False
    )

    slug = db.Column(
        db.String(220),
        unique=True,
        nullable=False,
        index=True
    )

    sku = db.Column(
        db.String(50),
        unique=True,
        nullable=False,
        index=True
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    discount_price = db.Column(
        db.Numeric(10, 2),
        nullable=True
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

    is_featured = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    category = db.relationship(
        "Category",
        back_populates="products"
    )
    wishlist_items = db.relationship(
        "Wishlist",
        back_populates="product",
        cascade="all, delete-orphan",
        lazy=True
    )

    images = db.relationship(
        "ProductImage",
        back_populates="product",
        cascade="all, delete-orphan",
        lazy=True
    )
    reviews = db.relationship(
        "Review",
        back_populates="product",
        cascade="all, delete-orphan",
        lazy=True
    )
    variants = db.relationship(
        "ProductVariant",
        back_populates="product",
        cascade="all, delete-orphan",
        lazy=True
    )
    order_items = db.relationship(
        "OrderItem",
        back_populates="product",
        lazy=True
    )

    __table_args__ = (
        db.CheckConstraint("price >= 0", name="ck_product_price"),
        db.CheckConstraint(
            "discount_price IS NULL OR discount_price <= price",
            name="ck_discount_price"
        ),
        db.CheckConstraint("stock >= 0", name="ck_product_stock"),
    )

    @property
    def final_price(self):
        """Return discounted price if available."""
        return self.discount_price or self.price

    @property
    def in_stock(self):
        """Check if product is available."""
        return self.stock > 0
    @property
    def average_rating(self):

        if not self.reviews:

            return 0

        return round(

            sum(r.rating for r in self.reviews)

            / len(self.reviews),

            1

        )

    def __repr__(self):
        return f"<Product {self.name}>"