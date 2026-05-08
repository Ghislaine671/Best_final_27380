"""Web page routes — serve HTML templates."""

from flask import Blueprint, render_template
from flask_login import login_required

web_bp = Blueprint("web", __name__)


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
