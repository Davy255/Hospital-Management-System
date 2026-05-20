"""
Utility functions for API responses and RBAC
"""
from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt_identity
from app.models import User


def success(data=None, message="Success", status_code=200):
    """Return a standardized success response."""
    return jsonify({
        "success": True,
        "message": message,
        "data": data
    }), status_code


def error(message="Error", status_code=400, data=None):
    """Return a standardized error response."""
    return jsonify({
        "success": False,
        "message": message,
        "data": data
    }), status_code


def paginate_query(query, page=1, per_page=10):
    """Paginate a query and return results with pagination info."""
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        "data": [item.to_dict() for item in paginated.items],
        "total": paginated.total,
        "pages": paginated.pages,
        "current_page": page,
        "per_page": per_page,
    }


def require_role(*allowed_roles):
    """Decorator to enforce role-based access control."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            try:
                user_id = int(get_jwt_identity())
                user = User.query.get(user_id)
                if not user:
                    return error("User not found", 404)
                if user.role not in allowed_roles:
                    return error(f"Access denied. Required role(s): {', '.join(allowed_roles)}", 403)
                return fn(*args, **kwargs)
            except Exception as e:
                return error(f"Authentication error: {str(e)}", 401)
        return wrapper
    return decorator


def get_current_user():
    """Get current authenticated user."""
    try:
        user_id = int(get_jwt_identity())
        return User.query.get(user_id)
    except:
        return None
