"""Workload business logic and policy enforcement."""

from flask import current_app
from ..models.workload import WorkloadAssignment, AssignmentStatus
from ..repositories.repositories import WorkloadRepository, LecturerRepository


class PolicyViolationError(Exception):
    """Raised when a workload assignment violates university policy."""


class WorkloadService:
    """Handles workload assignment creation and policy validation.

    Uses WorkloadRepository and LecturerRepository — never touches
    SQLAlchemy sessions directly (Repository Pattern).
    """

    def __init__(self) -> None:
        self._workload_repo = WorkloadRepository()
        self._lecturer_repo = LecturerRepository()

    def assign_course(
        self,
        lecturer_id: int,
        course_id: int,
        contact_hours: int,
        semester: str,
        assigned_by_id: int,
        classroom: str = "",
    ) -> WorkloadAssignment:
        """Create a new workload assignment after policy validation.

        Args:
            lecturer_id: Target lecturer primary key.
            course_id: Course to assign.
            contact_hours: Weekly contact hours for this course.
            semester: Semester identifier.
            assigned_by_id: User id of the HoD making the assignment.

        Returns:
            Saved WorkloadAssignment with PENDING status.

        Raises:
            PolicyViolationError: If assignment would exceed max hours.
        """
        lecturer = self._lecturer_repo.get_by_id(lecturer_id)
        if not lecturer:
            raise ValueError(f"Lecturer {lecturer_id} not found.")

        max_hours = current_app.config["MAX_LECTURER_HOURS"]
        current_load = lecturer.get_current_load(semester)

        if current_load + contact_hours > max_hours:
            raise PolicyViolationError(
                f"Assignment would exceed maximum of {max_hours} hours. "
                f"Current load: {current_load}h, "
                f"Requested: {contact_hours}h."
            )

        assignment = WorkloadAssignment(
            lecturer_id=lecturer_id,
            course_id=course_id,
            contact_hours=contact_hours,
            semester=semester,
            assigned_by_id=assigned_by_id,
            classroom=classroom,
            status=AssignmentStatus.PENDING,
        )
        return self._workload_repo.save(assignment)

    def update_status(
        self, assignment_id: int, status: AssignmentStatus
    ) -> WorkloadAssignment:
        """Update the status of an existing assignment.

        Args:
            assignment_id: Assignment primary key.
            status: New AssignmentStatus value.

        Returns:
            Updated WorkloadAssignment.

        Raises:
            ValueError: If assignment not found.
        """
        assignment = self._workload_repo.get_by_id(assignment_id)
        if not assignment:
            raise ValueError(f"Assignment {assignment_id} not found.")
        assignment.status = status
        return self._workload_repo.save(assignment)

    def get_lecturer_workload(
        self, lecturer_id: int, semester: str
    ) -> list[WorkloadAssignment]:
        """Return all assignments for a lecturer in a semester."""
        return self._workload_repo.get_by_lecturer_semester(
            lecturer_id, semester
        )
