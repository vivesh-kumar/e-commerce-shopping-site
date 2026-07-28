from flask import Blueprint

users_bp = Blueprint(
    "user",
    __name__,
    url_prefix="/user"
)