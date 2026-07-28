from flask import Blueprint, redirect, url_for, flash, render_template
from flask_login import login_required, current_user

from .services import WishlistService

wishlist_bp = Blueprint(
    "wishlist",
    __name__,
    url_prefix="/wishlist"
)


@wishlist_bp.route("/")
@login_required
def index():
    items = WishlistService.get_user_wishlist(current_user)

    return render_template(
        "wishlist/index.html",
        items=items
    )


@wishlist_bp.route("/add/<int:product_id>")
@login_required
def add(product_id):
    from apps.models import Product

    product = Product.query.get_or_404(product_id)

    WishlistService.add(current_user, product)

    flash("Product added to wishlist.", "success")

    return redirect(
        url_for(
            "products.product_detail",
            slug=product.slug
        )
    )


@wishlist_bp.route("/remove/<int:product_id>")
@login_required
def remove(product_id):
    WishlistService.remove(current_user, product_id)

    flash("Product removed from wishlist.", "success")

    return redirect(url_for("wishlist.index"))


@wishlist_bp.route("/clear")
@login_required
def clear():
    WishlistService.clear(current_user)

    flash("Wishlist cleared.", "success")

    return redirect(url_for("wishlist.index"))