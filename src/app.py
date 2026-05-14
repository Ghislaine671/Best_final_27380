"""Application factory and configuration."""

import os
from flask import Flask
from sqlalchemy import inspect
from .extensions import db, login_manager
from .routes.auth import auth_bp
from .routes.workload import workload_bp
from .routes.feedback import feedback_bp
from .routes.performance import performance_bp
from .routes.web import web_bp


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

    app.register_blueprint(web_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(workload_bp, url_prefix="/workload")
    app.register_blueprint(feedback_bp, url_prefix="/feedback")
    app.register_blueprint(performance_bp, url_prefix="/performance")

    with app.app_context():
        # Import all models so SQLAlchemy registers them before create_all()
        from .models import user, department, lecturer, course, workload, performance  # noqa: F401
        
        # Try to create tables, but safely handle if they already exist
        try:
            # Check if database has any tables already
            inspector = inspect(db.engine)
            has_tables = len(inspector.get_table_names()) > 0
            
            if not has_tables:
                db.create_all()
                _seed_demo_data()
        except Exception:
            # If check fails, try creating - SQLAlchemy will handle duplicates gracefully
            try:
                db.create_all()
                _seed_demo_data()
            except Exception:
                # Tables already exist, just continue
                pass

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

    dept = Department(name="Information Technology", faculty="Science & Technology")
    dept2 = Department(name="Business Administration", faculty="Business")
    dept3 = Department(name="Education", faculty="Education")
    db.session.add_all([dept, dept2, dept3])
    db.session.flush()

    # ── Admin ────────────────────────────────────────────────
    admin_user = User(
        name="Admin AUCA",
        email="admin@auca.ac.rw",
        password_hash=generate_password_hash("admin123"),
        role=Role.ADMIN,
    )

    # ── HR ───────────────────────────────────────────────────
    hr_user = User(
        name="Marie Claire Uwimana",
        email="m.uwimana@auca.ac.rw",
        password_hash=generate_password_hash("hr123"),
        role=Role.HR,
    )

    # ── Heads of Department ──────────────────────────────────
    hod_user1 = User(
        name="Dr. Jean Pierre Habimana",
        email="jp.habimana@auca.ac.rw",
        password_hash=generate_password_hash("hod123"),
        role=Role.HOD,
    )
    hod_user2 = User(
        name="Dr. Claudine Mukamana",
        email="c.mukamana@auca.ac.rw",
        password_hash=generate_password_hash("hod123"),
        role=Role.HOD,
    )

    # ── Lecturers ────────────────────────────────────────────
    lec_user1 = User(
        name="Mr. Eric Nkurunziza",
        email="e.nkurunziza@auca.ac.rw",
        password_hash=generate_password_hash("lec123"),
        role=Role.LECTURER,
    )
    lec_user2 = User(
        name="Ms. Diane Ingabire",
        email="d.ingabire@auca.ac.rw",
        password_hash=generate_password_hash("lec123"),
        role=Role.LECTURER,
    )
    lec_user3 = User(
        name="Mr. Patrick Niyonzima",
        email="p.niyonzima@auca.ac.rw",
        password_hash=generate_password_hash("lec123"),
        role=Role.LECTURER,
    )

    # ── Students ─────────────────────────────────────────────
    stu_user1 = User(
        name="Alice Uwase",
        email="a.uwase@students.auca.ac.rw",
        password_hash=generate_password_hash("stu123"),
        role=Role.STUDENT,
    )
    stu_user2 = User(
        name="Bob Mugisha",
        email="b.mugisha@students.auca.ac.rw",
        password_hash=generate_password_hash("stu123"),
        role=Role.STUDENT,
    )
    stu_user3 = User(
        name="Grace Iradukunda",
        email="g.iradukunda@students.auca.ac.rw",
        password_hash=generate_password_hash("stu123"),
        role=Role.STUDENT,
    )
    stu_user4 = User(
        name="David Nshimiyimana",
        email="d.nshimiyimana@students.auca.ac.rw",
        password_hash=generate_password_hash("stu123"),
        role=Role.STUDENT,
    )

    db.session.add_all([
        admin_user, hr_user,
        hod_user1, hod_user2,
        lec_user1, lec_user2, lec_user3,
        stu_user1, stu_user2, stu_user3, stu_user4,
    ])
    db.session.flush()

    # ── Lecturer Profiles ────────────────────────────────────
    lecturer1 = Lecturer(
        user_id=lec_user1.id, staff_id="AUCA-L001",
        department_id=dept.id,
        specialisations="Algorithms,Data Structures",
        max_hours=20,
    )
    lecturer2 = Lecturer(
        user_id=lec_user2.id, staff_id="AUCA-L002",
        department_id=dept.id,
        specialisations="Web Development,Databases",
        max_hours=20,
    )
    lecturer3 = Lecturer(
        user_id=lec_user3.id, staff_id="AUCA-L003",
        department_id=dept2.id,
        specialisations="Accounting,Finance",
        max_hours=20,
    )
    db.session.add_all([lecturer1, lecturer2, lecturer3])

    # ── Courses ──────────────────────────────────────────────
    courses = [
        Course(code="IT101", title="Introduction to Programming",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="IT201", title="Data Structures",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="IT301", title="Algorithms & Complexity",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="IT401", title="Web Development",
               credit_hours=3, semester="2024-S1", department_id=dept.id),
        Course(code="BA101", title="Introduction to Business",
               credit_hours=3, semester="2024-S1", department_id=dept2.id),
    ]
    db.session.add_all(courses)
    db.session.commit()
