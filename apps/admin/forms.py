from flask_wtf import FlaskForm

from wtforms import (
    StringField,DateTimeLocalField,
    TextAreaField,
    DecimalField,
    IntegerField,
    BooleanField,
    SelectField,
    SubmitField,
)
from apps.utils.enums import DiscountType
from wtforms.validators import (
    DataRequired,Optional,
    Length,
    NumberRange,
    
)
from flask_wtf.file import (
    FileField,
    FileAllowed,
)

from apps.models import Category


class ProductForm(FlaskForm):

    name = StringField(
        "Product Name",
        validators=[
            DataRequired(),
            Length(max=200)
        ]
    )

    sku = StringField(
        "SKU",
        validators=[
            DataRequired(),
            Length(max=50)
        ]
    )
    slug = StringField("Slug")
    category_id = SelectField(
        "Category",
        coerce=int,
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Description"
    )

    price = DecimalField(
        "Price",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    discount_price = DecimalField(
        "Discount Price",
        validators=[
            NumberRange(min=0)
        ],
        places=2,
        default=0
    )

    stock = IntegerField(
        "Stock",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    is_featured = BooleanField(
        "Featured Product"
    )

    is_active = BooleanField(
        "Active",
        default=True
    )

    submit = SubmitField(
        "Save Product"
    )

    def set_category_choices(self):
        self.category_id.choices = [
            (c.id, c.name)
            for c in Category.query.order_by(Category.name).all()
        ]
        
# ===========product image===============
class ProductImageForm(FlaskForm):

    images = FileField(

        "Product Image",

        validators=[

            FileAllowed(
                ["jpg", "jpeg", "png", "webp"],
                "Images only!"
            )

        ]

    )

    submit = SubmitField("Upload")
# ===================================category Form=======
class CategoryForm(FlaskForm):

    name = StringField(
        "Category Name",
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )
    slug = StringField("Slug")

    description = TextAreaField(
        "Description"
    )

    is_active = BooleanField(
        "Active",
        default=True
    )
    image = FileField(
        "Category Image"
    )

    submit = SubmitField(
        "Save Category"
    )
# =================================Coupon Forms==============
class CouponForm(FlaskForm):

    code = StringField(
        "Coupon Code",
        validators=[DataRequired()]
    )

    discount_type = SelectField(
        "Discount Type",
        coerce=str,
        choices=[
            (
                DiscountType.PERCENTAGE.value,
                "Percentage"
            ),
            (
                DiscountType.FIXED.value,
                "Fixed Amount"
            )
        ]
    )

    discount_value = DecimalField(
        "Discount Value",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    minimum_order_amount = DecimalField(
        "Minimum Order Amount",
        validators=[
            Optional(),
            NumberRange(min=0)
        ],
        default=0
    )

    maximum_discount = DecimalField(
        "Maximum Discount",
        validators=[
            Optional(),
            NumberRange(min=0)
        ]
    )

    usage_limit = IntegerField(
        "Usage Limit",
        validators=[
            Optional(),
            NumberRange(min=1)
        ]
    )

    per_user_limit = IntegerField(
        "Per User Limit",
        validators=[
            Optional(),
            NumberRange(min=1)
        ]
    )

    starts_at = DateTimeLocalField(
        "Starts At",
        format="%Y-%m-%dT%H:%M",
        validators=[Optional()]
    )

    expires_at = DateTimeLocalField(
        "Expires At",
        format="%Y-%m-%dT%H:%M",
        validators=[Optional()]
    )

    is_active = BooleanField(
        "Active",
        default=True
    )

    submit = SubmitField(
        "Save Coupon"
    )
# ==================ProductVariant=========================
class ProductVariantForm(FlaskForm):

    sku = StringField(
        "SKU",
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )

    color = StringField(
        "Colour",
        validators=[
            DataRequired(),
            Length(max=50)
        ]
    )

    size = StringField(
        "Size",
        validators=[
            DataRequired(),
            Length(max=20)
        ]
    )

    price = DecimalField(
        "Price",
        places=2,
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    stock = IntegerField(
        "Stock",
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    is_active = BooleanField(
        "Active",
        default=True
    )

    submit = SubmitField(
        "Save Variant"
    )