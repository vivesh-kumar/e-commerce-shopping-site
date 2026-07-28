from apps.models import Order
from apps.utils.enums import OrderStatus


class OrderService:
    """
    Order business logic.
    """

    @staticmethod
    def get_order(order_id, user):
        """
        Return one order belonging to the user.
        """
        return Order.query.filter_by(
            id=order_id,
            user_id=user.id
        ).first_or_404()

    @staticmethod
    def get_orders(user):
        """
        Return all user orders.
        """
        return (
            Order.query
            .filter_by(user_id=user.id)
            .order_by(Order.created_at.desc())
        )

    @staticmethod
    def cancel_order(order):
        """
        Cancel an order if allowed.
        """

        if order.status != OrderStatus.PENDING:
            raise ValueError(
                "Only pending orders can be cancelled."
            )

        order.status = OrderStatus.CANCELLED

        return order