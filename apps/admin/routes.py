from flask import Blueprint
from flask import render_template,request,redirect,flash,url_for
from apps.extensions import db
from apps.utils.enums import (
    OrderStatus,
    PaymentStatus
)
from sqlalchemy import or_
from .decorators import admin_required
from apps.admin.services import (AdminProductService, UserService,
                                 OrderService,AdminVariantService,
                                 AdminCategoryService,AdminCouponService)
from apps.models import (Category,Coupon,
                         Product,ProductImage,Order,User,ProductVariant,)
from apps.admin.forms import (ProductForm,CouponForm, ProductVariantForm,
                              ProductImageForm,CategoryForm)
admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin",
    template_folder="../../templates/admin"
)

@admin_bp.route("/")
@admin_required
def dashboard():

    stats = AdminProductService.dashboard_stats()

    return render_template(
        "admin/dashboard.html",
        stats=stats
    )

# =================Product======================
@admin_bp.route("/products")
@admin_required
def products():

    page = request.args.get(
        "page",
        1,
        type=int
    )

    pagination = (
        AdminProductService
        .get_products()
        .paginate(
            page=page,
            per_page=15,
            error_out=False
        )
    )
    categories = Category.query.order_by(Category.name).all()
    return render_template(
        "admin/products/list.html",
        products=pagination.items,
        pagination=pagination,
        categories=categories
    )
    
# =============Create product===================
@admin_bp.route("/products/create", methods=["GET", "POST"])
@admin_required
def create_product():

    form = ProductForm()
    form.set_category_choices()

    if form.validate_on_submit():

        # Check duplicate SKU
        existing = Product.query.filter_by(
            sku=form.sku.data.strip()
        ).first()

        if existing:

            flash(
                "SKU already exists.",
                "danger"
            )

            return render_template(
                "admin/products/create.html",
                form=form
            )

        product = AdminProductService.create_product(form)

        flash(
            "Product created successfully.",
            "success"
        )

        return redirect(
            url_for("admin.products")
        )

    return render_template(
        "admin/products/create.html",
        form=form
    )
    
# ======================Edit Product=======================
@admin_bp.route(
    "/products/<int:product_id>/edit",
    methods=["GET", "POST"]
)
@admin_required
def edit_product(product_id):

    product = Product.query.get_or_404(product_id)

    form = ProductForm(obj=product)
    form.set_category_choices()

    if form.validate_on_submit():

        existing = Product.query.filter(
            Product.sku == form.sku.data.strip().upper(),
            Product.id != product.id
        ).first()

        if existing:

            flash(
                "SKU already exists.",
                "danger"
            )

            return render_template(
                "admin/products/edit.html",
                form=form,
                product=product
            )

        AdminProductService.update_product(
            product,
            form
        )

        flash(
            "Product updated successfully.",
            "success"
        )

        return redirect(
            url_for("admin.products")
        )

    return render_template(
        "admin/products/edit.html",
        form=form,
        product=product
    )
# ===============product image upload =================
@admin_bp.route(
    "/products/<int:product_id>/images",
    methods=["GET", "POST"]
)
@admin_required
def product_images(product_id):

    product = Product.query.get_or_404(product_id)

    form = ProductImageForm()

    if form.validate_on_submit():

        try:

            AdminProductService.upload_product_image(
                product,
                form.images.data
            )

            flash(
                "Image uploaded successfully.",
                "success"
            )

            return redirect(
                url_for(
                    "admin.product_images",
                    product_id=product.id
                )
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/products/images.html",
        product=product,
        form=form
    )
    
    # ===================add primary image =================
@admin_bp.route(
    "/images/<int:image_id>/primary",
    methods=["POST"]
)
    
@admin_required
def set_primary_image(image_id):

    image = ProductImage.query.get_or_404(image_id)

    AdminProductService.set_primary_image(image)

    flash(
        "Cover image updated.",
        "success"
    )

    return redirect(
        url_for(
            "admin.product_images",
            product_id=image.product_id
        )
    )


