from flask_login import current_user

from apps.models import Category

from apps.cart.services import CartService


def inject_global_data():

    categories = (
        Category.query
        .filter_by(is_active=True)
        .order_by(Category.name)
        .all()
    )

    cart_count = 0

    if current_user.is_authenticated:

        cart_count = CartService.get_item_count(
            current_user
        )

    return dict(

        categories=categories,

        cart_count=cart_count

    )