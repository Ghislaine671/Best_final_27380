"""Course model."""

from ..extensions import db


class Course(db.Model):
    """A university course offered in a semester.

    Attributes:
        id: Primary key.
        code: Unique course code (e.g. 'CS101').
        title: Full course title.
        credit_hours: Academic credit value.
        semester: Semester identifier.
        department_id: FK to departments table.
    """

    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    credit_hours = db.Column(db.Integer, nullable=False)
    semester = db.Column(db.String(20), nullable=False)
    department_id = db.Column(
        db.Integer, db.ForeignKey("departments.id"), nullable=False
    )

    assignments = db.relationship(
        "WorkloadAssignment", backref="course", lazy=True
    )
    feedbacks = db.relationship("Feedback", backref="course", lazy=True)

    def __repr__(self) -> str:
        return f"<Course {self.code}: {self.title}>"
