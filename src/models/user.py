"""User model with role-based access control."""

import enum
from flask_login import UserMixin
from ..extensions import db, login_manager


class Role(enum.Enum):
    """Enumeration of system roles."""
    ADMIN = "admin"
    HOD = "hod"
    LECTURER = "lecturer"
    STUDENT = "student"
    HR = "hr"


class User(UserMixin, db.Model):
    """Represents an authenticated system user.

    Attributes:
        id: Primary key.
        name: Full display name.
        email: Unique login email.
        password_hash: Bcrypt-hashed password.
        role: Role enum value controlling permissions.
    """

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.Enum(Role), nullable=False, default=Role.LECTURER)

    def __repr__(self) -> str:
        return f"<User {self.email} [{self.role.value}]>"


@login_manager.user_loader
def load_user(user_id: str) -> User | None:
    """Flask-Login callback to reload user from session."""
    return db.session.get(User, int(user_id))
