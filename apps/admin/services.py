from apps.models import (
    User,
    Product,
    Category,
    Order, ProductImage,ProductVariant
)
import os
import uuid
from sqlalchemy import or_
from werkzeug.utils import secure_filename
from apps.utils.enums import (OrderStatus, OrderStatus,
    PaymentStatus)
from apps.extensions import db
class  AdminProductService:
    

    @staticmethod
    def dashboard_stats():

        recent_orders = (
            Order.query
            .order_by(Order.created_at.desc())
            .limit(10)
            .all()
        )

        return {
            "users": User.query.count(),
            "products": Product.query.count(),
            "categories": Category.query.count(),
            "orders": Order.query.count(),
            "pending_orders": Order.query.filter_by(
                status=OrderStatus.PENDING
            ).count(),
            "low_stock": Product.query.filter(
                Product.stock <= 10
            ).count(),
            "recent_orders": recent_orders,
        }
        
    @staticmethod
    def get_products():
        

        return (
            Product.query
            .order_by(Product.created_at.desc())
        )
    @staticmethod
    def create_product(form):
        """
        Create a new product.
        """

        product = Product(

            name=form.name.data.strip(),

            sku=form.sku.data.strip().upper(),
            slug=form.slug.data.strip().lower(),
            category_id=form.category_id.data,

            description=form.description.data,

            price=form.price.data,

            discount_price=form.discount_price.data,

            stock=form.stock.data,

            is_featured=form.is_featured.data,

            is_active=form.is_active.data

        )

        db.session.add(product)

        db.session.commit()

        return product
        
    @staticmethod
    def update_product(product, form):

        product.name = form.name.data.strip()

        product.sku = form.sku.data.strip().upper()
        product.slug = form.slug.data.strip().lower()
        product.category_id = form.category_id.data

        product.description = form.description.data

        product.price = form.price.data

        product.discount_price = form.discount_price.data

        product.stock = form.stock.data

        product.is_featured = form.is_featured.data

        product.is_active = form.is_active.data

        db.session.commit()

        return product
    
    @staticmethod
    def upload_product_image(product, image_file):

        if not image_file:
            raise ValueError("Please select an image.")

        filename = secure_filename(image_file.filename)

        extension = filename.rsplit(".", 1)[1].lower()

        new_filename = (
            f"{uuid.uuid4().hex}.{extension}"
        )

        upload_folder = os.path.join(
            "apps",
            "static",
            "uploads",
            "products"
        )

        os.makedirs(
            upload_folder,
            exist_ok=True
        )

        image_file.save(
            os.path.join(
                upload_folder,
                new_filename
            )
        )

        images = ProductImage(

            product_id=product.id,

            image_url=f"uploads/products/{new_filename}"

        )

        db.session.add(images)

        db.session.commit()

        return images
    @staticmethod
    def set_primary_image(image):

        ProductImage.query.filter_by(
            product_id=image.product_id
        ).update(
            {"is_primary": False}
        )

        image.is_primary = True

        db.session.commit()


    @staticmethod
    def delete_product_image(image):

        path = os.path.join(
            "apps",
            "static",
            image.image_url
        )

        if os.path.exists(path):

            os.remove(path)

        db.session.delete(image)

        db.session.commit()
# ============================category Services==============
from apps.models import Category


