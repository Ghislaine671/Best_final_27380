"""Web page routes — serve HTML templates."""

from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from ..repositories.repositories import LecturerRepository, CourseRepository

web_bp = Blueprint("web", __name__)
_lecturer_repo = LecturerRepository()
_course_repo = CourseRepository()


@web_bp.get("/api/lecturers")
@login_required
def api_lecturers():
    """Return all lecturers with id and name for dropdowns."""
    lecturers = _lecturer_repo.get_all()
    return jsonify([
        {"id": l.id, "name": l.user.name, "staff_id": l.staff_id}
        for l in lecturers
    ])


@web_bp.get("/api/courses")
@login_required
def api_courses():
    """Return courses for a semester for dropdowns."""
    from flask import request
    semester = request.args.get("semester", "2024-S1")
    courses = _course_repo.get_by_semester(semester)
    return jsonify([
        {"id": c.id, "title": c.title, "code": c.code}
        for c in courses
    ])


@web_bp.get("/api/my-assignments")
@login_required
def api_my_assignments():
    """Return all assignments for the currently logged-in lecturer."""
    from flask_login import current_user
    from ..repositories.repositories import WorkloadRepository, CourseRepository
    lecturer = _lecturer_repo.get_by_user_id(current_user.id)
    if not lecturer:
        return jsonify([]), 200
    assignments = WorkloadRepository().get_all()
    assignments = [a for a in assignments if a.lecturer_id == lecturer.id]
    course_repo = CourseRepository()
    result = []
    for a in assignments:
        course = course_repo.get_by_id(a.course_id)
        result.append({
            "id": a.id,
            "course_code": course.code if course else "",
            "course_title": course.title if course else "",
            "contact_hours": a.contact_hours,
            "semester": a.semester,
            "classroom": a.classroom or "TBA",
            "status": a.status.value,
        })
    return jsonify(result)

@web_bp.get("/")
def index():
    return render_template("login.html")


@web_bp.get("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@web_bp.get("/workload-page")
@login_required
def workload_page():
    return render_template("workload.html")


@web_bp.get("/feedback-page")
@login_required
def feedback_page():
    return render_template("feedback.html")


@web_bp.get("/performance-page")
@login_required
def performance_page():
    return render_template("performance.html")
