from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from flask_cors import CORS

db = SQLAlchemy()
jwt = JWTManager()
bcrypt = Bcrypt()
migrate = Migrate()


def create_app(config=None):
    app = Flask(__name__)

    # Enable CORS for frontend
    CORS(app, resources={r"/api/*": {"origins": "*"}})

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
    try:
        from app.routes.auth_routes import auth_bp
        app.register_blueprint(auth_bp, url_prefix="/api/auth")
    except ImportError:
        pass
    
    try:
        from app.routes.patient_routes import patient_bp
        app.register_blueprint(patient_bp, url_prefix="/api/patients")
    except ImportError:
        pass
    
    try:
        from app.routes.billing_routes import billing_bp
        app.register_blueprint(billing_bp, url_prefix="/api/billing")
    except ImportError:
        pass
    
    try:
        from app.routes.pharmacy_detailed_routes import pharmacy_detailed_bp
        app.register_blueprint(pharmacy_detailed_bp, url_prefix="/api/pharmacy")
    except ImportError:
        pass
    
    try:
        from app.routes.sha_routes import sha_bp
        app.register_blueprint(sha_bp, url_prefix="/api/sha")
    except ImportError:
        pass
    
    try:
        from app.routes.booking_routes import booking_bp
        app.register_blueprint(booking_bp, url_prefix="/api/bookings")
    except ImportError:
        pass
    
    try:
        from app.routes.doctor_routes import doctor_bp
        app.register_blueprint(doctor_bp, url_prefix="/api/doctor")
    except ImportError:
        pass
    
    try:
        from app.routes.finance_routes import finance_bp
        app.register_blueprint(finance_bp, url_prefix="/api/finance")
    except ImportError:
        pass
    
    try:
        from app.routes.receptionist_routes import receptionist_bp
        app.register_blueprint(receptionist_bp, url_prefix="/api/receptionist")
    except ImportError:
        pass

    # Health check
    @app.route("/api/health")
    def health():
        return {"status": "ok", "system": "Jamii Hospital MS"}, 200

    return app
