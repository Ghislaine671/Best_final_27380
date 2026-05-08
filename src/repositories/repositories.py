"""Domain-specific repositories extending BaseRepository."""

from sqlalchemy import func
from .base_repository import BaseRepository
from ..models.user import User
from ..models.lecturer import Lecturer
from ..models.course import Course
from ..models.workload import WorkloadAssignment, AssignmentStatus
from ..models.performance import Feedback, PerformanceRecord
from ..extensions import db


class UserRepository(BaseRepository[User]):
    """Repository for User entities."""

    def __init__(self) -> None:
        super().__init__(User)

    def get_by_email(self, email: str) -> User | None:
        """Find a user by their email address."""
        return User.query.filter_by(email=email).first()


class LecturerRepository(BaseRepository[Lecturer]):
    """Repository for Lecturer entities."""

    def __init__(self) -> None:
        super().__init__(Lecturer)

    def get_by_user_id(self, user_id: int) -> Lecturer | None:
        """Find a lecturer profile by their user account id."""
        return Lecturer.query.filter_by(user_id=user_id).first()

    def get_by_department(self, department_id: int) -> list[Lecturer]:
        """Return all lecturers in a given department."""
        return Lecturer.query.filter_by(
            department_id=department_id
        ).all()


class CourseRepository(BaseRepository[Course]):
    """Repository for Course entities."""

    def __init__(self) -> None:
        super().__init__(Course)

    def get_by_semester(self, semester: str) -> list[Course]:
        """Return all courses for a given semester."""
        return Course.query.filter_by(semester=semester).all()

    def get_unassigned(self, semester: str) -> list[Course]:
        """Return courses with no approved assignment in a semester."""
        assigned_ids = db.session.query(
            WorkloadAssignment.course_id
        ).filter(
            WorkloadAssignment.semester == semester,
            WorkloadAssignment.status == AssignmentStatus.APPROVED,
        ).subquery()
        return Course.query.filter(
            Course.semester == semester,
            ~Course.id.in_(assigned_ids),
        ).all()


class WorkloadRepository(BaseRepository[WorkloadAssignment]):
    """Repository for WorkloadAssignment entities."""

    def __init__(self) -> None:
        super().__init__(WorkloadAssignment)

    def get_by_lecturer_semester(
        self, lecturer_id: int, semester: str
    ) -> list[WorkloadAssignment]:
        """Return all assignments for a lecturer in a semester."""
        return WorkloadAssignment.query.filter_by(
            lecturer_id=lecturer_id, semester=semester
        ).all()

    def get_pending(self) -> list[WorkloadAssignment]:
        """Return all assignments awaiting approval."""
        return WorkloadAssignment.query.filter_by(
            status=AssignmentStatus.PENDING
        ).all()


class FeedbackRepository(BaseRepository[Feedback]):
    """Repository for Feedback entities."""

    def __init__(self) -> None:
        super().__init__(Feedback)

    def get_avg_score(
        self, lecturer_id: int, semester: str
    ) -> float:
        """Calculate average feedback score for a lecturer in a semester.

        Args:
            lecturer_id: Lecturer primary key.
            semester: Semester identifier.

        Returns:
            Average score as float, or 0.0 if no feedback exists.
        """
        result = (
            db.session.query(func.avg(Feedback.score))
            .join(Course, Feedback.course_id == Course.id)
            .filter(
                Feedback.lecturer_id == lecturer_id,
                Course.semester == semester,
            )
            .scalar()
        )
        return float(result) if result else 0.0


class PerformanceRepository(BaseRepository[PerformanceRecord]):
    """Repository for PerformanceRecord entities."""

    def __init__(self) -> None:
        super().__init__(PerformanceRecord)

    def get_by_lecturer_semester(
        self, lecturer_id: int, semester: str
    ) -> PerformanceRecord | None:
        """Fetch a performance record for a specific lecturer/semester."""
        return PerformanceRecord.query.filter_by(
            lecturer_id=lecturer_id, semester=semester
        ).first()

    def get_all_for_semester(
        self, semester: str
    ) -> list[PerformanceRecord]:
        """Return all performance records for a semester."""
        return PerformanceRecord.query.filter_by(
            semester=semester
        ).order_by(PerformanceRecord.kpi_score.desc()).all()
