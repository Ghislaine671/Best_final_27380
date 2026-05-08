"""Feedback and PerformanceRecord models."""

from datetime import datetime, timezone
from ..extensions import db


class Feedback(db.Model):
    """Student feedback on a lecturer for a specific course.

    Attributes:
        id: Primary key.
        student_id: ID of the submitting student (anonymous int).
        course_id: FK to courses table.
        lecturer_id: FK to lecturers table.
        score: Rating 1–5.
        comment: Optional free-text comment.
        submitted_at: Submission timestamp.
    """

    __tablename__ = "feedbacks"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, nullable=False)
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False
    )
    lecturer_id = db.Column(
        db.Integer, db.ForeignKey("lecturers.id"), nullable=False
    )
    score = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, default="")
    submitted_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self) -> str:
        return f"<Feedback course={self.course_id} score={self.score}>"


class PerformanceRecord(db.Model):
    """Aggregated KPI record for a lecturer per semester.

    Attributes:
        id: Primary key.
        lecturer_id: FK to lecturers table.
        semester: Semester identifier.
        avg_feedback_score: Mean student feedback score.
        courses_taught: Number of courses assigned.
        total_hours: Total contact hours.
        kpi_score: Computed composite KPI (0–100).
    """

    __tablename__ = "performance_records"

    id = db.Column(db.Integer, primary_key=True)
    lecturer_id = db.Column(
        db.Integer, db.ForeignKey("lecturers.id"), nullable=False
    )
    semester = db.Column(db.String(20), nullable=False)
    avg_feedback_score = db.Column(db.Float, default=0.0)
    courses_taught = db.Column(db.Integer, default=0)
    total_hours = db.Column(db.Integer, default=0)
    kpi_score = db.Column(db.Float, default=0.0)

    __table_args__ = (
        db.UniqueConstraint(
            "lecturer_id", "semester", name="uq_lecturer_semester"
        ),
    )

    def __repr__(self) -> str:
        return (
            f"<PerformanceRecord lecturer={self.lecturer_id} "
            f"semester={self.semester} kpi={self.kpi_score:.1f}>"
        )