class AdminCategoryService:

    ...

    @staticmethod
    def get_categories():

        return (
            Category.query
            .order_by(Category.name)
        )


    @staticmethod
    def create_category(form):

        existing = Category.query.filter_by(
            name=form.name.data.strip()
        ).first()

        if existing:
            raise ValueError(
                "Category already exists."
            )

        category = Category(

            name=form.name.data.strip(),
            slug=form.slug.data.strip(),
            description=form.description.data,

            is_active=form.is_active.data

        )

        db.session.add(category)

        db.session.commit()

        return category


    @staticmethod
    def update_category(category, form):

        existing = Category.query.filter(

            Category.name == form.name.data.strip(),

            Category.id != category.id

        ).first()

        if existing:
            raise ValueError(
                "Category already exists."
            )

        category.name = form.name.data.strip()

        category.description = form.description.data

        category.is_active = form.is_active.data

        db.session.commit()

        return category
    @staticmethod
    def upload_product_image(category, image_file):

        if not image_file:
            raise ValueError("Please select an image.")

        filename = secure_filename(image_file.filename)

        extension = filename.rsplit(".", 1)[1].lower()

        new_filename = (
            f"{uuid.uuid4().hex}.{extension}"
        )

        upload_folder = os.path.join(
            "apps",
            "static",
            "uploads",
            "products"
        )

        os.makedirs(
            upload_folder,
            exist_ok=True
        )

        image_file.save(
            os.path.join(
                upload_folder,
                new_filename
            )
        )

        image = ProductImage(

            category_id=category.id,

            image_path=f"uploads/products/{new_filename}"

        )

        db.session.add(image)

        db.session.commit()

        return image


    @staticmethod
    def delete_category(category):

        if category.products:

            raise ValueError(
                "Cannot delete category with products."
            )

        db.session.delete(category)

        db.session.commit()
        
# ==================Coupons Service==================
from apps import db
from apps.models import Coupon


class AdminCouponService:

    ...

    @staticmethod
    def get_coupons():

        return (
            Coupon.query
            .order_by(Coupon.created_at.desc())
        )


    @staticmethod
    def create_coupon(form):

        existing = Coupon.query.filter_by(
            code=form.code.data.upper()
        ).first()

        if existing:
            raise ValueError(
                "Coupon code already exists."
            )

        coupon = Coupon(

            code=form.code.data.upper(),

            discount_type=form.discount_type.data,

            discount_value=form.discount_value.data,

            minimum_order_amount=form.minimum_order_amount.data,

            maximum_discount=form.maximum_discount.data,

            usage_limit=form.usage_limit.data,

            per_user_limit=form.per_user_limit.data,

            starts_at=form.starts_at.data,

            expires_at=form.expires_at.data,

            is_active=form.is_active.data

        )

        db.session.add(coupon)

        db.session.commit()

        return coupon


    @staticmethod
    def update_coupon(coupon, form):

        existing = Coupon.query.filter(

            Coupon.code == form.code.data.upper(),

            Coupon.id != coupon.id

        ).first()

        if existing:
            raise ValueError(
                "Coupon code already exists."
            )

        coupon.code = form.code.data.upper()

        coupon.discount_type = form.discount_type.data

        coupon.discount_value = form.discount_value.data

        coupon.minimum_order_amount = form.minimum_order_amount.data

        coupon.maximum_discount = form.maximum_discount.data

        coupon.usage_limit = form.usage_limit.data

        coupon.per_user_limit = form.per_user_limit.data

        coupon.starts_at = form.starts_at.data

        coupon.expires_at = form.expires_at.data

        coupon.is_active = form.is_active.data

        db.session.commit()

        return coupon


    @staticmethod
    def delete_coupon(coupon):

        db.session.delete(coupon)

        db.session.commit()
        
# ====================Order service==================
VALID_TRANSITIONS = {
    OrderStatus.PENDING: [
        OrderStatus.CONFIRMED,
        OrderStatus.CANCELLED,
    ],
    OrderStatus.CONFIRMED: [
        OrderStatus.PROCESSING,
        OrderStatus.CANCELLED,
    ],
    OrderStatus.PROCESSING: [
        OrderStatus.SHIPPED,
    ],
    OrderStatus.SHIPPED: [
        OrderStatus.DELIVERED,
    ],
    OrderStatus.DELIVERED: [],
    OrderStatus.CANCELLED: [],
}
class OrderService:

    @staticmethod
    def get_orders(
        search=None,
        status=None,
        payment_status=None
    ):

        query = Order.query.join(User)

        if search:

            search = search.strip()

            query = query.filter(

                or_(

                    Order.order_number.ilike(
                        f"%{search}%"
                    ),

                    User.first_name.ilike(
                        f"%{search}%"
                    ),

                    User.last_name.ilike(
                        f"%{search}%"
                    ),

                    User.email.ilike(
                        f"%{search}%"
                    )

                )

            )

        if status:

            query = query.filter(
                Order.status == OrderStatus(status)
            )

        if payment_status:

            query = query.filter(
                Order.payment_status ==
                PaymentStatus(payment_status)
            )

        return query.order_by(
            Order.created_at.desc()
        )


    @staticmethod
    def get_order(order_id):

        return Order.query.get_or_404(order_id)


    @staticmethod
    def update_order_status(
        order,
        status
    ):

        try:

            order.status = OrderStatus(status)

            db.session.commit()

        except Exception:

            db.session.rollback()

            raise ValueError(
                "Invalid order status."
            )


    @staticmethod
    def update_payment_status(
        order,
        payment_status
    ):

        try:

            order.payment_status = (
                PaymentStatus(payment_status)
            )

            db.session.commit()

        except Exception:

            db.session.rollback()

            raise ValueError(
                "Invalid payment status."
            )
            
            
