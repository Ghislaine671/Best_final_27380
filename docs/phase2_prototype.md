# PHASE 2 — Software Development Prototype

## System: AcademiQ — Smart Academic Workload & Lecturer Performance Management
## Case Study: Nexus University (NXU)
## Language: Python 3.12 | Framework: Flask 3.x
## Coding Standard: Google Python Style Guide (https://google.github.io/styleguide/pyguide.html)

---

## Design Pattern: Repository Pattern

### Why Repository Pattern?

The Repository Pattern (Fowler, 2002 — Patterns of Enterprise Application
Architecture) was selected because:

1. **Separation of concerns** — Business logic (Services) is completely
   decoupled from data-access code (Repositories). Services never call
   `db.session` directly.

2. **Testability** — Repositories can be mocked in unit tests, allowing
   service logic to be tested without a real database.

3. **Maintainability** — Switching from SQLite to PostgreSQL only requires
   changes in the repository layer, not in services or routes.

4. **Single Responsibility** — Each repository class manages exactly one
   domain entity.

### How It Is Applied in AcademiQ

```
┌─────────────────────────────────────────────────────┐
│                   HTTP Request                       │
└──────────────────────┬──────────────────────────────┘
                       │
              ┌────────▼────────┐
              │   Route/        │  ← Controller (Blueprint)
              │   Controller    │    Handles HTTP, delegates to Service
              └────────┬────────┘
                       │ calls
              ┌────────▼────────┐
              │    Service      │  ← Business Logic
              │  (WorkloadSvc,  │    Enforces policy rules, computes KPI
              │  FeedbackSvc)   │    Depends on Repository interfaces
              └────────┬────────┘
                       │ calls
              ┌────────▼────────┐
              │   Repository    │  ← Data Access (Repository Pattern)
              │ (BaseRepository │    All SQLAlchemy queries live here
              │  + subclasses)  │
              └────────┬────────┘
                       │
              ┌────────▼────────┐
              │   SQLAlchemy    │  ← ORM / Database
              │   Models + DB   │
              └─────────────────┘
```

### Key Repository Classes

| Repository | Entity | Notable Methods |
|------------|--------|-----------------|
| BaseRepository[T] | Generic | get_by_id, get_all, save, delete |
| UserRepository | User | get_by_email |
| LecturerRepository | Lecturer | get_by_user_id, get_by_department |
| CourseRepository | Course | get_by_semester, get_unassigned |
| WorkloadRepository | WorkloadAssignment | get_by_lecturer_semester, get_pending |
| FeedbackRepository | Feedback | get_avg_score |
| PerformanceRepository | PerformanceRecord | get_by_lecturer_semester, get_all_for_semester |

---

## Google Python Style Guide Compliance

| Rule | Applied In |
|------|-----------|
| snake_case for functions/variables | All service and repository methods |
| PascalCase for classes | All model and service classes |
| Docstrings on all public functions | Every public method has Args/Returns |
| Type hints on all function signatures | All methods annotated |
| Max line length 80 chars | Enforced throughout |
| No wildcard imports (`from x import *`) | All imports are explicit |
| Enum for constants | Role, AssignmentStatus enums |
| Single-file modules with clear responsibility | One class per concern |

---

## Prototype Architecture Summary

```
AcademiQ/
├── run.py                    ← Entry point
├── requirements.txt          ← Dependencies
├── .env.example              ← Environment template
├── Dockerfile                ← Container definition
├── docker-compose.yml        ← Service orchestration
├── pytest.ini                ← Test configuration
│
├── src/
│   ├── app.py                ← Application factory (create_app)
│   ├── extensions.py         ← db, login_manager singletons
│   │
│   ├── models/               ← SQLAlchemy ORM models
│   │   ├── user.py           ← User, Role enum
│   │   ├── department.py     ← Department
│   │   ├── lecturer.py       ← Lecturer
│   │   ├── course.py         ← Course
│   │   ├── workload.py       ← WorkloadAssignment, AssignmentStatus
│   │   └── performance.py    ← Feedback, PerformanceRecord
│   │
│   ├── repositories/         ← Repository Pattern implementation
│   │   ├── base_repository.py← Generic BaseRepository[T]
│   │   └── repositories.py   ← Domain-specific repositories
│   │
│   ├── services/             ← Business logic layer
│   │   ├── workload_service.py ← Policy enforcement
│   │   └── feedback_service.py ← KPI calculation
│   │
│   └── routes/               ← Flask Blueprints (Controllers)
│       ├── auth.py           ← /auth/login, /auth/logout
│       ├── workload.py       ← /workload/assign, /workload/...
│       ├── feedback.py       ← /feedback/submit
│       └── performance.py    ← /performance/semester/<s>
│
├── tests/
│   ├── conftest.py           ← Fixtures (in-memory DB, seed data)
│   ├── test_workload_service.py
│   ├── test_feedback_service.py
│   ├── test_auth_routes.py
│   └── test_routes.py
│
└── docs/
    ├── phase1_analysis.md
    ├── phase2_prototype.md   ← This file
    ├── phase3_docker_vcs.md
    └── phase4_test_plan.md
```

---

## Running the Prototype

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
copy .env.example .env

# 4. Run development server
python run.py

# 5. Test the API
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"admin@nxu.edu\",\"password\":\"admin123\"}"

# 6. Run tests
pytest

# 7. Run with coverage
pytest --cov=src --cov-report=term-missing
```
