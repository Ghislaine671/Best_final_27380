"""Lecturer profile model."""

from ..extensions import db


class Lecturer(db.Model):
    """Lecturer profile linked to a User account.

    Attributes:
        id: Primary key.
        user_id: FK to users table.
        staff_id: University staff identifier.
        department_id: FK to departments table.
        specialisations: Comma-separated list of subject areas.
        max_hours: Maximum allowed contact hours per semester.
    """

    __tablename__ = "lecturers"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True
    )
    staff_id = db.Column(db.String(20), unique=True, nullable=False)
    department_id = db.Column(
        db.Integer, db.ForeignKey("departments.id"), nullable=False
    )
    specialisations = db.Column(db.String(255), default="")
    max_hours = db.Column(db.Integer, default=20)

    user = db.relationship("User", backref="lecturer_profile")
    assignments = db.relationship(
        "WorkloadAssignment", backref="lecturer", lazy=True
    )
    feedbacks = db.relationship("Feedback", backref="lecturer", lazy=True)
    performance_records = db.relationship(
        "PerformanceRecord", backref="lecturer", lazy=True
    )

    def get_current_load(self, semester: str) -> int:
        """Calculate total assigned contact hours for a given semester.

        Args:
            semester: Semester identifier string (e.g. '2024-S1').

        Returns:
            Sum of contact hours from approved assignments.
        """
        from .workload import WorkloadAssignment, AssignmentStatus
        return sum(
            a.contact_hours
            for a in self.assignments
            if a.semester == semester
            and a.status == AssignmentStatus.APPROVED
        )

    def __repr__(self) -> str:
        return f"<Lecturer {self.staff_id}>"
