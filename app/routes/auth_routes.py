"""
Auth Module
POST /api/auth/register  – create a user account linked to a staff member
POST /api/auth/login     – returns JWT access token
GET  /api/auth/me        – returns current logged-in user info
"""

from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

from app import db, bcrypt
from app.models import User, Staff
from app.utils import success, error

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    required = ["staff_id", "full_name", "email", "password", "department"]
    missing = [f for f in required if not data.get(f)]
    if missing:
        return error(f"Missing fields: {', '.join(missing)}")

    # Validate staff exists
    staff = Staff.query.get(data["staff_id"])
    if not staff:
        return error("Staff ID not found. Create a staff record first.", 404)

    # Check duplicate email
    if User.query.filter_by(email=data["email"]).first():
        return error("A user with this email already exists.", 409)

    hashed = bcrypt.generate_password_hash(data["password"]).decode("utf-8")
    user = User(
        staff_id      = data["staff_id"],
        department    = data.get("department"),
        full_name     = data["full_name"],
        phone_number  = data.get("phone_number"),
        email         = data["email"],
        password_hash = hashed,
    )
    db.session.add(user)
    db.session.commit()
    return success(user.to_dict(), "User registered successfully.", 201)


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    if not data.get("email") or not data.get("password"):
        return error("Email and password are required.")

    user = User.query.filter_by(email=data["email"]).first()
    if not user or not bcrypt.check_password_hash(user.password_hash, data["password"]):
        return error("Invalid email or password.", 401)

    token = create_access_token(identity=str(user.user_id))
    user_data = user.to_dict()
    user_data["token"] = token
    
    return success(
        user_data,
        "Login successful."
    )


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user:
        return error("User not found.", 404)
    return success(user.to_dict())
