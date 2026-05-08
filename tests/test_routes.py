"""Integration tests for workload and feedback endpoints."""

import json


def _login(client, email="hod_test@nxu.edu", password="hod123"):
    """Helper: log in and return the client (session cookie is stored)."""
    client.post(
        "/auth/login",
        data=json.dumps({"email": email, "password": password}),
        content_type="application/json",
    )
    return client


class TestWorkloadEndpoints:
    """HTTP-level tests for /workload routes."""

    def test_assign_valid_returns_201(self, client, seed_data):
        """TC-WL-01 (HTTP): Valid assignment returns 201."""
        _login(client)
        response = client.post(
            "/workload/assign",
            data=json.dumps({
                "lecturer_id": seed_data["lecturer_id"],
                "course_id": seed_data["course_id"],
                "contact_hours": 4,
                "semester": "HTTP-S1",
            }),
            content_type="application/json",
        )
        assert response.status_code == 201
        body = response.get_json()
        assert body["status"] == "pending"

    def test_assign_policy_violation_returns_400(self, client, seed_data):
        """TC-WL-02 (HTTP): Exceeding max hours returns 400."""
        _login(client)
        response = client.post(
            "/workload/assign",
            data=json.dumps({
                "lecturer_id": seed_data["lecturer_id"],
                "course_id": seed_data["course_id"],
                "contact_hours": 25,
                "semester": "HTTP-S2",
            }),
            content_type="application/json",
        )
        assert response.status_code == 400
        assert "error" in response.get_json()

    def test_missing_fields_returns_400(self, client):
        """TC-WL-06 (HTTP): Missing required fields returns 400."""
        _login(client)
        response = client.post(
            "/workload/assign",
            data=json.dumps({"lecturer_id": 1}),
            content_type="application/json",
        )
        assert response.status_code == 400


class TestFeedbackEndpoints:
    """HTTP-level tests for /feedback routes."""

    def test_valid_feedback_returns_201(self, client, seed_data):
        """TC-FB-01 (HTTP): Valid feedback submission returns 201."""
        _login(client, "lec_test@nxu.edu", "lec123")
        response = client.post(
            "/feedback/submit",
            data=json.dumps({
                "course_id": seed_data["course_id"],
                "lecturer_id": seed_data["lecturer_id"],
                "score": 4,
                "comment": "Very helpful.",
            }),
            content_type="application/json",
        )
        assert response.status_code == 201
        assert "feedback_id" in response.get_json()

    def test_invalid_score_returns_400(self, client, seed_data):
        """TC-FB-02 (HTTP): Score out of range returns 400."""
        _login(client, "lec_test@nxu.edu", "lec123")
        response = client.post(
            "/feedback/submit",
            data=json.dumps({
                "course_id": seed_data["course_id"],
                "lecturer_id": seed_data["lecturer_id"],
                "score": 10,
            }),
            content_type="application/json",
        )
        assert response.status_code == 400

    def test_missing_course_id_returns_400(self, client, seed_data):
        """TC-FB-04 (HTTP): Missing course_id returns 400."""
        _login(client, "lec_test@nxu.edu", "lec123")
        response = client.post(
            "/feedback/submit",
            data=json.dumps({
                "lecturer_id": seed_data["lecturer_id"],
                "score": 3,
            }),
            content_type="application/json",
        )
        assert response.status_code == 400
