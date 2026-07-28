from apps.models import Product,Category,OrderItem,Review
from apps import db
from sqlalchemy import or_,func



class ProductService:

    @staticmethod
    def get_featured(limit=8):
        return (
            Product.query
            .filter_by(  is_featured=True, is_active=True)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_new(limit=8):
        return (
            Product.query
            .filter_by(is_active=True)
            .order_by(Product.created_at.desc())
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_by_slug(slug):
        return Product.query.filter_by(
            slug=slug,
            is_active=True
        ).first_or_404()

    @staticmethod
    def get_products(
        page=1,
        per_page=12,
        search=None,
        category_slug=None,
        min_price=None,
        max_price=None,
        featured=None,
        in_stock=None,
        sort="newest",
    ):

        query = Product.query.filter_by(is_active=True)

        # Search
        if search:
            query = query.filter(
                or_(
                    Product.name.ilike(f"%{search}%"),
                    Product.sku.ilike(f"%{search}%"),
                    Product.description.ilike(f"%{search}%")
                )
            )

        # Category
        if category_slug:
            query = query.join(Category).filter(
                Category.slug == category_slug
            )

        # Featured
        if featured:
            query = query.filter(
                Product.is_featured == True
            )

        # Stock
        if in_stock:
            query = query.filter(
                Product.stock > 0
            )

        # Price
        if min_price:
            query = query.filter(
                Product.price >= min_price
            )

        if max_price:
            query = query.filter(
                Product.price <= max_price
            )

        # Sorting
        if sort == "price_low":
            query = query.order_by(Product.price.asc())

        elif sort == "price_high":
            query = query.order_by(Product.price.desc())

        elif sort == "oldest":
            query = query.order_by(Product.created_at.asc())

        else:
            query = query.order_by(Product.created_at.desc())

        return query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
        
    @staticmethod
    def get_related_products(product, limit=4):

        return (
            Product.query
            .filter(
                Product.category_id == product.category_id,
                Product.id != product.id,
                Product.is_active == True
            )
            .limit(limit)
            .all()
        )
    @staticmethod
    def get_new_arrivals(limit=8):

        return (

            Product.query

            .filter_by(is_active=True)

            .order_by(Product.created_at.desc())

            .limit(limit)

            .all()

        )
    @staticmethod
    def get_best_sellers(limit=8):

        return (

            Product.query

            .outerjoin(
                OrderItem,
                Product.id == OrderItem.product_id
            )

            .filter(
                Product.is_active == True
            )

            .group_by(Product.id)

            .order_by(
                func.coalesce(
                    func.sum(OrderItem.quantity),
                    0
                ).desc()
            )

            .limit(limit)

            .all()

        )
    @staticmethod
    def get_featured_reviews(limit=5):

        return (

            Review.query

            .filter(

                Review.rating >= 4
    
            )

            .order_by(

                Review.created_at.desc()

            )

            .limit(limit)

            .all()

        )
    @staticmethod
    def get_all_products(page=1, per_page=12):
        return (
            Product.query
            .filter_by(is_active=True)
            .order_by(Product.created_at.desc())
            .paginate(
               page=page,
                per_page=per_page,
                error_out=False
            )
        )