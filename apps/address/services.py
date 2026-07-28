from apps.extensions import db
from apps.models import Address


class AddressService:
    """
    Business logic for user addresses.
    """

    @staticmethod
    def get_addresses(user):
        return (
            Address.query
            .filter_by(user_id=user.id)
            .order_by(
                Address.is_default.desc(),
                Address.id.desc()
            )
            .all()
        )

    @staticmethod
    def get_address(user, address_id):
        return Address.query.filter_by(
            id=address_id,
            user_id=user.id
        ).first()

    @staticmethod
    def create_address(user, form):

        is_default = (
            Address.query.filter_by(
                user_id=user.id
            ).count() == 0
        )

        address = Address(
            user_id=user.id,
            full_name=form.full_name.data.strip(),
            phone=form.phone.data.strip(),
            address_line_1=form.address_line_1.data.strip(),
            address_line_2=form.address_line_2.data.strip()
            if form.address_line_2.data else None,
            landmark=form.landmark.data.strip()
            if form.landmark.data else None,
            city=form.city.data.strip(),
            state=form.state.data.strip(),
            country=form.country.data.strip()
            if form.country.data else "India",
            postal_code=form.postal_code.data.strip(),
            address_type=form.address_type.data,
            is_default=is_default
        )

        db.session.add(address)
        db.session.commit()

        return address

    @staticmethod
    def update_address(user, address_id, form):

        address = AddressService.get_address(
            user,
            address_id
        )

        if not address:
            raise ValueError("Address not found.")

        address.full_name = form.full_name.data.strip()
        address.phone = form.phone.data.strip()
        address.address_line_1 = form.address_line_1.data.strip()
        address.address_line_2 = (
            form.address_line_2.data.strip()
            if form.address_line_2.data else None
        )
        address.landmark = (
            form.landmark.data.strip()
            if form.landmark.data else None
        )
        address.city = form.city.data.strip()
        address.state = form.state.data.strip()
        address.country = (
            form.country.data.strip()
            if form.country.data else "India"
        )
        address.postal_code = form.postal_code.data.strip()
        address.address_type = form.address_type.data

        db.session.commit()

        return address

    @staticmethod
    def delete_address(user, address_id):

        address = AddressService.get_address(
            user,
            address_id
        )

        if not address:
            raise ValueError("Address not found.")

        was_default = address.is_default

        db.session.delete(address)
        db.session.commit()

        if was_default:

            new_default = (
                Address.query
                .filter_by(user_id=user.id)
                .first()
            )

            if new_default:
                new_default.is_default = True
                db.session.commit()

    @staticmethod
    def set_default(user, address_id):

        address = AddressService.get_address(
            user,
            address_id
        )

        if not address:
            raise ValueError("Address not found.")

        Address.query.filter_by(
            user_id=user.id
        ).update(
            {"is_default": False}
        )

        address.is_default = True

        db.session.commit()

        return address