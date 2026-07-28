from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
# from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from apps.extensions import login_manager
from apps.context_processors import inject_global_data
from apps.extensions import db
migrate = Migrate()



def create_app():
    app = Flask(__name__)

    app.config.from_object("apps.config.Config")

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    app.config['SECRET_KEY'] = "Mysupersecrete_key"
    csrf=CSRFProtect(app)
    with app.app_context():
        from apps.utils.create_admin import create_admin
        create_admin()
    
    
    from apps.auth import auth_bp
    from apps.products.routes import products_bp
    from apps.cart import cart_bp
    from apps.checkout.routes import checkout_bp
    from apps.orders.routes import orders_bp
    from apps.payments import payments_bp
    # from apps.users.routes import users_bp
    from apps.address import address_bp
    from apps.admin.routes import admin_bp
    # # from apps.api.routes import api_bp
    from apps.reports.routes import reports_bp
    from apps.wishlist.routes import wishlist_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(checkout_bp,url_prefix="/checkout")
    app.register_blueprint(orders_bp)
    app.register_blueprint(payments_bp,url_prefix="/payments")
    # app.register_blueprint(users_bp)
    app.register_blueprint(address_bp)
    app.register_blueprint(admin_bp)
    # app.register_blueprint(api_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(wishlist_bp)
    app.context_processor(inject_global_data)
    import apps.models

    return app