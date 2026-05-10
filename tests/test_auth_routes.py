"""Integration tests for authentication endpoints — TC-AUTH."""

import json


class TestAuthEndpoints:
    """HTTP-level tests for /auth routes."""

    def test_valid_login_returns_200(self, client):
        """TC-AUTH-01: Correct credentials return 200 and user info."""
        response = client.post(
            "/auth/login",
            data=json.dumps(
                {"email": "admin@auca.ac.rw", "password": "admin123"}
            ),
            content_type="application/json",
        )
        assert response.status_code == 200
        data = response.get_json()
        assert "role" in data
        assert data["role"] == "admin"

    def test_wrong_password_returns_401(self, client):
        """TC-AUTH-02: Wrong password returns 401."""
        response = client.post(
            "/auth/login",
            data=json.dumps(
                {"email": "admin@nxu.edu", "password": "wrongpass"}
            ),
            content_type="application/json",
        )
        assert response.status_code == 401

    def test_unknown_email_returns_401(self, client):
        """TC-AUTH-03: Non-existent email returns 401."""
        response = client.post(
            "/auth/login",
            data=json.dumps(
                {"email": "nobody@nxu.edu", "password": "any"}
            ),
            content_type="application/json",
        )
        assert response.status_code == 401

    def test_empty_body_returns_401(self, client):
        """TC-AUTH-04: Empty body returns 401."""
        response = client.post(
            "/auth/login",
            data=json.dumps({}),
            content_type="application/json",
        )
        assert response.status_code == 401
