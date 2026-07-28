from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
)

from flask_login import (
    login_required,
    current_user,
)

from .forms import AddressForm
from .services import AddressService

address_bp = Blueprint(
    "address",
    __name__,
    url_prefix="/address",
    template_folder="../../templates/address",
)


@address_bp.route("/")
@login_required
def index():

    addresses = AddressService.get_addresses(
        current_user
    )

    return render_template(
        "address/index.html",
        addresses=addresses,
    )


@address_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_address():

    form = AddressForm()

    if form.validate_on_submit():

        AddressService.create_address(
            current_user,
            form,
        )

        flash(
            "Address added successfully.",
            "success"
        )

        return redirect(
            url_for("checkout.checkout")
        )

    return render_template(
        "address/add.html",
        form=form,
    )


@address_bp.route("/edit/<int:address_id>", methods=["GET", "POST"])
@login_required
def edit_address(address_id):

    address = AddressService.get_address(
        current_user,
        address_id,
    )

    if not address:

        flash(
            "Address not found.",
            "danger"
        )

        return redirect(
            url_for("address.index")
        )

    form = AddressForm(obj=address)

    if form.validate_on_submit():

        AddressService.update_address(
            current_user,
            address_id,
            form,
        )

        flash(
            "Address updated successfully.",
            "success"
        )

        return redirect(
            url_for("address.index")
        )

    return render_template(
        "address/edit.html",
        form=form,
        address=address,
    )


@address_bp.route("/delete/<int:address_id>", methods=["POST"])
@login_required
def delete_address(address_id):

    AddressService.delete_address(
        current_user,
        address_id,
    )

    flash(
        "Address deleted.",
        "success"
    )

    return redirect(
        url_for("address.index")
    )


@address_bp.route("/default/<int:address_id>", methods=["POST"])
@login_required
def set_default(address_id):

    AddressService.set_default(
        current_user,
        address_id,
    )

    flash(
        "Default address updated.",
        "success"
    )

    return redirect(
        url_for("address.index")
    )