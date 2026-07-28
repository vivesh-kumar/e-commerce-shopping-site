from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    SelectField,
    SubmitField,
)

from wtforms.validators import (
    DataRequired,
    Length,
    Regexp,
    Optional,
)


class AddressForm(FlaskForm):

    full_name = StringField(
        "Full Name",
        validators=[
            DataRequired(),
            Length(max=150)
        ]
    )

    phone = StringField(
        "Phone Number",
        validators=[
            DataRequired(),
            Regexp(
                r"^[6-9]\d{9}$",
                message="Enter a valid 10-digit mobile number."
            )
        ]
    )

    address_line_1 = StringField(
        "Address Line 1",
        validators=[
            DataRequired(),
            Length(max=255)
        ]
    )

    address_line_2 = StringField(
        "Address Line 2",
        validators=[
            Optional(),
            Length(max=255)
        ]
    )

    landmark = StringField(
        "Landmark",
        validators=[
            Optional(),
            Length(max=150)
        ]
    )

    city = StringField(
        "City",
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )

    state = StringField(
        "State",
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )

    country = StringField(
        "Country",
        default="India",
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )

    postal_code = StringField(
        "Postal Code",
        validators=[
            DataRequired(),
            Regexp(
                r"^\d{6}$",
                message="Enter a valid 6-digit PIN Code."
            )
        ]
    )

    address_type = SelectField(
        "Address Type",
        choices=[
            ("home", "Home"),
            ("work", "Work"),
            ("other", "Other"),
        ],
        validators=[
            DataRequired()
        ],
        default="home"
    )

    submit = SubmitField("Save Address")