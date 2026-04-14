"""Feedback submission and KPI computation service."""

from ..models.performance import Feedback, PerformanceRecord
from ..models.workload import AssignmentStatus
from ..repositories.repositories import (
    FeedbackRepository,
    PerformanceRepository,
    WorkloadRepository,
)


class FeedbackService:
    """Handles student feedback submission and KPI recalculation.

    KPI Formula (0–100):
        feedback_component = (avg_score / 5) * 60   (60% weight)
        workload_component  = min(total_hours / 20, 1) * 40  (40% weight)
        kpi_score = feedback_component + workload_component
    """

    FEEDBACK_WEIGHT = 0.60
    WORKLOAD_WEIGHT = 0.40
    MAX_SCORE = 5.0
    MAX_HOURS = 20

    def __init__(self) -> None:
        self._feedback_repo = FeedbackRepository()
        self._performance_repo = PerformanceRepository()
        self._workload_repo = WorkloadRepository()

    def submit_feedback(
        self,
        student_id: int,
        course_id: int,
        lecturer_id: int,
        score: int,
        comment: str = "",
    ) -> Feedback:
        """Save student feedback and trigger KPI recalculation.

        Args:
            student_id: Anonymous student identifier.
            course_id: Course being rated.
            lecturer_id: Lecturer being rated.
            score: Rating between 1 and 5.
            comment: Optional free-text comment.

        Returns:
            Saved Feedback instance.

        Raises:
            ValueError: If score is outside 1–5 range.
        """
        if not 1 <= score <= 5:
            raise ValueError("Score must be between 1 and 5.")

        feedback = Feedback(
            student_id=student_id,
            course_id=course_id,
            lecturer_id=lecturer_id,
            score=score,
            comment=comment,
        )
        saved = self._feedback_repo.save(feedback)

        from ..models.course import Course
        from ..extensions import db
        course = db.session.get(Course, course_id)
        if course:
            self._recalculate_kpi(lecturer_id, course.semester)

        return saved

    def _recalculate_kpi(
        self, lecturer_id: int, semester: str
    ) -> PerformanceRecord:
        """Recompute and persist the KPI for a lecturer/semester pair.

        Args:
            lecturer_id: Lecturer primary key.
            semester: Semester identifier.

        Returns:
            Updated or created PerformanceRecord.
        """
        avg_score = self._feedback_repo.get_avg_score(
            lecturer_id, semester
        )
        assignments = self._workload_repo.get_by_lecturer_semester(
            lecturer_id, semester
        )
        approved = [
            a for a in assignments
            if a.status == AssignmentStatus.APPROVED
        ]
        total_hours = sum(a.contact_hours for a in approved)
        courses_taught = len(approved)

        feedback_component = (
            avg_score / self.MAX_SCORE
        ) * (self.FEEDBACK_WEIGHT * 100)
        workload_component = (
            min(total_hours / self.MAX_HOURS, 1.0)
        ) * (self.WORKLOAD_WEIGHT * 100)
        kpi = round(feedback_component + workload_component, 2)

        record = self._performance_repo.get_by_lecturer_semester(
            lecturer_id, semester
        )
        if not record:
            record = PerformanceRecord(
                lecturer_id=lecturer_id, semester=semester
            )

        record.avg_feedback_score = round(avg_score, 2)
        record.courses_taught = courses_taught
        record.total_hours = total_hours
        record.kpi_score = kpi

        return self._performance_repo.save(record)
