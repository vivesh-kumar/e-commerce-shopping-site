from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
)

from flask_login import (
    login_required,
    current_user,
)

from apps.models import Order
from apps.utils.enums import PaymentMethod
from . import payments_bp
from .services import PaymentService

payments_bp = Blueprint(
    "payments",
    __name__
)


@payments_bp.route("/cod/<int:order_id>")
@login_required
def cod(order_id):

    order = Order.query.filter_by(
        id=order_id,
        user_id=current_user.id
    ).first_or_404()

    if order.payment_method != PaymentMethod.COD:

        flash(
            "Invalid payment method.",
            "danger"
        )

        return redirect(
            url_for("orders.detail", order_id=order.id)
        )

    PaymentService.process_cod(order)

    flash(
        "Order placed successfully.",
        "success"
    )

    return redirect(
        url_for(
            "orders.success",
            order_id=order.id
        )
    )