from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
)

from flask_login import (
    login_required,
    current_user,
)



from .services import CheckoutService
from apps.cart.services import CartService

from apps.models import (
    Address,
    Coupon,
)

from apps.utils.enums import PaymentMethod

checkout_bp = Blueprint(
    "checkout",
    __name__,
    template_folder="../../templates/checkout"
)

@checkout_bp.route("/", methods=["GET"])
@login_required
def checkout():
    """
    Display checkout page.
    """

    cart = CartService.get_cart(current_user)

    if not cart or not cart.items:
        flash("Your cart is empty.", "warning")
        return redirect(url_for("cart.view_cart"))

    addresses = Address.query.filter_by(
        user_id=current_user.id
    ).all()

    totals = CartService.calculate_totals(current_user)

    return render_template(
        "checkout/checkout.html",
        cart=cart,
        addresses=addresses,
        totals=totals,
    )


@checkout_bp.route("/place-order", methods=["POST"])
@login_required
def place_order():
    """
    Create a new order.
    """

    try:

        address_id = request.form.get(
            "address_id",
            type=int,
        )

        payment_method = PaymentMethod(
            request.form.get("payment_method")
        )

        coupon = None

        coupon_code = request.form.get(
            "coupon_code"
        )

        if coupon_code:

            coupon = Coupon.query.filter_by(
                code=coupon_code.upper()
            ).first()

        order = CheckoutService.create_order(
            user=current_user,
            address_id=address_id,
            payment_method=payment_method,
            coupon=coupon,
        )

        # Cash On Delivery
        if payment_method == PaymentMethod.COD:

            flash(
                "Order placed successfully.",
                "success",
            )

            return redirect(
                url_for(
                    "orders.detail",
                    order_id=order.id,
                )
            )

        # Razorpay
        elif payment_method == PaymentMethod.RAZORPAY:

            return redirect(
                url_for(
                    "payments.razorpay",
                    order_id=order.id,
                )
            )

        flash(
            "Unsupported payment method.",
            "danger",
        )

        return redirect(
            url_for("checkout.checkout")
        )

    except ValueError as e:

        flash(str(e), "danger")

    except Exception:

        flash(
            "Unable to place your order. Please try again.",
            "danger",
        )

    return redirect(
        url_for("checkout.checkout")
    )