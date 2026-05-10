"""Workload assignment routes."""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..services.workload_service import WorkloadService, PolicyViolationError
from ..models.workload import AssignmentStatus

workload_bp = Blueprint("workload", __name__)
_service = WorkloadService()


@workload_bp.post("/assign")
@login_required
def assign():
    """Assign a course to a lecturer.

    Request JSON:
        lecturer_id (int): Target lecturer id.
        course_id (int): Course to assign.
        contact_hours (int): Weekly contact hours.
        semester (str): Semester identifier.

    Returns:
        201 with assignment id on success.
        400 on policy violation or bad input.
    """
    data = request.get_json(silent=True) or {}
    try:
        assignment = _service.assign_course(
            lecturer_id=int(data["lecturer_id"]),
            course_id=int(data["course_id"]),
            contact_hours=int(data["contact_hours"]),
            semester=data["semester"],
            assigned_by_id=current_user.id,
            classroom=data.get("classroom", ""),
        )
        return jsonify({"assignment_id": assignment.id,
                        "status": assignment.status.value}), 201
    except PolicyViolationError as exc:
        return jsonify({"error": str(exc)}), 400
    except (KeyError, ValueError) as exc:
        return jsonify({"error": f"Bad request: {exc}"}), 400


@workload_bp.patch("/assign/<int:assignment_id>/status")
@login_required
def update_status(assignment_id: int):
    """Update the status of a workload assignment.

    Request JSON:
        status (str): One of 'approved' or 'rejected'.

    Returns:
        200 with updated status.
        400 on invalid status value.
        404 if assignment not found.
    """
    data = request.get_json(silent=True) or {}
    try:
        new_status = AssignmentStatus(data.get("status", ""))
        assignment = _service.update_status(assignment_id, new_status)
        return jsonify({"assignment_id": assignment.id,
                        "status": assignment.status.value}), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@workload_bp.get("/lecturer/<int:lecturer_id>")
@login_required
def get_workload(lecturer_id: int):
    """Retrieve all assignments for a lecturer in a semester.

    Query params:
        semester (str): Semester identifier.

    Returns:
        200 with list of assignments.
    """
    semester = request.args.get("semester", "")
    assignments = _service.get_lecturer_workload(lecturer_id, semester)
    return jsonify([
        {
            "id": a.id,
            "course_id": a.course_id,
            "contact_hours": a.contact_hours,
            "status": a.status.value,
        }
        for a in assignments
    ]), 200