# ====================UserService========
class UserService:

    @staticmethod
    def get_users(
        search=None,
        role=None,
        is_active=None
    ):
        """
        Get users with optional filters.
        """

        query = User.query

        if search:

            search = search.strip()

            query = query.filter(

                or_(

                    User.first_name.ilike(
                        f"%{search}%"
                    ),

                    User.last_name.ilike(
                        f"%{search}%"
                    ),

                    User.email.ilike(
                        f"%{search}%"
                    )

                )

            )

        if role:

            query = query.filter(
                User.role == role
            )

        if is_active is not None:

            query = query.filter(
                User.is_active == is_active
            )

        return query.order_by(
            User.created_at.desc()
        )


    @staticmethod
    def get_user(user_id):

        return User.query.get_or_404(user_id)


    @staticmethod
    def activate(user):

        user.is_active = True

        db.session.commit()


    @staticmethod
    def deactivate(user):

        user.is_active = False

        db.session.commit()


    @staticmethod
    def total_spent(user):

        total = 0

        for order in user.orders:

            total += float(
                order.total_amount
            )

        return total
    
# ========================Variant Services=========
class AdminVariantService:

    @staticmethod
    def get_variants(product_id):

        return (
            ProductVariant.query
            .filter_by(
                product_id=product_id
            )
            .order_by(
                ProductVariant.color,
                ProductVariant.size
            )
        )


    @staticmethod
    def create_variant(product, form):

        existing = ProductVariant.query.filter_by(

            product_id=product.id,

            color=form.color.data.strip(),

            size=form.size.data.strip()

        ).first()

        if existing:

            raise ValueError(
                "Variant already exists."
            )

        sku = form.sku.data.strip().upper()

        if ProductVariant.query.filter_by(
            sku=sku
        ).first():

            raise ValueError(
                "SKU already exists."
            )

        variant = ProductVariant(

            product_id=product.id,

            sku=sku,

            color=form.color.data.strip(),

            size=form.size.data.strip().upper(),

            price=form.price.data,

            stock=form.stock.data,

            is_active=form.is_active.data

        )

        db.session.add(variant)

        db.session.commit()

        return variant


    @staticmethod
    def update_variant(variant, form):

        sku = form.sku.data.strip().upper()

        existing = ProductVariant.query.filter(

            ProductVariant.sku == sku,

            ProductVariant.id != variant.id

        ).first()

        if existing:

            raise ValueError(
                "SKU already exists."
            )

        duplicate = ProductVariant.query.filter(

            ProductVariant.product_id == variant.product_id,

            ProductVariant.color == form.color.data.strip(),

            ProductVariant.size == form.size.data.strip().upper(),

            ProductVariant.id != variant.id

        ).first()

        if duplicate:

            raise ValueError(
                "Variant already exists."
            )

        variant.sku = sku

        variant.color = form.color.data.strip()

        variant.size = form.size.data.strip().upper()

        variant.price = form.price.data

        variant.stock = form.stock.data

        variant.is_active = form.is_active.data

        db.session.commit()

        return variant


    @staticmethod
    def delete_variant(variant):

        db.session.delete(variant)

        db.session.commit()