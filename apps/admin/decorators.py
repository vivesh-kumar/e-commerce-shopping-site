from functools import wraps

from flask import (
    abort,
)

from flask_login import (
    current_user,
    login_required,
)

from apps.utils.enums import UserRole


def admin_required(view):

    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):

        if current_user.role != UserRole.ADMIN:

            abort(403)

        return view(*args, **kwargs)

    return wrapped