from decimal import Decimal

from sqlalchemy.orm import joinedload

from apps.extensions import db

from apps.models import (
    Cart,
    CartItem,
    ProductVariant
)
class CartService:
    """
    Business logic for shopping cart operations.
    """

    @staticmethod
    def get_or_create_cart(user):

        cart = (
            Cart.query
            .options(
                joinedload(Cart.items)
                .joinedload(CartItem.variant)
            )
            .filter_by(user_id=user.id)
            .first()
        )

        if not cart:

            cart = Cart(
                user_id=user.id
            )

            db.session.add(cart)
            db.session.commit()

        return cart
    @staticmethod
    def get_cart(user):

        return (
            Cart.query
            .options(
                 joinedload(Cart.items)
                 .joinedload(CartItem.variant)
                 .joinedload(ProductVariant.product)
            )
            .filter_by(user_id=user.id)
            .first()
        )
    @staticmethod
    def get_variant(variant_id):

        return (
            ProductVariant.query
            .filter_by(
                id=variant_id,
                is_active=True
            )
            .first()
        )
    @staticmethod
    def add_variant(
        user,
        variant_id,
        quantity=1
    ):

        if quantity < 1:

            raise ValueError(
                "Quantity must be at least 1."
            )

        variant = CartService.get_variant(
            variant_id
        )

        if not variant:

            raise ValueError(
                "Variant not found."
            )

        if not variant.is_active:

            raise ValueError(
                "Variant unavailable."
            )

        if variant.stock < quantity:

            raise ValueError(
                f"Only {variant.stock} left."
            )

        cart = CartService.get_or_create_cart(
            user
        )

        cart_item = CartItem.query.filter_by(

            cart_id=cart.id,

            variant_id=variant.id

        ).first()

        if cart_item:

            new_quantity = (

                cart_item.quantity

                + quantity

            )

            if new_quantity > variant.stock:

                raise ValueError(

                    f"Only {variant.stock} left."

                )

            cart_item.quantity = new_quantity

        else:

            price = (

                variant.price

                if variant.price

                else variant.product.discount_price

                if variant.product.discount_price

                else variant.product.price

            )

            cart_item = CartItem(

                cart_id=cart.id,

                variant_id=variant.id,
              
                quantity=quantity,

                unit_price=price

            )

            db.session.add(
                cart_item
            )

        db.session.commit()

        return cart_item
    @staticmethod
    def get_item_count(user):
        """
        Return total quantity of items in the cart.
        """

        cart = CartService.get_cart(user)

        if not cart:
            return 0

        return sum(
            item.quantity
            for item in cart.items
        )


    @staticmethod
    def update_quantity(
        user,
        item_id,
        quantity
    ):
        """
        Update a cart item's quantity.
        """

        if quantity < 1:

            raise ValueError(
                "Quantity must be at least 1."
            )

        cart = CartService.get_cart(user)

        if not cart:

            raise ValueError(
                "Cart not found."
            )

        cart_item = CartItem.query.filter_by(

            id=item_id,

            cart_id=cart.id

        ).first()

        if not cart_item:

            raise ValueError(
                "Cart item not found."
            )

        variant = cart_item.variant

        if quantity > variant.stock:

            raise ValueError(

                f"Only {variant.stock} item(s) available."

            )

        cart_item.quantity = quantity

        db.session.commit()

        return cart_item


    @staticmethod
    def remove_item(
        user,
        item_id
    ):
        """
        Remove one cart item.
        """

        cart = CartService.get_cart(user)

        if not cart:

            raise ValueError(
                "Cart not found."
            )

        cart_item = CartItem.query.filter_by(

            id=item_id,

            cart_id=cart.id

        ).first()

        if not cart_item:

            raise ValueError(
                "Cart item not found."
            )

        db.session.delete(
            cart_item
        )

        db.session.commit()


    @staticmethod
    def clear_cart(user):
        """
        Empty the user's cart.
        """

        cart = CartService.get_cart(user)

        if not cart:
            return

        CartItem.query.filter_by(

            cart_id=cart.id

        ).delete()

        db.session.commit()


    @staticmethod
    def get_cart_subtotal(user):
        """
        Calculate cart subtotal using stored unit prices.
        """

        cart = CartService.get_cart(user)

        if not cart:
            return Decimal("0.00")

        subtotal = Decimal("0.00")

        for item in cart.items:

            subtotal += (

                Decimal(str(item.unit_price))

                * item.quantity

            )

        return subtotal.quantize(
            Decimal("0.01")
        )
    @staticmethod
    def calculate_totals(user, coupon=None):
        """
        Calculate complete cart totals.

        Returns:
        {
            subtotal,
            discount,
            shipping,
            tax,
            total
        }
        """

        cart = CartService.get_cart(user)

        if not cart or not cart.items:

            zero = Decimal("0.00")

            return {
                "subtotal": zero,
                "discount": zero,
                "shipping": zero,
                "tax": zero,
                "total": zero
            }

        subtotal = Decimal("0.00")

        for item in cart.items:

            subtotal += (

                Decimal(str(item.unit_price))

                * item.quantity

            )

        subtotal = subtotal.quantize(
            Decimal("0.01")
        )

        discount = Decimal("0.00")

        # ===============================
        # Coupon Calculation
        # ===============================

        if coupon and coupon.is_active:

            if (
                coupon.minimum_order_amount
                and
                subtotal <
                Decimal(
                    str(coupon.minimum_order_amount)
                )
            ):

                raise ValueError(
                    f"Minimum order amount is ₹{coupon.minimum_order_amount}."
                )

            if coupon.discount_type == "percentage":

                discount = (

                    subtotal

                    * Decimal(
                        str(coupon.discount_value)
                    )

                    / Decimal("100")

                )

            elif coupon.discount_type == "fixed":

                discount = Decimal(
                    str(coupon.discount_value)
                )

            if (
                coupon.maximum_discount
                and
                discount >
                Decimal(
                    str(coupon.maximum_discount)
                )
            ):

                discount = Decimal(
                    str(coupon.maximum_discount)
                )

            if discount > subtotal:

                discount = subtotal

        discount = discount.quantize(
            Decimal("0.01")
        )

        # ===============================
        # Shipping
        # ===============================

        shipping = Decimal("0.00")

        FREE_SHIPPING_LIMIT = Decimal("999.00")

        SHIPPING_CHARGE = Decimal("50.00")

        if subtotal < FREE_SHIPPING_LIMIT:

            shipping = SHIPPING_CHARGE

        shipping = shipping.quantize(
            Decimal("0.01")
        )

        # ===============================
        # GST
        # ===============================

        taxable_amount = (

            subtotal

            - discount

        )

        GST_RATE = Decimal("18")

        tax = (

            taxable_amount

            * GST_RATE

            / Decimal("100")

        )

        tax = tax.quantize(
            Decimal("0.01")
        )

        # ===============================
        # Grand Total
        # ===============================

        total = (

            taxable_amount

            + shipping

            + tax

        )

        total = total.quantize(
            Decimal("0.01")
        )

        return {

            "subtotal": subtotal,

            "discount": discount,

            "shipping": shipping,

            "tax": tax,

            "total": total

        }
    @staticmethod
    def add_product(user, product_id, quantity=1, variant_id=None):
        """
        Add a product to the cart.
        If variant_id is supplied, use it.
        Otherwise use the first active variant.
        """

        if variant_id:
            return CartService.add_variant(
                user=user,
                variant_id=variant_id,
                quantity=quantity
            )

        variant = (
            ProductVariant.query
            .filter_by(
                product_id=product_id,
                is_active=True
            )
            .order_by(ProductVariant.id)
            .first()
        )

        if not variant:
            raise ValueError("No active variant found for this product.")

        return CartService.add_variant(
            user=user,
            variant_id=variant.id,
            quantity=quantity
        )