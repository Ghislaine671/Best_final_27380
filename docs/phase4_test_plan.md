# SOFTWARE TEST PLAN
# AcademiQ — Smart Academic Workload & Lecturer Performance Management System
# Nexus University (NXU)
# Version: 1.0 | Date: 2024

---

## 1. Introduction

### 1.1 Purpose
This document defines the test strategy, scope, resources, schedule, and
deliverables for testing the AcademiQ system prototype.

### 1.2 Scope
All functional modules of the AcademiQ prototype are in scope:
- Authentication (login/logout)
- Workload Assignment Engine (including policy enforcement)
- Student Feedback Submission
- KPI / Performance Calculation
- Performance Reporting

Out of scope for this phase: UI/browser testing, load testing at scale.

---

## 2. Test Objectives

| Objective | Success Criterion |
|-----------|-------------------|
| Verify policy enforcement | Assignments exceeding max hours are rejected |
| Verify KPI formula | KPI computed correctly from feedback + workload data |
| Verify authentication | Invalid credentials return 401 |
| Verify data persistence | Saved records retrievable via repository |
| Verify input validation | Invalid scores/missing fields return 400 |

---

## 3. Test Types

| Type | Tool | Description |
|------|------|-------------|
| Unit Tests | pytest | Test individual service/repository methods in isolation |
| Integration Tests | pytest-flask | Test HTTP endpoints with a real in-memory DB |
| Regression Tests | pytest (CI) | Re-run full suite on every commit |
| Manual Smoke Test | curl / Postman | Verify running Docker container responds correctly |

---

## 4. Test Environment

| Component | Specification |
|-----------|---------------|
| OS | Windows 11 / Ubuntu 22.04 |
| Python | 3.12 |
| Database | SQLite (in-memory for tests) |
| Test Framework | pytest 8.x + pytest-flask |
| CI | GitHub Actions (on push to main/develop) |

---

## 5. Test Cases

### 5.1 Authentication

| ID | Test Case | Input | Expected Result |
|----|-----------|-------|-----------------|
| TC-AUTH-01 | Valid login | Correct email + password | 200, user info returned |
| TC-AUTH-02 | Invalid password | Wrong password | 401, error message |
| TC-AUTH-03 | Unknown email | Non-existent email | 401, error message |
| TC-AUTH-04 | Missing fields | Empty JSON body | 401, error message |

### 5.2 Workload Assignment

| ID | Test Case | Input | Expected Result |
|----|-----------|-------|-----------------|
| TC-WL-01 | Valid assignment | Hours within limit | 201, PENDING status |
| TC-WL-02 | Policy violation | Hours exceed max | 400, PolicyViolationError |
| TC-WL-03 | Approve assignment | PATCH status=approved | 200, APPROVED status |
| TC-WL-04 | Reject assignment | PATCH status=rejected | 200, REJECTED status |
| TC-WL-05 | Invalid lecturer | Non-existent lecturer_id | 400, error |
| TC-WL-06 | Missing fields | Incomplete JSON | 400, bad request |

### 5.3 Feedback Submission

| ID | Test Case | Input | Expected Result |
|----|-----------|-------|-----------------|
| TC-FB-01 | Valid feedback | score=4, valid ids | 201, feedback_id returned |
| TC-FB-02 | Score out of range | score=6 | 400, validation error |
| TC-FB-03 | Score = 0 | score=0 | 400, validation error |
| TC-FB-04 | Missing course_id | No course_id | 400, bad request |

### 5.4 KPI Calculation

| ID | Test Case | Scenario | Expected KPI |
|----|-----------|----------|--------------|
| TC-KPI-01 | Perfect score, full load | avg=5.0, hours=20 | 100.0 |
| TC-KPI-02 | Average score, half load | avg=2.5, hours=10 | 50.0 |
| TC-KPI-03 | No feedback | avg=0.0, hours=0 | 0.0 |
| TC-KPI-04 | Overloaded (capped) | avg=5.0, hours=25 | 100.0 (hours capped at 20) |

### 5.5 Performance Reporting

| ID | Test Case | Input | Expected Result |
|----|-----------|-------|-----------------|
| TC-PR-01 | Semester report | Valid semester | 200, list ordered by KPI desc |
| TC-PR-02 | Lecturer report | Valid lecturer_id | 200, all records for lecturer |
| TC-PR-03 | Empty semester | No records | 200, empty list |

---

## 6. Entry & Exit Criteria

**Entry Criteria:**
- Application builds without errors (`pip install -r requirements.txt`)
- Database initialises and seeds correctly
- All source files committed to version control

**Exit Criteria:**
- All test cases executed
- 0 critical/high defects open
- Code coverage ≥ 80% on service and repository layers

---

## 7. Test Schedule

| Phase | Activity | Duration |
|-------|----------|----------|
| Week 1 | Unit tests for services & repositories | 3 days |
| Week 1 | Integration tests for all endpoints | 2 days |
| Week 2 | Bug fixes and regression testing | 2 days |
| Week 2 | Manual smoke test on Docker container | 1 day |
| Week 2 | Test report preparation | 1 day |

---

## 8. Roles & Responsibilities

| Role | Responsibility |
|------|----------------|
| Developer | Write unit & integration tests |
| QA Lead | Review test cases, track defects |
| HoD (NXU) | Validate business rule test cases |
| DevOps | Configure CI pipeline for automated testing |

---

## 9. Defect Management

Defects are logged as GitHub Issues with labels:
- `bug:critical` — system crash or data loss
- `bug:high` — incorrect business logic
- `bug:medium` — wrong response codes
- `bug:low` — cosmetic/documentation issues

All `critical` and `high` defects must be resolved before release.

---

## 10. Test Deliverables

- This Test Plan document
- Automated test suite (`tests/` directory)
- pytest HTML report (`pytest --html=report.html`)
- Coverage report (`pytest --cov=src`)
- Defect log (GitHub Issues)
