from flask import (
    render_template,
    redirect,
    url_for,
    flash
)
from flask_login import (
    login_required,
    current_user
)

from apps.auth import auth_bp
from apps.auth.forms import (
    RegistrationForm,
    LoginForm
)
from apps.extensions import db
from apps.auth.forms import ForgotPasswordForm,ResetPasswordForm
from apps.auth.services import AuthService


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("products.home"))

    form = RegistrationForm()

    if form.validate_on_submit():

        AuthService.register(form)

        flash(
            "Account created successfully. Please login.",
            "success"
        )

        return redirect(url_for("auth.login"))
    if form.errors:
        print(form.errors)

    return render_template(
        "auth/register.html",
        form=form
    )


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("products.home"))

    form = LoginForm()

    if form.validate_on_submit():

        user = AuthService.authenticate(
            form.email.data,
            form.password.data
        )

        if user:

            AuthService.login(
                user,
                remember=form.remember.data
            )

            flash(
                "Welcome back!",
                "success"
            )

            return redirect(url_for("products.home"))

        flash(
            "Invalid email or password.",
            "danger"
        )

    return render_template(
        "auth/login.html",
        form=form
    )


@auth_bp.route("/logout")
@login_required
def logout():

    AuthService.logout()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(url_for("auth.login"))
# =========Forgot password============
@auth_bp.route(
    "/forgot-password",
    methods=["GET", "POST"]
)
def forgot_password():

    form = ForgotPasswordForm()

    if form.validate_on_submit():

        # Generate reset token

        # Send email

        flash(

            "Password reset instructions have been sent to your email.",

            "success"

        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(

        "auth/forgot_password.html",

        form=form

    )
    
# ===============Reset passWord===========
@auth_bp.route(
    "/reset-password/<token>",
    methods=["GET", "POST"]
)
def reset_password(token):

    # Verify the reset token here
    # user = User.verify_reset_token(token)

    user = None

    if not user:

        flash(
            "The password reset link is invalid or has expired.",
            "danger"
        )

        return redirect(
            url_for("auth.forgot_password")
        )

    form = ResetPasswordForm()

    if form.validate_on_submit():

        user.set_password(
            form.password.data
        )

        db.session.commit()

        flash(
            "Your password has been updated successfully. Please log in.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/reset_password.html",
        form=form
    )