"""Workload assignment model."""

import enum
from datetime import datetime, timezone
from ..extensions import db


class AssignmentStatus(enum.Enum):
    """Lifecycle states of a workload assignment."""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class WorkloadAssignment(db.Model):
    """Records the assignment of a course to a lecturer.

    Attributes:
        id: Primary key.
        lecturer_id: FK to lecturers table.
        course_id: FK to courses table.
        contact_hours: Weekly contact hours for this assignment.
        semester: Semester identifier.
        assigned_by_id: FK to users table (HoD who assigned).
        assigned_at: Timestamp of assignment creation.
        status: Current assignment status.
    """

    __tablename__ = "workload_assignments"

    id = db.Column(db.Integer, primary_key=True)
    lecturer_id = db.Column(
        db.Integer, db.ForeignKey("lecturers.id"), nullable=False
    )
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False
    )
    contact_hours = db.Column(db.Integer, nullable=False)
    semester = db.Column(db.String(20), nullable=False)
    assigned_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False
    )
    classroom = db.Column(db.String(50), nullable=True)
    assigned_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
    )
    status = db.Column(
        db.Enum(AssignmentStatus),
        default=AssignmentStatus.PENDING,
        nullable=False,
    )

    assigned_by = db.relationship("User", foreign_keys=[assigned_by_id])

    def __repr__(self) -> str:
        return (
            f"<WorkloadAssignment lecturer={self.lecturer_id} "
            f"course={self.course_id} status={self.status.value}>"
        )
