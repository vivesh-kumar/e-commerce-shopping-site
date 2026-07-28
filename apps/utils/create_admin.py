from apps.extensions import db
from apps.models import User
from apps.utils.enums import UserRole


def create_admin():

    admin = User.query.filter_by(
        email="admin@example.com"
    ).first()

    if admin:
        return

    admin = User(
        first_name="Admin",
        last_name="Adminstration",
        username="admin",
        email="admin@example.com",
        phone="9999999999",
        role=UserRole.ADMIN,
        is_active=True,
        is_email_verified=True
    )

    admin.set_password("Admin@123")

    db.session.add(admin)
    db.session.commit()

    print("✔ Admin account created.")