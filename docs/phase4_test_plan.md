# SOFTWARE TEST PLAN
# AcademiQ — Smart Academic Workload & Lecturer Performance Management System
# Case Study: Adventist University of Central Africa (AUCA)
# Version: 1.0 | Date: 2024
# Prepared by: AcademiQ Development Team

---

## 1. Introduction

### 1.1 Purpose
This Software Test Plan defines the strategy, scope, resources, schedule,
and deliverables for testing the AcademiQ system developed for AUCA.
It serves as a roadmap for all testing activities to ensure the system
meets functional and non-functional requirements before deployment.

### 1.2 Project Overview
AcademiQ is a web-based Smart Academic Workload and Lecturer Performance
Management System built for Adventist University of Central Africa (AUCA),
Kigali, Rwanda. It automates course workload assignment, enforces AUCA
policy rules, collects student feedback, computes KPI scores, and generates
performance reports for academic management.

### 1.3 Scope of Testing

**In Scope:**
- User Authentication (login, logout, session management)
- Role-Based Access Control (Admin, HoD, Lecturer, Student, HR)
- Workload Assignment Engine (policy enforcement, status updates)
- Student Feedback Submission (validation, storage)
- KPI Computation Engine (formula accuracy)
- Performance Reporting (semester reports, lecturer history)
- Frontend UI pages (login, dashboard, workload, feedback, performance)

**Out of Scope:**
- Load/stress testing at production scale
- Mobile browser testing
- Email notification delivery testing

---

## 2. Test Objectives

| # | Objective | Success Criterion |
|---|-----------|-------------------|
| 1 | Verify authentication security | Invalid credentials return 401, valid return 200 |
| 2 | Verify role-based access | Each role can only access permitted features |
| 3 | Verify policy enforcement | Assignments exceeding 20 hours are blocked |
| 4 | Verify KPI formula accuracy | KPI computed correctly from feedback + workload |
| 5 | Verify input validation | Invalid inputs return 400 with clear error messages |
| 6 | Verify data persistence | All saved records are retrievable from database |
| 7 | Verify UI functionality | All pages load and forms submit correctly |
| 8 | Verify Docker deployment | App runs correctly inside Docker container |

---

## 3. Test Types & Tools

| Type | Tool | Purpose |
|------|------|---------|
| Unit Tests | pytest | Test individual service and repository methods in isolation |
| Integration Tests | pytest-flask | Test HTTP API endpoints with in-memory SQLite database |
| Manual UI Tests | Browser | Verify frontend pages, forms, and navigation |
| Manual API Tests | curl / Postman | Test API endpoints directly |
| Smoke Tests | curl | Verify app works after Docker deployment |
| Regression Tests | pytest | Re-run full suite after every code change |

---

## 4. Test Environment

| Component | Specification |
|-----------|---------------|
| Operating System | Windows 10/11 |
| Python Version | 3.12 |
| Framework | Flask 3.0.3 |
| Test Database | SQLite (in-memory) |
| Test Framework | pytest 8.2.2 + pytest-flask 1.3.0 |
| Browser | Chrome / Edge / Firefox |
| Docker | Docker Desktop (Windows) |
| Version Control | Git |

---

## 5. Test Cases

### 5.1 Authentication Module

| ID | Test Case | Input | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| TC-AUTH-01 | Valid admin login | admin@auca.ac.rw / admin123 | 200, role=admin | Pass |
| TC-AUTH-02 | Valid student login | a.uwase@students.auca.ac.rw / stu123 | 200, role=student | Pass |
| TC-AUTH-03 | Wrong password | admin@auca.ac.rw / wrongpass | 401, error message | Pass |
| TC-AUTH-04 | Unknown email | nobody@auca.ac.rw / pass | 401, error message | Pass |
| TC-AUTH-05 | Empty body | {} | 401, error message | Pass |
| TC-AUTH-06 | Logout | POST /auth/logout | 200, session cleared | Pass |
| TC-AUTH-07 | Access protected page without login | GET /dashboard | Redirect to login | Pass |

### 5.2 Workload Assignment Module

