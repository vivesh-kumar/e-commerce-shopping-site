from flask import (
    Blueprint,
    render_template,request
)
from datetime import datetime
from apps.admin.decorators import admin_required
from .services import (SalesReportService,SalesDetailService,
    ProductReportService,
    CustomerReportService,
    InventoryReportService)

reports_bp = Blueprint(
    "reports",
    __name__,
    url_prefix="/reports"
)

# =========================Report Dashboard==========
@reports_bp.route("/")
@admin_required
def dashboard():

    stats = SalesReportService.dashboard()
    monthly_sales = SalesReportService.monthly_sales()
    top_products = SalesReportService.top_products()
    return render_template(
        "admin/reports/dashboard.html",
        stats=stats,
        monthly_sales=monthly_sales,
         top_products=top_products
    )
    
# ==================Sale Report===============
@reports_bp.route("/sales")
@admin_required
def sales():

    start = request.args.get("start")

    end = request.args.get("end")

    start_date = None
    end_date = None

    if start:
        start_date = datetime.strptime(
            start,
            "%Y-%m-%d"
        ).date()

    if end:
        end_date = datetime.strptime(
            end,
            "%Y-%m-%d"
        ).date()

    report = SalesDetailService.get_sales(
        start_date,
        end_date
    )

    return render_template(
        "admin/reports/sales.html",
        report=report,
        start=start,
        end=end
    )
    
# ===============Product Report====
@reports_bp.route("/products")
@admin_required
def products():

    return render_template(

        "admin/reports/products.html",

        top_products=ProductReportService.top_selling(),

        least_products=ProductReportService.least_selling(),

        low_stock=ProductReportService.low_stock(),

        out_of_stock=ProductReportService.out_of_stock(),

        inventory_value=ProductReportService.inventory_value(),

        category_sales=ProductReportService.category_sales()

    )
# ================CustomerReport===============
@reports_bp.route("/customers")
@admin_required
def customers():

    return render_template(

        "admin/reports/customers.html",

        total_customers=CustomerReportService.total_customers(),

        new_customers=CustomerReportService.new_customers(),

        top_customers=CustomerReportService.top_customers(),

        highest_orders=CustomerReportService.highest_order_count(),

        average_order=CustomerReportService.average_order_value()

    )
    
# ================InventoryRepor=====
@reports_bp.route("/inventory")
@admin_required
def inventory():

    return render_template(

        "admin/reports/inventory.html",

        summary=InventoryReportService.stock_summary(),

        low_stock=InventoryReportService.low_stock(),

        out_of_stock=InventoryReportService.out_of_stock(),

        highest_stock=InventoryReportService.highest_stock()

    )