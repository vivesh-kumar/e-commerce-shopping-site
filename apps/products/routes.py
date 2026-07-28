from flask import render_template,request
from apps.models import ProductVariant,Product,Category
from . import products_bp
from .services import ProductService
from collections import defaultdict
# ==============================product-Featured=========
@products_bp.route("/")
def home():

    featured = ProductService.get_featured()

    newest = ProductService.get_new()
    featured_reviews = ProductService.get_featured_reviews()

    return render_template(
        "products/home.html",
        featured=featured,
        newest=newest,
        categories=Category.query.filter_by(
            is_active=True
        ).all(),
        new_arrivals=ProductService.get_new_arrivals(),
        best_sellers=ProductService.get_best_sellers(),
        featured_reviews=featured_reviews
    )

# ====================================Product ========================
@products_bp.route("/products")
def products():

    products = ProductService.get_products(
        page=request.args.get("page", 1, type=int),
        per_page=12,
        search=request.args.get("search"),
        category_slug=request.args.get("category"),
        min_price=request.args.get("min", type=float),
        max_price=request.args.get("max", type=float),
        featured=request.args.get("featured", type=bool),
        in_stock=request.args.get("stock", type=bool),
        sort=request.args.get("sort", "newest"),
    )

    return render_template(
        "products/products.html",
        products=products
    )

# =========================================Product-Details=============
@products_bp.route("/<slug>")
def product_detail(slug):

    product = Product.query.filter_by(
        slug=slug,
        is_active=True
    ).first_or_404()

    variants = (
        ProductVariant.query
        .filter_by(
            product_id=product.id,
            is_active=True
        )
        .order_by(
            ProductVariant.color,
            ProductVariant.size
        )
        .all()
    )
    variant_data = [
    {
        "id": variant.id,
        "color": variant.color,
        "size": variant.size,
        "price": float(variant.price),
        "stock": variant.stock,
    }
    for variant in variants
    ]  
    colour_map = defaultdict(list) 
    for variant in variants:
        colour_map[variant.color].append(variant)
    return render_template(
        "products/detail.html",
        product=product,
        variants=variants,
        colour_map=colour_map,
        variants_data=variant_data,
 
    )
# ======shop=======
@products_bp.route("/shop")
def shop():
    page = request.args.get("page", 1, type=int)

    products = ProductService.get_all_products(page=page)

    return render_template(
        "products/shop.html",
        products=products
    )
# ==========product category================
@products_bp.route("/category/<int:category_id>")
def category(category_id):
    category = Category.query.get_or_404(category_id)

    products = Product.query.filter_by(
        category_id=category.id,
        is_active=True
    ).all()

    return render_template(
        "products/category.html",
        category=category,
        products=products
    )