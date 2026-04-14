"""Unit tests for WorkloadService — TC-WL-01 through TC-WL-06."""

import pytest
from src.services.workload_service import WorkloadService, PolicyViolationError
from src.models.workload import AssignmentStatus


class TestWorkloadService:
    """Tests for workload assignment business logic."""

    def test_valid_assignment_creates_pending_record(
        self, app, seed_data
    ):
        """TC-WL-01: Valid assignment within hour limit → PENDING status."""
        with app.app_context():
            service = WorkloadService()
            data = seed_data
            assignment = service.assign_course(
                lecturer_id=data["lecturer"].id,
                course_id=data["course"].id,
                contact_hours=5,
                semester="2024-S1",
                assigned_by_id=data["hod_user"].id,
            )
            assert assignment.id is not None
            assert assignment.status == AssignmentStatus.PENDING
            assert assignment.contact_hours == 5

    def test_policy_violation_raises_error(self, app, seed_data):
        """TC-WL-02: Assignment exceeding max hours raises PolicyViolationError."""
        with app.app_context():
            service = WorkloadService()
            data = seed_data
            with pytest.raises(PolicyViolationError) as exc_info:
                service.assign_course(
                    lecturer_id=data["lecturer"].id,
                    course_id=data["course"].id,
                    contact_hours=25,  # exceeds max of 20
                    semester="2024-S2",
                    assigned_by_id=data["hod_user"].id,
                )
            assert "maximum" in str(exc_info.value).lower()

    def test_approve_assignment(self, app, seed_data):
        """TC-WL-03: Approving a PENDING assignment sets status to APPROVED."""
        with app.app_context():
            service = WorkloadService()
            data = seed_data
            assignment = service.assign_course(
                lecturer_id=data["lecturer"].id,
                course_id=data["course"].id,
                contact_hours=3,
                semester="2024-S3",
                assigned_by_id=data["hod_user"].id,
            )
            updated = service.update_status(
                assignment.id, AssignmentStatus.APPROVED
            )
            assert updated.status == AssignmentStatus.APPROVED

    def test_reject_assignment(self, app, seed_data):
        """TC-WL-04: Rejecting a PENDING assignment sets status to REJECTED."""
        with app.app_context():
            service = WorkloadService()
            data = seed_data
            assignment = service.assign_course(
                lecturer_id=data["lecturer"].id,
                course_id=data["course"].id,
                contact_hours=3,
                semester="2024-S4",
                assigned_by_id=data["hod_user"].id,
            )
            updated = service.update_status(
                assignment.id, AssignmentStatus.REJECTED
            )
            assert updated.status == AssignmentStatus.REJECTED

    def test_invalid_lecturer_raises_value_error(self, app, seed_data):
        """TC-WL-05: Non-existent lecturer_id raises ValueError."""
        with app.app_context():
            service = WorkloadService()
            data = seed_data
            with pytest.raises(ValueError):
                service.assign_course(
                    lecturer_id=99999,
                    course_id=data["course"].id,
                    contact_hours=3,
                    semester="2024-S1",
                    assigned_by_id=data["hod_user"].id,
                )
