from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,Optional,
    Email,
    EqualTo,
    Length,
    ValidationError,Regexp
)

from apps.models.user import User

# ==================Registration Forms=============
class RegistrationForm(FlaskForm):

    first_name = StringField(
        "First Name",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    last_name = StringField(
        "Last Name",
        validators=[Optional()
        
            
        ]
    )

 
    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email(),
            Length(max=255)
        ]
    )
    phone = StringField(
        "Phone Number",
        validators=[
            DataRequired(),
            Regexp(
                r'^[6-9]\d{9}$',
                message="Enter a valid 10-digit mobile number."
            )
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=5)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )
    accept_terms = BooleanField(
        "I agree to the Terms & Conditions and Privacy Policy",
        validators=[
            DataRequired(message="You must accept the Terms & Conditions.")
        ]
    )

    submit = SubmitField("Register")

    def validate_email(self, field):
        user = User.query.filter_by(email=field.data).first()

        if user:
            raise ValidationError(
                "Email already exists."
            )

    def validate_username(self, field):
        user = User.query.filter_by(username=field.data).first()

        if user:
            raise ValidationError(
                "Username already exists."
            )
            
# ===================Logni Forms==============
class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    remember = BooleanField("Remember Me")


    submit = SubmitField("Login")
# ===========Forgot password====================
class ForgotPasswordForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    submit = SubmitField("Send Reset Link")
# ====================Reset password============
class ResetPasswordForm(FlaskForm):

    password = PasswordField(
        "New Password",
        validators=[
            DataRequired(),
            Length(min=8)
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    submit = SubmitField("Reset Password")