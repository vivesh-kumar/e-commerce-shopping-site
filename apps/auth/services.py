from flask_login import login_user, logout_user
from werkzeug.security import generate_password_hash
from random import randint

from apps import db
from apps.models.user import User


class AuthService:

    @staticmethod
    def register(form):
        username = generate_username(form.first_name.data)

        user = User(
            first_name=form.first_name.data.strip(),
            last_name=form.last_name.data.strip(),
            username=username,
            email=form.email.data.lower().strip(),
            phone=form.phone.data.strip(),
            password_hash=generate_password_hash(form.password.data)
        )

        db.session.add(user)
        db.session.commit()

        return user

    @staticmethod
    def login(user, remember=False):
        login_user(user, remember=remember)

    @staticmethod
    def logout():
        logout_user()

    @staticmethod
    def authenticate(email, password):
        user = User.query.filter_by(
            email=email.lower().strip()
        ).first()

        if user and user.check_password(password):
            return user

        return None


def generate_username(first_name):
    base = first_name.strip().lower().replace(" ", "")

    while True:
        username = f"{base}{randint(100, 999)}"

        if not User.query.filter_by(username=username).first():
            return username