| ID | Test Case | Input | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| TC-WL-01 | Valid assignment | lecturer_id=1, course_id=1, hours=5 | 201, status=pending | Pass |
| TC-WL-02 | Policy violation | contact_hours=25 (exceeds max 20) | 400, PolicyViolationError | Pass |
| TC-WL-03 | Approve assignment | PATCH status=approved | 200, status=approved | Pass |
| TC-WL-04 | Reject assignment | PATCH status=rejected | 200, status=rejected | Pass |
| TC-WL-05 | Invalid lecturer ID | lecturer_id=99999 | 400, error message | Pass |
| TC-WL-06 | Missing required fields | {} | 400, bad request | Pass |
| TC-WL-07 | View lecturer workload | GET /workload/lecturer/1 | 200, list of assignments | Pass |

### 5.3 Student Feedback Module

| ID | Test Case | Input | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| TC-FB-01 | Valid feedback score 5 | score=5, course_id=1 | 201, feedback_id returned | Pass |
| TC-FB-02 | Valid feedback score 1 | score=1, course_id=1 | 201, feedback_id returned | Pass |
| TC-FB-03 | Score above range | score=6 | 400, validation error | Pass |
| TC-FB-04 | Score below range | score=0 | 400, validation error | Pass |
| TC-FB-05 | Missing course_id | No course_id in body | 400, bad request | Pass |
| TC-FB-06 | Missing lecturer_id | No lecturer_id in body | 400, bad request | Pass |

### 5.4 KPI Computation Module

| ID | Test Case | Scenario | Expected KPI | Status |
|----|-----------|----------|--------------|--------|
| TC-KPI-01 | Perfect score, full load | avg=5.0, hours=20 | 100.0 | Pass |
| TC-KPI-02 | Good score, half load | avg=4.0, hours=10 | 68.0 | Pass |
| TC-KPI-03 | No feedback, no hours | avg=0.0, hours=0 | 0.0 | Pass |
| TC-KPI-04 | Hours capped at max | avg=5.0, hours=25 | 100.0 (capped) | Pass |
| TC-KPI-05 | Average score, full load | avg=2.5, hours=20 | 70.0 | Pass |

**KPI Formula Verification:**
```
feedback_component = (avg_score / 5) x 60
workload_component = min(total_hours / 20, 1) x 40
kpi_score          = feedback_component + workload_component

Example: avg=4.0, hours=10
  feedback  = (4.0/5) x 60 = 48.0
  workload  = (10/20) x 40 = 20.0
  KPI       = 48.0 + 20.0  = 68.0
```

### 5.5 Performance Reporting Module

| ID | Test Case | Input | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| TC-PR-01 | Semester report | semester=2024-S1 | 200, list ordered by KPI desc | Pass |
| TC-PR-02 | Lecturer history | lecturer_id=1 | 200, all records for lecturer | Pass |
| TC-PR-03 | Empty semester | semester=2099-S1 | 200, empty list | Pass |

### 5.6 Frontend UI Tests

| ID | Test Case | Action | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| TC-UI-01 | Login page loads | Open http://127.0.0.1:5000 | Login form displayed | Pass |
| TC-UI-02 | Show/hide password | Click eye icon | Password visible/hidden | Pass |
| TC-UI-03 | Remember email | Check remember me, login | Email saved on next visit | Pass |
| TC-UI-04 | Dashboard loads | Login as admin | Stats and table displayed | Pass |
| TC-UI-05 | Workload page loads | Click Workload in sidebar | Assignment form displayed | Pass |
| TC-UI-06 | Feedback page loads | Click Feedback in sidebar | Feedback form displayed | Pass |
| TC-UI-07 | Performance page loads | Click Performance in sidebar | Report table displayed | Pass |
| TC-UI-08 | Logout works | Click Logout | Redirected to login page | Pass |

### 5.7 Docker Deployment Tests

| ID | Test Case | Command | Expected Result | Status |
|----|-----------|---------|-----------------|--------|
| TC-DOC-01 | Docker build | docker build -t academiq . | Image built successfully | Pass |
| TC-DOC-02 | Docker compose up | docker compose up | Container starts on port 5000 | Pass |
| TC-DOC-03 | App accessible | Open http://127.0.0.1:5000 | Login page loads | Pass |
| TC-DOC-04 | Login in Docker | POST /auth/login | 200, user info returned | Pass |
| TC-DOC-05 | Data persists | Restart container | Database data still exists | Pass |

