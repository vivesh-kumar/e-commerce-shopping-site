from datetime import date
from sqlalchemy import func,extract
from apps.extensions import db
from apps.models import (Order,OrderItem,
                         Product,Category,User,ProductVariant)
from apps.utils.enums import (
    OrderStatus,
    PaymentStatus
)


class SalesReportService:

    @staticmethod
    def dashboard():

        today = date.today()

        completed = Order.query.filter(
            Order.status == OrderStatus.DELIVERED
        )

        today_sales = completed.filter(
            func.date(Order.created_at) == today
        ).with_entities(
            func.coalesce(
                func.sum(Order.total_amount),
                0
            )
        ).scalar()

        month_sales = completed.filter(
            func.extract(
                "month",
                Order.created_at
            ) == today.month,

            func.extract(
                "year",
                Order.created_at
            ) == today.year

        ).with_entities(
            func.coalesce(
                func.sum(Order.total_amount),
                0
            )
        ).scalar()

        year_sales = completed.filter(
            func.extract(
                "year",
                Order.created_at
            ) == today.year
        ).with_entities(
            func.coalesce(
                func.sum(Order.total_amount),
                0
            )
        ).scalar()

        total_orders = Order.query.count()

        pending_orders = Order.query.filter_by(
            status=OrderStatus.PENDING
        ).count()

        delivered_orders = Order.query.filter_by(
            status=OrderStatus.DELIVERED
        ).count()

        cancelled_orders = Order.query.filter_by(
            status=OrderStatus.CANCELLED
        ).count()

        paid_orders = Order.query.filter_by(
            payment_status=PaymentStatus.PAID
        ).count()

        revenue = completed.with_entities(
            func.coalesce(
                func.sum(Order.total_amount),
                0
            )
        ).scalar()

        return {

            "today_sales": today_sales,

            "month_sales": month_sales,

            "year_sales": year_sales,

            "revenue": revenue,

            "orders": total_orders,

            "pending": pending_orders,

            "delivered": delivered_orders,

            "cancelled": cancelled_orders,

            "paid": paid_orders

        }
    @staticmethod
    def monthly_sales():

        current_year = date.today().year

        results = (
            Order.query
            .filter(
                Order.status == OrderStatus.DELIVERED,
                extract("year", Order.created_at) == current_year
            )
            .with_entities(
                extract("month", Order.created_at).label("month"),
                func.sum(Order.total_amount).label("total")
            )
            .group_by(
                extract("month", Order.created_at)
            )
            .all()
        )

        months = [0] * 12

        for row in results:

            month = int(row.month)

            months[month - 1] = float(row.total)

        return months
    @staticmethod
    def top_products(limit=10):

        return (

            db.session.query(

                OrderItem.product_name,

                func.sum(
                    OrderItem.quantity
                ).label("sold")

            )

            .group_by(
                OrderItem.product_name
            )

            .order_by(
                func.sum(
                    OrderItem.quantity
                ).desc()
            )

            .limit(limit)

            .all()

        )
        
# =======================ProdcutReport==========
class ProductReportService:

    @staticmethod
    def top_selling(limit=10):

        return (
            db.session.query(
                Product,
                func.coalesce(
                    func.sum(OrderItem.quantity),
                    0
                ).label("sold")
            )
            .outerjoin(
                OrderItem,
                Product.id == OrderItem.product_id
            )
            .group_by(Product.id)
            .order_by(
                func.sum(OrderItem.quantity).desc()
            )
            .limit(limit)
            .all()
        )


    @staticmethod
    def least_selling(limit=10):

        return (
            db.session.query(
                Product,
                func.coalesce(
                    func.sum(OrderItem.quantity),
                    0
                ).label("sold")
            )
            .outerjoin(
                OrderItem,
                Product.id == OrderItem.product_id
            )
            .group_by(Product.id)
            .order_by(
                func.sum(OrderItem.quantity).asc()
            )
            .limit(limit)
            .all()
        )


    @staticmethod
    def low_stock(limit=10):

        return (
            Product.query
            .filter(Product.stock <= 10)
            .order_by(Product.stock.asc())
            .limit(limit)
            .all()
        )


    @staticmethod
    def out_of_stock():

        return (
            Product.query
            .filter(Product.stock == 0)
            .order_by(Product.name)
            .all()
        )


    @staticmethod
    def inventory_value():

        total = 0

        for product in Product.query.all():

            total += (
                float(product.price)
                * product.stock
            )

        return total


    @staticmethod
    def category_sales():

        return (
            db.session.query(
                Category.name,
                func.coalesce(
                    func.sum(OrderItem.quantity),
                    0
                ).label("sold")
            )
            .join(
                Product,
                Product.category_id == Category.id
            )
            .outerjoin(
                OrderItem,
                Product.id == OrderItem.product_id
            )
            .group_by(Category.id)
            .order_by(
                func.sum(OrderItem.quantity).desc()
            )
            .all()
        )
