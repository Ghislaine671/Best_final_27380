"""Shared pytest fixtures for AcademiQ tests."""

import pytest
from src.app import create_app
from src.extensions import db as _db
from src.models.user import User, Role
from src.models.department import Department
from src.models.course import Course
from src.models.lecturer import Lecturer
from werkzeug.security import generate_password_hash


@pytest.fixture(scope="session")
def app():
    """Create application with in-memory SQLite for the test session."""
    test_config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": False,
        "SECRET_KEY": "test-secret",
        "MAX_LECTURER_HOURS": 20,
        "LOGIN_DISABLED": True,
    }
    application = create_app(config_override=test_config)
    return application


@pytest.fixture(scope="session")
def db(app):
    """Provide the database bound to the test app."""
    with app.app_context():
        yield _db


@pytest.fixture()
def client(app):
    """Flask test client with active application context."""
    with app.test_client() as c:
        with app.app_context():
            yield c


@pytest.fixture()
def seed_data(db, app):
    """Seed minimal test data and return references."""
    with app.app_context():
        dept = Department(name="Test Dept", faculty="Test Faculty")
        db.session.add(dept)
        db.session.flush()

        hod_user = User(
            name="Test HoD",
            email="hod_test@nxu.edu",
            password_hash=generate_password_hash("hod123"),
            role=Role.HOD,
        )
        lec_user = User(
            name="Test Lecturer",
            email="lec_test@nxu.edu",
            password_hash=generate_password_hash("lec123"),
            role=Role.LECTURER,
        )
        stu_user = User(
            name="Test Student",
            email="stu_test@nxu.edu",
            password_hash=generate_password_hash("stu123"),
            role=Role.STUDENT,
        )
        db.session.add_all([hod_user, lec_user, stu_user])
        db.session.flush()

        lecturer = Lecturer(
            user_id=lec_user.id,
            staff_id="TEST-L001",
            department_id=dept.id,
            max_hours=20,
        )
        db.session.add(lecturer)

        course = Course(
            code="TEST101",
            title="Test Course",
            credit_hours=3,
            semester="2024-S1",
            department_id=dept.id,
        )
        db.session.add(course)
        db.session.commit()

        return {
            "dept": dept,
            "hod_user": hod_user,
            "lec_user": lec_user,
            "stu_user": stu_user,
            "lecturer": lecturer,
            "course": course,
        }
