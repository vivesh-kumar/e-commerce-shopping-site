from apps import db

from apps.models import Order
from apps.utils.enums import (
    OrderStatus,
    PaymentStatus,
    PaymentMethod,
)


class PaymentService:
    """
    Handles payment-related business logic.
    """

    @staticmethod
    def process_cod(order):
        """
        Process Cash on Delivery order.
        """

        if order.payment_method != PaymentMethod.COD:
            raise ValueError("Invalid payment method.")

        order.payment_status = PaymentStatus.PENDING
        order.status = OrderStatus.PENDING

        db.session.commit()

        return order