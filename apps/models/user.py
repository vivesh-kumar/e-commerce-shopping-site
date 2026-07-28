from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from apps.extensions import db



from apps.utils.enums import UserRole
from .base import BaseModel



class User(UserMixin, BaseModel):
    __tablename__ = "users"

    first_name = db.Column(
        db.String(100),
        nullable=False
    )

    last_name = db.Column(
        db.String(100),
        nullable=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False,
        index=True
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False,
        index=True
    )

    phone = db.Column(
        db.String(20),
        unique=True,
        nullable=True
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    role = db.Column(
        db.Enum(UserRole),
        nullable=False,
        default=UserRole.CUSTOMER
    )

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    is_email_verified = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    profile_image = db.Column(
        db.String(255),
        nullable=True
    )

    # -----------------------------
    # Relationships
    # -----------------------------

    addresses = db.relationship(
        "Address",
        back_populates="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    orders = db.relationship(
        "Order",
        back_populates="user",
        lazy=True,
        cascade="all, delete-orphan"
    )
    cart = db.relationship(
        "Cart",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    cart_items = db.relationship(
        "Cart",
        back_populates="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    wishlist_items = db.relationship(
        "Wishlist",
        back_populates="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    reviews = db.relationship(
        "Review",
        back_populates="user",
        lazy=True,
        cascade="all, delete-orphan"
    )
    coupon_usages = db.relationship(
        "CouponUsage",
        back_populates="user",
        cascade="all, delete-orphan",
        lazy=True
    )
    

    # -----------------------------
    # Password Helpers
    # -----------------------------

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def is_admin(self):
        return self.role == UserRole.ADMIN
    @property
    def order_count(self):
        return len(self.orders)
    @property
    def total_spent(self):
        return sum(order.total_amount for order in self.orders)

    def __repr__(self):
        return f"<User {self.email}>"
from apps.extensions import login_manager


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))