"""Performance reporting routes."""

from flask import Blueprint, jsonify, request
from flask_login import login_required
from ..repositories.repositories import PerformanceRepository

performance_bp = Blueprint("performance", __name__)
_repo = PerformanceRepository()


@performance_bp.get("/semester/<semester>")
@login_required
def semester_report(semester: str):
    """Return ranked performance records for a semester.

    Args:
        semester: Semester identifier in URL path.

    Returns:
        200 with list of performance records ordered by KPI descending.
    """
    records = _repo.get_all_for_semester(semester)
    return jsonify([
        {
            "lecturer_id": r.lecturer_id,
            "semester": r.semester,
            "avg_feedback_score": r.avg_feedback_score,
            "courses_taught": r.courses_taught,
            "total_hours": r.total_hours,
            "kpi_score": r.kpi_score,
        }
        for r in records
    ]), 200


@performance_bp.get("/lecturer/<int:lecturer_id>")
@login_required
def lecturer_report(lecturer_id: int):
    """Return all performance records for a specific lecturer.

    Query params:
        semester (str, optional): Filter by semester.

    Returns:
        200 with performance record(s).
    """
    semester = request.args.get("semester")
    if semester:
        record = _repo.get_by_lecturer_semester(lecturer_id, semester)
        data = [record] if record else []
    else:
        from ..models.performance import PerformanceRecord
        data = PerformanceRecord.query.filter_by(
            lecturer_id=lecturer_id
        ).all()

    return jsonify([
        {
            "semester": r.semester,
            "avg_feedback_score": r.avg_feedback_score,
            "courses_taught": r.courses_taught,
            "total_hours": r.total_hours,
            "kpi_score": r.kpi_score,
        }
        for r in data
    ]), 200