---

## 6. Entry & Exit Criteria

### Entry Criteria (before testing begins)
- Application installs without errors (`pip install -r requirements.txt`)
- Database initialises and seeds AUCA demo data correctly
- All source files committed to Git version control
- Docker Desktop is installed and running

### Exit Criteria (testing is complete when)
- All 35 test cases have been executed
- 0 critical or high severity defects remain open
- Automated test suite passes with 0 failures (`pytest`)
- Code coverage is at least 80% on service and repository layers
- Docker container runs and serves the application correctly

---

## 7. Test Schedule

| Week | Activity | Duration |
|------|----------|----------|
| Week 1 — Day 1-2 | Unit tests: WorkloadService, FeedbackService | 2 days |
| Week 1 — Day 3-4 | Integration tests: all API endpoints | 2 days |
| Week 1 — Day 5 | Frontend UI manual testing | 1 day |
| Week 2 — Day 1-2 | Bug fixes and regression testing | 2 days |
| Week 2 — Day 3 | Docker deployment smoke testing | 1 day |
| Week 2 — Day 4 | Test report preparation | 1 day |
| Week 2 — Day 5 | Final review and sign-off | 1 day |

---

## 8. Roles & Responsibilities

| Role | Person | Responsibility |
|------|--------|----------------|
| Developer | Development Team | Write and run unit & integration tests |
| QA Lead | QA Team | Review test cases, track and log defects |
| HoD (AUCA) | Dr. Jean Pierre Habimana | Validate business rule test cases |
| HR Admin | Marie Claire Uwimana | Validate KPI and performance report tests |
| DevOps | IT Department | Configure Docker and run deployment tests |

---

## 9. Defect Management

Defects are logged as GitHub Issues with the following severity labels:

| Label | Description | Resolution Time |
|-------|-------------|-----------------|
| bug:critical | System crash or data loss | Fix immediately |
| bug:high | Incorrect business logic or wrong KPI | Fix before release |
| bug:medium | Wrong HTTP response codes | Fix in next sprint |
| bug:low | Cosmetic or documentation issues | Fix when possible |

All **critical** and **high** defects must be resolved and retested
before the system is released to AUCA users.

---

## 10. How to Run the Automated Tests

### Run all tests
```cmd
cd C:\Users\user\Desktop\AcademiQ
venv\Scripts\activate.bat
pytest
```

### Run with detailed output
```cmd
pytest -v
```

### Run with coverage report
```cmd
pip install pytest-cov
pytest --cov=src --cov-report=term-missing
```

### Run a specific test file
```cmd
pytest tests/test_workload_service.py -v
pytest tests/test_feedback_service.py -v
pytest tests/test_auth_routes.py -v
pytest tests/test_routes.py -v
```

### Expected output (all passing)
```
tests/test_auth_routes.py::TestAuthEndpoints::test_valid_login_returns_200     PASSED
tests/test_auth_routes.py::TestAuthEndpoints::test_wrong_password_returns_401  PASSED
tests/test_auth_routes.py::TestAuthEndpoints::test_unknown_email_returns_401   PASSED
tests/test_auth_routes.py::TestAuthEndpoints::test_empty_body_returns_401      PASSED
tests/test_feedback_service.py::TestFeedbackService::test_valid_feedback_saved PASSED
tests/test_workload_service.py::TestWorkloadService::test_valid_assignment      PASSED
...
21 passed in X.XXs
```

---

## 11. Test Deliverables

| Deliverable | Location |
|-------------|----------|
| This Test Plan | `docs/phase4_test_plan.md` |
| Automated test suite | `tests/` directory |
| Unit tests | `tests/test_workload_service.py`, `tests/test_feedback_service.py` |
| Integration tests | `tests/test_auth_routes.py`, `tests/test_routes.py` |
| Test configuration | `pytest.ini` |
| Coverage report | Run `pytest --cov=src --cov-report=html` → `htmlcov/index.html` |
| Defect log | GitHub Issues |
