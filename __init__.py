from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate

db = SQLAlchemy()
jwt = JWTManager()
bcrypt = Bcrypt()
migrate = Migrate()


def create_app(config=None):
    app = Flask(__name__)

    # Load config
    if config is None:
        from config.config import get_config
        app.config.from_object(get_config())
    else:
        app.config.from_object(config)

    # Init extensions
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    migrate.init_app(app, db)

    # Register all blueprints
    from app.routes.auth_routes import auth_bp
    from app.routes.staff_routes import staff_bp
    from app.routes.patient_routes import patient_bp
    from app.routes.booking_routes import booking_bp
    from app.routes.lab_routes import lab_bp
    from app.routes.billing_routes import billing_bp
    from app.routes.inventory_routes import inventory_bp
    from app.routes.pharmacy_routes import pharmacy_bp
    from app.routes.sha_routes import sha_bp

    app.register_blueprint(auth_bp,      url_prefix="/api/auth")
    app.register_blueprint(staff_bp,     url_prefix="/api/staff")
    app.register_blueprint(patient_bp,   url_prefix="/api/patients")
    app.register_blueprint(booking_bp,   url_prefix="/api/bookings")
    app.register_blueprint(lab_bp,       url_prefix="/api/lab")
    app.register_blueprint(billing_bp,   url_prefix="/api/billing")
    app.register_blueprint(inventory_bp, url_prefix="/api/inventory")
    app.register_blueprint(pharmacy_bp,  url_prefix="/api/pharmacy")
    app.register_blueprint(sha_bp,       url_prefix="/api/sha")

    # Health check
    @app.route("/api/health")
    def health():
        return {"status": "ok", "system": "Jamii Hospital MS"}, 200

    return app
