from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    request
)
from apps.cart import cart_bp
from flask_login import login_required, current_user

from apps.cart.services import CartService





@cart_bp.route("/")
@login_required
def view_cart():
    """
    Display user's cart.
    """

    cart = CartService.get_cart(
        current_user
    )

    totals = CartService.calculate_totals(
        current_user
    )

    return render_template(
        "cart/cart.html",
        cart=cart,
        totals=totals
    )



@cart_bp.route(
    "/add/<int:product_id>",
    methods=["POST"]
)
@login_required
def add_to_cart(product_id):
    """
    Add product to cart.
    """

    quantity = request.form.get(
        "quantity",
        1,
        type=int
    )

    variant_id = request.form.get(
        "variant_id",
        type=int
    )

    try:

        CartService.add_product(
            user=current_user,
            product_id=product_id,
            quantity=quantity,
            variant_id=variant_id
        )

        flash(
            "Product added to cart.",
            "success"
        )

    except ValueError as e:

        flash(
            str(e),
            "danger"
        )

    return redirect(
        request.referrer
        or url_for("cart.view_cart")
    )


@cart_bp.route(
    "/update/<int:item_id>",
    methods=["POST"]
)
@login_required
def update_cart(item_id):
    """
    Update cart quantity.
    """

    quantity = request.form.get(
        "quantity",
        type=int
    )


    try:

        CartService.update_quantity(
            current_user,
            item_id,
            quantity
        )

        flash(
            "Cart updated.",
            "success"
        )

    except ValueError as e:

        flash(
            str(e),
            "danger"
        )


    return redirect(
        url_for("cart.view_cart")
    )



@cart_bp.route(
    "/remove/<int:item_id>",
    methods=["POST"]
)
@login_required
def remove_from_cart(item_id):
    """
    Remove cart item.
    """

    try:

        CartService.remove_item(
            current_user,
            item_id
        )

        flash(
            "Item removed.",
            "success"
        )

    except ValueError as e:

        flash(
            str(e),
            "danger"
        )


    return redirect(
        url_for("cart.view_cart")
    )



@cart_bp.route(
    "/clear",
    methods=["POST"]
)
@login_required
def clear_cart():
    """
    Empty the cart.
    """

    CartService.clear_cart(
        current_user
    )

    flash(
        "Cart cleared.",
        "success"
    )


    return redirect(
        url_for("cart.view_cart")
    )