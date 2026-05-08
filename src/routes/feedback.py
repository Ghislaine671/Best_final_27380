"""Feedback submission routes."""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from ..services.feedback_service import FeedbackService

feedback_bp = Blueprint("feedback", __name__)
_service = FeedbackService()


@feedback_bp.post("/submit")
@login_required
def submit():
    """Submit student feedback for a course/lecturer.

    Request JSON:
        course_id (int): Course being rated.
        lecturer_id (int): Lecturer being rated.
        score (int): Rating 1–5.
        comment (str, optional): Free-text comment.

    Returns:
        201 with feedback id on success.
        400 on validation error.
    """
    data = request.get_json(silent=True) or {}
    try:
        feedback = _service.submit_feedback(
            student_id=current_user.id,
            course_id=int(data["course_id"]),
            lecturer_id=int(data["lecturer_id"]),
            score=int(data["score"]),
            comment=data.get("comment", ""),
        )
        return jsonify({"feedback_id": feedback.id}), 201
    except (KeyError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400