# =========================CustomerReport====================
class CustomerReportService:

    @staticmethod
    def total_customers():

        return User.query.count()


    @staticmethod
    def new_customers():

        return (
            User.query
            .order_by(User.created_at.desc())
            .limit(10)
            .all()
        )


    @staticmethod
    def top_customers(limit=10):

        return (
            db.session.query(
                User,
                func.coalesce(
                    func.sum(Order.total_amount),
                    0
                ).label("spent")
            )
            .outerjoin(
                Order,
                User.id == Order.user_id
            )
            .filter(
                Order.status == OrderStatus.DELIVERED
            )
            .group_by(User.id)
            .order_by(
                func.sum(Order.total_amount).desc()
            )
            .limit(limit)
            .all()
        )


    @staticmethod
    def highest_order_count(limit=10):

        return (
            db.session.query(
                User,
                func.count(Order.id).label("orders")
            )
            .outerjoin(
                Order,
                User.id == Order.user_id
            )
            .group_by(User.id)
            .order_by(
                func.count(Order.id).desc()
            )
            .limit(limit)
            .all()
        )


    @staticmethod
    def average_order_value():

        avg = (
            db.session.query(
                func.avg(Order.total_amount)
            )
            .filter(
                Order.status == OrderStatus.DELIVERED
            )
            .scalar()
        )

        return float(avg or 0)
    
# ================InvertoryRepost=============
class InventoryReportService:

    LOW_STOCK = 10


    @staticmethod
    def total_products():

        return Product.query.count()


    @staticmethod
    def inventory_value():

        total = 0

        for product in Product.query.all():

            total += (
                float(product.price)
                * product.stock
            )

        return total


    @staticmethod
    def low_stock():

        return (
            Product.query
            .filter(
                Product.stock <= InventoryReportService.LOW_STOCK
            )
            .order_by(Product.stock.asc())
            .all()
        )


    @staticmethod
    def out_of_stock():

        return (
            Product.query
            .filter(Product.stock == 0)
            .all()
        )


    @staticmethod
    def highest_stock(limit=10):

        return (
            Product.query
            .order_by(Product.stock.desc())
            .limit(limit)
            .all()
        )


    @staticmethod
    def stock_summary():

        return {

            "total_products": Product.query.count(),

            "low_stock": Product.query.filter(
                Product.stock <= InventoryReportService.LOW_STOCK
            ).count(),

            "out_of_stock": Product.query.filter(
                Product.stock == 0
            ).count(),

            "inventory_value": InventoryReportService.inventory_value()

        }
        
# =========================SaledDetailService=====
class SalesDetailService:

    @staticmethod
    def get_sales(start_date=None, end_date=None):

        query = Order.query.filter(
            Order.status == OrderStatus.DELIVERED
        )

        if start_date:

            query = query.filter(
                func.date(Order.created_at) >= start_date
            )

        if end_date:

            query = query.filter(
                func.date(Order.created_at) <= end_date
            )

        orders = (
            query
            .order_by(Order.created_at.desc())
            .all()
        )

        revenue = sum(
            float(order.total_amount)
            for order in orders
        )

        subtotal = sum(
            float(order.subtotal)
            for order in orders
        )

        discount = sum(
            float(order.discount_amount)
            for order in orders
        )

        shipping = sum(
            float(order.shipping_charge)
            for order in orders
        )

        average_order = (
            revenue / len(orders)
            if orders else 0
        )

        return {

            "orders": orders,

            "total_orders": len(orders),

            "revenue": revenue,

            "subtotal": subtotal,

            "discount": discount,

            "shipping": shipping,

            "average_order": average_order

        }
# =========================Product variant===========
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