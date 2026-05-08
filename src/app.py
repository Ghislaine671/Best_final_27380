"""Application factory and configuration."""

import os
from flask import Flask
from .extensions import db, login_manager
from .routes.auth import auth_bp
from .routes.workload import workload_bp
from .routes.feedback import feedback_bp
from .routes.performance import performance_bp


def create_app(config_override: dict | None = None) -> Flask:
    """Create and configure the Flask application.

    Args:
        config_override: Optional dict to override default config values.
            Useful for testing (e.g. in-memory SQLite).

    Returns:
        Configured Flask application instance.
    """
    app = Flask(__name__, template_folder="templates",
                static_folder="static")

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///academiq.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["MAX_LECTURER_HOURS"] = int(
        os.getenv("MAX_LECTURER_HOURS", "20")
    )

    if config_override:
        app.config.update(config_override)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(workload_bp, url_prefix="/workload")
    app.register_blueprint(feedback_bp, url_prefix="/feedback")
    app.register_blueprint(performance_bp, url_prefix="/performance")

    with app.app_context():
        # Import all models so SQLAlchemy registers them before create_all()
        from .models import user, department, lecturer, course, workload, performance  # noqa: F401
        db.create_all()
        _seed_demo_data()

    return app


def _seed_demo_data() -> None:
    """Seed minimal demo data if the database is empty."""
    from .models.user import User, Role
    from .models.department import Department
    from .models.course import Course
    from .models.lecturer import Lecturer
    from werkzeug.security import generate_password_hash

    if User.query.first():
        return  # already seeded

    dept = Department(name="Computer Science", faculty="Engineering")
    db.session.add(dept)
    db.session.flush()

    admin_user = User(
        name="Admin User",
        email="admin@nxu.edu",
        password_hash=generate_password_hash("admin123"),
        role=Role.ADMIN,
    )
    hod_user = User(
        name="Dr. Alice Mensah",
        email="alice@nxu.edu",
        password_hash=generate_password_hash("hod123"),
        role=Role.HOD,
    )
    lec_user = User(
        name="Mr. Bob Asante",
        email="bob@nxu.edu",
        password_hash=generate_password_hash("lec123"),
        role=Role.LECTURER,
    )
    db.session.add_all([admin_user, hod_user, lec_user])
    db.session.flush()

    lecturer = Lecturer(
        user_id=lec_user.id,
        staff_id="NXU-L001",
        department_id=dept.id,
        specialisations="Algorithms,Data Structures",
        max_hours=20,
    )
    db.session.add(lecturer)

    courses = [
        Course(code="CS101", title="Intro to Programming",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="CS201", title="Data Structures",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="CS301", title="Algorithms",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
    ]
    db.session.add_all(courses)
    db.session.commit()