@admin_bp.route(
    "/images/<int:image_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_product_image(image_id):

    image = ProductImage.query.get_or_404(image_id)

    product_id = image.product_id

    AdminProductService.delete_product_image(image)

    flash(
        "Image deleted.",
        "success"
    )

    return redirect(
        url_for(
            "admin.product_images",
            product_id=product_id
        )
    )
# ====================product delet================
@admin_bp.route("/products/<int:product_id>/delete", methods=["POST"])
@admin_required
def delete(product_id):
    product = Product.query.get_or_404(product_id)
    try:
        db.session.delete(product) 
        db.session.commit()
        flash("Product delete successfully.")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting product{str(e)}","danger")
    return redirect(url_for("admin.products "))
        
    
    # ========================list category===
@admin_bp.route("/categories")
@admin_required
def categories():

    categories = (
         AdminCategoryService
        .get_categories()
        .all()
    )

    return render_template(
        "admin/categories/list.html",
        categories=categories
    ) 
# =============create category======
@admin_bp.route(
    "/categories/create",
    methods=["GET", "POST"]
)
@admin_required
def create_category():

    form = CategoryForm()

    if form.validate_on_submit():

        try:

            AdminCategoryService.create_category(form)

            flash(
                "Category created successfully.",
                "success"
            )

            return redirect(
                url_for("admin.categories")
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/categories/create.html",
        form=form
    )
    # =================Edit category====================
@admin_bp.route(
    "/categories/<int:category_id>/edit",
    methods=["GET", "POST"]
)
@admin_required
def edit_category(category_id):

    category = Category.query.get_or_404(category_id)

    form = CategoryForm(obj=category)

    if form.validate_on_submit():

        try:

            AdminCategoryService.update_category(
                category,
                form
            )

            flash(
                "Category updated.",
                "success"
            )

            return redirect(
                url_for("admin.categories")
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/categories/edit.html",
        form=form,
        category=category
    )
    
# ==================Delete category=========================
@admin_bp.route(
    "/categories/<int:category_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_category(category_id):

    category = Category.query.get_or_404(category_id)

    try:

       AdminCategoryService.delete_category(category)

       flash(
            "Category deleted.",
            "success"
        )

    except ValueError as e:

        flash(
            str(e),
            "danger"
        )

    return redirect(
        url_for("admin.categories")
    )
# ================Coupons list==============
@admin_bp.route("/coupons")
@admin_required
def coupons():

    coupons = (
        AdminCouponService
        .get_coupons()
        .all()
    )

    return render_template(
        "admin/coupons/list.html",
        coupons=coupons
    )
# ==============create coupons=====
@admin_bp.route(
    "/coupons/create",
    methods=["GET", "POST"]
)
@admin_required
def create_coupon():

    form = CouponForm()

    if form.validate_on_submit():

        try:

            AdminCouponService.create_coupon(form)

            flash(
                "Coupon created successfully.",
                "success"
            )

            return redirect(
                url_for("admin.coupons")
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/coupons/create.html",
        form=form
    )
# ===============edit Coupons=============
@admin_bp.route(
    "/coupons/<int:coupon_id>/edit",
    methods=["GET", "POST"]
)
@admin_required
def edit_coupon(coupon_id):

    coupon = Coupon.query.get_or_404(coupon_id)

    form = CouponForm(obj=coupon)

    if form.validate_on_submit():

        try:

            AdminCouponService.update_coupon(
                coupon,
                form
            )

            flash(
                "Coupon updated.",
                "success"
            )

            return redirect(
                url_for("admin.coupons")
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/coupons/edit.html",
        form=form,
        coupon=coupon
    )
# ===============delete coupons===============
@admin_bp.route(
    "/coupons/<int:coupon_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_coupon(coupon_id):

    coupon = Coupon.query.get_or_404(coupon_id)

    AdminCouponService.delete_coupon(coupon)

    flash(
        "Coupon deleted.",
        "success"
    )

    return redirect(
        url_for("admin.coupons")
    )
    
# ===============order list==========
@admin_bp.route("/orders")
@admin_required
def orders():

    search = request.args.get("search")
    status = request.args.get("status")
    payment_status = request.args.get("payment_status")

    page = request.args.get(
        "page",
        1,
        type=int
    )

    pagination = (
        OrderService
        .get_orders(
            search,
            status,
            payment_status
        )
        .paginate(
            page=page,
            per_page=20,
            error_out=False
        )
    )

    return render_template(
        "admin/orders/list.html",
        orders=pagination.items,
        pagination=pagination,
        statuses=OrderStatus,
        payment_statuses=PaymentStatus,
        search=search,
        selected_status=status,
        selected_payment=payment_status
    )
# ===============order details=========
@admin_bp.route("/orders/<int:order_id>")
@admin_required
def order_detail(order_id):

    order = OrderService.get_order(order_id)

    return render_template(
        "admin/orders/detail.html",
        order=order,
        statuses=OrderStatus,
        payment_statuses=PaymentStatus
        
    )
# ====================invoice==================
@admin_bp.route("/orders/<int:order_id>/invoice")
@admin_required
def invoice(order_id):

    order = OrderService.get_order(order_id)

    return render_template(
        "admin/orders/invoice.html",
        order=order
    )
# =================== update order status========================
@admin_bp.route(
    "/orders/<int:order_id>/status",
    methods=["POST"]
)
@admin_required
def update_order_status(order_id):

    order = OrderService.get_order(order_id)

    try:

        OrderService.update_order_status(
            order,
            request.form.get("status")
        )

        flash(
            "Order status updated.",
            "success"
        )

    except ValueError as e:

        flash(str(e), "danger")

    return redirect(
        url_for(
            "admin.order_detail",
            order_id=order.id
        )
    )
# =================update PaymentStatus=============
@admin_bp.route(
    "/orders/<int:order_id>/payment",
    methods=["POST"]
)
@admin_required
def update_payment_status(order_id):

    order = OrderService.get_order(order_id)

    try:

        OrderService.update_payment_status(
            order,
            request.form.get("payment_status")
        )

        flash(
            "Payment status updated.",
            "success"
        )

    except ValueError as e:

        flash(str(e), "danger")

    return redirect(
        url_for(
            "admin.order_detail",
            order_id=order.id
        )
    )
# ================User List=============
@admin_bp.route("/users")
@admin_required
def users():

    search = request.args.get("search")

    role = request.args.get("role")

    active = request.args.get("active")

    if active == "1":

        active = True

    elif active == "0":

        active = False

    else:

        active = None

    page = request.args.get(
        "page",
        1,
        type=int
    )

    pagination = (

        UserService

        .get_users(

            search,

            role,

            active

        )

        .paginate(

            page=page,

            per_page=20,

            error_out=False

        )

    )

    return render_template(

        "admin/users/list.html",

        users=pagination.items,

        pagination=pagination,

        search=search,

        selected_role=role,

        selected_active=request.args.get("active")

    )
# =============User Details===================
@admin_bp.route("/users/<int:user_id>")
@admin_required
def user_detail(user_id):

    user = UserService.get_user(
        user_id
    )

    return render_template(

        "admin/users/detail.html",

        user=user,

        total_spent=UserService.total_spent(user)

    )
# ===============Activate user======================
@admin_bp.route(
    "/users/<int:user_id>/activate",
    methods=["POST"]
)
@admin_required
def activate_user(user_id):

    user = UserService.get_user(user_id)

    UserService.activate(user)

    flash(
        "User activated.",
        "success"
    )

    return redirect(
        url_for(
            "admin.user_detail",
            user_id=user.id
        )
    )
# ==============Deactivate User==============
@admin_bp.route(
    "/users/<int:user_id>/deactivate",
    methods=["POST"]
)
@admin_required
def deactivate_user(user_id):

    user = UserService.get_user(user_id)

    UserService.deactivate(user)

    flash(
        "User deactivated.",
        "success"
    )

    return redirect(
        url_for(
            "admin.user_detail",
            user_id=user.id
        )
    )
    
# ========================= Product Variants =========================

@admin_bp.route(
    "/products/<int:product_id>/variants"
)
@admin_required
def product_variants(product_id):

    product = Product.query.get_or_404(product_id)

    variants = (
        AdminVariantService
        .get_variants(product.id)
        .all()
    )

    return render_template(
        "admin/variants/list.html",
        product=product,
        variants=variants
    )
# ====================Create product Variant============
@admin_bp.route(
    "/products/<int:product_id>/variants/create",
    methods=["GET", "POST"]
)
@admin_required
def create_variant(product_id):

    product = Product.query.get_or_404(product_id)

    form = ProductVariantForm()

    if form.validate_on_submit():

        try:

            AdminVariantService.create_variant(
                product,
                form
            )

            flash(
                "Variant created successfully.",
                "success"
            )

            return redirect(
                url_for(
                    "admin.product_variants",
                    product_id=product.id
                )
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/variants/create.html",
        product=product,
        form=form
    )
# ==========================Edit Variant===============
@admin_bp.route(
    "/variants/<int:variant_id>/edit",
    methods=["GET", "POST"]
)
@admin_required
def edit_variant(variant_id):

    variant = ProductVariant.query.get_or_404(
        variant_id
    )

    form = ProductVariantForm(
        obj=variant
    )

    if form.validate_on_submit():

        try:

            AdminVariantService.update_variant(
                variant,
                form
            )

            flash(
                "Variant updated successfully.",
                "success"
            )

            return redirect(
                url_for(
                    "admin.product_variants",
                    product_id=variant.product_id
                )
            )

        except ValueError as e:

            flash(
                str(e),
                "danger"
            )

    return render_template(
        "admin/variants/edit.html",
        form=form,
        variant=variant
    )
# =====================Delete Variant============
@admin_bp.route(
    "/variants/<int:variant_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_variant(variant_id):

    variant = ProductVariant.query.get_or_404(
        variant_id
    )

    product_id = variant.product_id

    AdminVariantService.delete_variant(
        variant
    )

    flash(
        "Variant deleted successfully.",
        "success"
    )

    return redirect(
        url_for(
            "admin.product_variants",
            product_id=product_id
        )
    )

