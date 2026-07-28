from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request,
)

from flask_login import (
    login_required,
    current_user,
)

from apps import db
from apps.utils.enums import OrderStatus
from .services import OrderService
orders_bp = Blueprint(
    "orders",
    __name__,
    url_prefix="/orders"
)

@orders_bp.route("/")
@login_required
def my_orders():
    """
    User Order History
    """

    page = request.args.get(
        "page",
        1,
        type=int
    )

    pagination = (
        OrderService.get_orders(current_user)
        .paginate(
            page=page,
            per_page=10,
            error_out=False
        )
    )

    return render_template(
        "orders/history.html",
        pagination=pagination,
        orders=pagination.items
    )


@orders_bp.route("/success/<int:order_id>")
@login_required
def success(order_id):
    """
    Order Success Page
    """

    order = OrderService.get_order(
        order_id,
        current_user
    )

    return render_template(
        "orders/success.html",
        order=order
    )


@orders_bp.route("/<int:order_id>")
@login_required
def detail(order_id):
    """
    Order Details
    """

    order = OrderService.get_order(
        order_id,
        current_user
    )

    return render_template(
        "orders/detail.html",
        order=order
    )


@orders_bp.route(
    "/cancel/<int:order_id>",
    methods=["POST"]
)
@login_required
def cancel(order_id):
    """
    Cancel Order
    """

    order = OrderService.get_order(
        order_id,
        current_user
    )

    try:

        OrderService.cancel_order(order)

        db.session.commit()

        flash(
            "Order cancelled successfully.",
            "success"
        )

    except ValueError as e:

        flash(
            str(e),
            "danger"
        )

    return redirect(
        url_for(
            "orders.detail",
            order_id=order.id
        )
    )