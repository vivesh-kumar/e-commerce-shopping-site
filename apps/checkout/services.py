from decimal import Decimal
from uuid import uuid4

from apps import db

from apps.models import (
    Address,
    CartItem,
    Order,
    OrderItem,CouponUsage
)

from apps.cart.services import CartService

from apps.utils.enums import (
    OrderStatus,
    PaymentMethod,
    PaymentStatus,
)


class CheckoutService:
    """
    Handles checkout business logic.
    """

    @staticmethod
    def validate_cart(user):
        """
        Validate cart before checkout.
        """

        cart = CartService.get_cart(user)

        if not cart or not cart.items:
            raise ValueError("Your cart is empty.")

        for item in cart.items:

            product = item.product

            if not product.is_active:
                raise ValueError(
                    f"{product.name} is unavailable."
                )

            if product.stock < item.quantity:
                raise ValueError(
                    f"Only {product.stock} item(s) available for {product.name}."
                )

        return cart

    @staticmethod
    def validate_address(user, address_id):
        """
        Ensure address belongs to current user.
        """

        address = Address.query.filter_by(
            id=address_id,
            user_id=user.id
        ).first()

        if not address:
            raise ValueError(
                "Invalid shipping address."
            )

        return address

    @staticmethod
    def generate_order_number():
        """
        Generate unique order number.
        Example:
        ORD-7D3B92F1
        """

        return f"ORD-{uuid4().hex[:8].upper()}"

    @staticmethod
    def create_order(
        user,
        address_id,
        payment_method,
        coupon=None
    ):
        """
        Convert cart into an order.
        """

        cart = CheckoutService.validate_cart(user)

        address = CheckoutService.validate_address(
            user,
            address_id
        )

        totals = CartService.calculate_totals(
            user,
            coupon
        )

        try:

            order = Order(

                order_number=CheckoutService.generate_order_number(),

                user_id=user.id,

                address_id=address.id,

                coupon_id=coupon.id if coupon else None,

                subtotal=totals["subtotal"],

                discount_amount=totals["discount"],

                shipping_charge=totals["shipping"],

                total_amount=totals["total"],

                payment_method=payment_method,

                payment_status=PaymentStatus.PENDING,

                status=OrderStatus.PENDING

            )

            db.session.add(order)

            db.session.flush()

            for cart_item in cart.items:

                variant = cart_item.variant

                product = variant.product

                if variant.stock < cart_item.quantity:

                    raise ValueError(

                        f"{product.name} ({variant.color}/{variant.size}) is out of stock."

                    )

                order_item = OrderItem(

                    order=order,

                    product=product,

                    variant=variant,
            
                    product_name=product.name,

                    product_sku=variant.sku,

                    color=variant.color,

                    size=variant.size,

                    unit_price=cart_item.unit_price,

                    quantity=cart_item.quantity,

                    total_price=(

                        Decimal(str(cart_item.unit_price))

                        * cart_item.quantity

                    )

                )

                db.session.add(order_item)

                variant.stock -= cart_item.quantity
            if coupon:

                usage = CouponUsage(

                    coupon_id=coupon.id,

                    user_id=user.id,

                    order_id=order.id

                )

                db.session.add(usage)

                coupon.used_count += 1

            CartItem.query.filter_by(
                cart_id=cart.id
            ).delete()

            db.session.commit()

            return order

        except Exception:

            db.session.rollback()

            raise