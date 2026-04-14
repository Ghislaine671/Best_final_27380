"""Department model."""

from ..extensions import db


class Department(db.Model):
    """Academic department within a faculty.

    Attributes:
        id: Primary key.
        name: Department name (e.g. 'Computer Science').
        faculty: Parent faculty name.
    """

    __tablename__ = "departments"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    faculty = db.Column(db.String(120), nullable=False)

    lecturers = db.relationship("Lecturer", backref="department", lazy=True)
    courses = db.relationship("Course", backref="department", lazy=True)

    def __repr__(self) -> str:
        return f"<Department {self.name}>"
