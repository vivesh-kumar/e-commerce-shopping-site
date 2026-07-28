from apps.extensions import db
from apps.models import Wishlist, Product


class WishlistService:

    @staticmethod
    def get_user_wishlist(user):
        """
        Return all wishlist items for a user.
        """
        return (
            Wishlist.query
            .filter_by(user_id=user.id)
            .order_by(Wishlist.created_at.desc())
            .all()
        )

    @staticmethod
    def is_in_wishlist(user, product):
        """
        Check if product already exists in wishlist.
        """
        return (
            Wishlist.query.filter_by(
                user_id=user.id,
                product_id=product.id
            ).first()
            is not None
        )

    @staticmethod
    def add(user, product):
        """
        Add product to wishlist.
        """
        existing = Wishlist.query.filter_by(
            user_id=user.id,
            product_id=product.id
        ).first()

        if existing:
            return existing

        item = Wishlist(
            user_id=user.id,
            product_id=product.id
        )

        db.session.add(item)
        db.session.commit()

        return item

    @staticmethod
    def remove(user, product_id):
        """
        Remove product from wishlist.
        """
        item = Wishlist.query.filter_by(
            user_id=user.id,
            product_id=product_id
        ).first()

        if item:
            db.session.delete(item)
            db.session.commit()

        return item

    @staticmethod
    def clear(user):
        """
        Remove all wishlist items.
        """
        Wishlist.query.filter_by(
            user_id=user.id
        ).delete()

        db.session.commit()

    @staticmethod
    def count(user):
        """
        Wishlist item count.
        """
        return Wishlist.query.filter_by(
            user_id=user.id
        ).count()