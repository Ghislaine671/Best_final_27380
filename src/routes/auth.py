"""Authentication routes: login and logout."""

from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from ..repositories.repositories import UserRepository

auth_bp = Blueprint("auth", __name__)
_user_repo = UserRepository()


@auth_bp.post("/login")
def login():
    """Authenticate a user and start a session.

    Request JSON:
        email (str): User email address.
        password (str): Plain-text password.

    Returns:
        200 with user info on success.
        401 on invalid credentials.
    """
    data = request.get_json(silent=True) or {}
    user = _user_repo.get_by_email(data.get("email", ""))
    if not user or not check_password_hash(
        user.password_hash, data.get("password", "")
    ):
        return jsonify({"error": "Invalid credentials."}), 401

    login_user(user)
    return jsonify({"id": user.id, "name": user.name,
                    "role": user.role.value}), 200


@auth_bp.post("/logout")
@login_required
def logout():
    """End the current user session."""
    logout_user()
    return jsonify({"message": "Logged out."}), 200


@auth_bp.get("/me")
@login_required
def me():
    """Return the current logged-in user info."""
    return jsonify({
        "id": current_user.id,
        "name": current_user.name,
        "role": current_user.role.value,
    }), 200
