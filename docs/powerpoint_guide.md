# POWERPOINT PRESENTATION GUIDE
# AcademiQ — Smart Academic Workload & Lecturer Performance Management System
# Case Study: Adventist University of Central Africa (AUCA)
# Total Slides: 20

==============================================================
SLIDE 1 — TITLE SLIDE
==============================================================
Title:      AcademiQ
Subtitle:   Smart Academic Workload & Lecturer Performance
            Management System
Case Study: Adventist University of Central Africa (AUCA)
            Kigali, Rwanda
Footer:     Best Programming Practices & Design Patterns
            Final Exam Project | 2024

Background color: Dark Blue (#1a237e)
Text color: White
Add AUCA logo if available

==============================================================
SLIDE 2 — TABLE OF CONTENTS
==============================================================
Title: Project Overview

Content (4 boxes with icons):
📋 PHASE 1 — System Analysis & Design
   • Case Study, Problems, UML Diagrams

💻 PHASE 2 — Software Prototype
   • Flask App, Repository Pattern, Best Practices

🐳 PHASE 3 — Docker & Version Control
   • Containerization, Git History

🧪 PHASE 4 — Software Test Plan
   • 35 Test Cases, 21 Automated Tests

==============================================================
SLIDE 3 — CASE STUDY DESCRIPTION
==============================================================
Title: Case Study — Adventist University of Central Africa (AUCA)

Left column:
🏫 About AUCA
• Private Christian university in Kigali, Rwanda
• Over 3,000 enrolled students
• Approximately 150 academic staff members
• Faculties: Business, Education, Theology, IT

Right column:
⚠️ Current Situation
• Workload allocated manually via spreadsheets
• No automated grade/KPI computation
• Performance reviews disconnected from teaching data
• No audit trail for workload decisions
• Duplicate data entry across departments

Bottom box (highlighted):
💡 Proposed Solution: AcademiQ
A web-based system that centralises course assignment,
workload calculation, student feedback collection, and
KPI-based performance scoring into a single platform.

==============================================================
SLIDE 4 — PROBLEMS FACED BY AUCA
==============================================================
Title: Problems Identified at AUCA

6 problem cards (2 rows x 3 columns):

Card 1 (Red): ❌ Manual Workload Allocation
Spreadsheets cause errors, overloads, and delays

Card 2 (Orange): ❌ No Policy Enforcement
No enforcement of max/min contact-hour policy
Risk: Labour law & accreditation violations

Card 3 (Red): ❌ Disconnected Performance Reviews
Appraisals not linked to teaching data
Result: Biased, incomplete reviews

Card 4 (Orange): ❌ Paper-Based Feedback
Student feedback collected on paper
Result: Lost data, no trend analysis

Card 5 (Red): ❌ No Single Source of Truth
Conflicting reports across HR, Registrar, Faculty

Card 6 (Orange): ❌ No Audit Trail
No record of workload assignment decisions
Result: Accountability gaps

==============================================================
SLIDE 5 — FUNCTIONAL DIAGRAM
==============================================================
Title: Functional Diagram — Internal Working of AcademiQ

[INSERT SCREENSHOT OF 03_functional_diagram.puml]
Generate from: https://www.plantuml.com/plantuml/uml/

Below diagram, add this text:
7 Core Modules:
1. Authentication & User Management
2. Course & Department Registry
3. Workload Assignment Engine (Policy-Enforced)
4. Student Feedback Portal
5. KPI & Performance Engine
6. Performance Reporting
7. Notification Service

==============================================================
SLIDE 6 — USE CASE DIAGRAM
==============================================================
Title: Use Case Diagram — AUCA AcademiQ System

[INSERT SCREENSHOT OF 01_use_case_diagram.puml]
Generate from: https://www.plantuml.com/plantuml/uml/

Key points to add below:
• 6 Actors: Admin, HoD, Lecturer, Student, HR Admin, System
• 20 Use Cases covering all system features
• Login (UC01) is REQUIRED for all use cases — <<include>>
• Policy enforcement automatically triggered on workload assignment

==============================================================
SLIDE 7 — CLASS DIAGRAM
==============================================================
Title: Class Diagram — Object-Oriented Design

[INSERT SCREENSHOT OF CLASS DIAGRAM FROM phase1_analysis.md]
Copy the PlantUML class diagram code and generate at:
https://www.plantuml.com/plantuml/uml/

Key classes to highlight:
• User (id, name, email, role, password_hash)
• Lecturer (staff_id, specialisations, max_hours)
• Course (code, title, credit_hours, semester)
• WorkloadAssignment (contact_hours, status, assigned_by)
• Feedback (score, comment, submitted_at)
• PerformanceRecord (avg_feedback_score, kpi_score)
• Department (name, faculty)

Enums:
• Role: ADMIN, HOD, LECTURER, STUDENT, HR
• AssignmentStatus: PENDING, APPROVED, REJECTED

==============================================================
SLIDE 8 — ACTIVITY DIAGRAM
==============================================================
Title: Activity Diagram — Workload Assignment Workflow

[INSERT SCREENSHOT OF 05a_activity_workload.puml]
Generate from: https://www.plantuml.com/plantuml/uml/

3 Swimlanes:
• Head of Department — initiates assignment
• System — validates policy, saves, notifies
• Lecturer — accepts or rejects

Key decision points:
• Lecturer found?
• Hours within 20-hour limit?
• Lecturer accepts assignment?

==============================================================
SLIDE 9 — SEQUENCE DIAGRAM
==============================================================
Title: Sequence Diagram — Student Submits Feedback & KPI Updated

[INSERT SCREENSHOT OF 04_sequence_diagram.puml — SD3 section]
Generate from: https://www.plantuml.com/plantuml/uml/

Flow shown:
Student → Feedback Page → Feedback Blueprint
→ FeedbackService → FeedbackRepository → Database
→ KPI recalculation → PerformanceRepository → Database
→ Response back to Student

==============================================================
SLIDE 10 — COMPONENT DIAGRAM
==============================================================
Title: Component Diagram — System Architecture

[INSERT SCREENSHOT OF 02_component_diagram.puml]
Generate from: https://www.plantuml.com/plantuml/uml/

5 Layers to highlight:
1. Presentation Layer (Browser — HTML/CSS/JS)
2. Application Layer (Flask Blueprints)
3. Service Layer (Business Logic)
4. Repository Layer (Data Access — Repository Pattern)
5. Data Layer (SQLite/PostgreSQL)

==============================================================
SLIDE 11 — PROTOTYPE SCREENSHOTS (LOGIN & DASHBOARD)
==============================================================
Title: Phase 2 — Software Prototype (AcademiQ)

[INSERT SCREENSHOT OF LOGIN PAGE]
http://127.0.0.1:5000

Features shown:
✅ AUCA branded login page
✅ Email and password fields
✅ Show/Hide password toggle (👁️)
✅ Remember my email checkbox
✅ Input validation messages

[INSERT SCREENSHOT OF DASHBOARD PAGE]
http://127.0.0.1:5000/dashboard

Features shown:
✅ Sidebar navigation
✅ 4 KPI stat cards
✅ Performance table with progress bars
✅ KPI formula explanation

==============================================================
SLIDE 12 — PROTOTYPE SCREENSHOTS (WORKLOAD & FEEDBACK)
==============================================================
Title: Phase 2 — Workload & Feedback Pages

[INSERT SCREENSHOT OF WORKLOAD PAGE]
http://127.0.0.1:5000/workload-page

Features shown:
✅ Assign course form
✅ Policy enforcement (max 20 hours)
✅ Update assignment status
✅ View lecturer workload table

[INSERT SCREENSHOT OF FEEDBACK PAGE]
http://127.0.0.1:5000/feedback-page

Features shown:
✅ Star rating selector (1-5)
✅ Comment field
✅ KPI formula info panel
✅ KPI grade scale table

==============================================================
SLIDE 13 — PROTOTYPE SCREENSHOTS (PERFORMANCE)
==============================================================
Title: Phase 2 — Performance Reports Page

[INSERT SCREENSHOT OF PERFORMANCE PAGE]
http://127.0.0.1:5000/performance-page

Features shown:
✅ Semester report with ranked table
✅ KPI progress bars with color coding
✅ Performance grades (Excellent/Good/Average)
✅ Lecturer KPI history across semesters

==============================================================
SLIDE 14 — DESIGN PATTERN (REPOSITORY PATTERN)
==============================================================
Title: Design Pattern Used — Repository Pattern

Definition box:
The Repository Pattern separates data-access logic from
business logic. Services depend on repository abstractions,
not on SQLAlchemy directly.

Architecture diagram (draw as boxes with arrows):

[Routes/Controllers]
        ↓ calls
[Services — Business Logic]
        ↓ calls
[Repositories — Data Access]  ← REPOSITORY PATTERN
        ↓ calls
[SQLAlchemy Models]
        ↓
[SQLite Database]

Benefits used in AcademiQ:
✅ Testability — repositories can be mocked in tests
✅ Maintainability — switching DB only changes repositories
✅ Single Responsibility — each repository manages one entity
✅ Clean separation — services never call SQLAlchemy directly

Repository classes:
• BaseRepository<T> — generic CRUD (get, save, delete)
• UserRepository — get_by_email()
• WorkloadRepository — get_by_lecturer_semester()
• FeedbackRepository — get_avg_score()
• PerformanceRepository — get_all_for_semester()

==============================================================
SLIDE 15 — BEST PRACTICES (GOOGLE PYTHON STYLE GUIDE)
==============================================================
Title: Phase 2 — Programming Best Practices

Reference: Google Python Style Guide
https://google.github.io/styleguide/pyguide.html

4 practice boxes:

Box 1: Meaningful Names
• snake_case for functions: assign_course(), compute_gpa()
• PascalCase for classes: WorkloadService, FeedbackRepository
• Descriptive names: get_by_lecturer_semester()

Box 2: Proper Formatting
• Max line length: 80 characters
• Consistent 4-space indentation
• Blank lines between functions

Box 3: Single Responsibility
• Models — only data structure
• Repositories — only database queries
• Services — only business logic
• Routes — only HTTP handling

Box 4: Docstrings & Comments
• Every public method has docstring
• Args and Returns documented
• Important logic explained
• No over-commenting obvious code

==============================================================
SLIDE 16 — DOCKER (PHASE 3)
==============================================================
Title: Phase 3 — Dockerizing AcademiQ

Left side — What is Docker?
Docker packages the application and ALL its dependencies
into a single portable container that runs consistently
on any machine.

Right side — Dockerfile structure:
┌─────────────────────────────┐
│  FROM python:3.12-slim      │
│  WORKDIR /app               │
│  COPY requirements.txt .    │
│  RUN pip install -r ...     │
│  COPY . .                   │
│  EXPOSE 5000                │
│  CMD ["gunicorn", ...]      │
└─────────────────────────────┘

Commands to run:
# Build the image
docker build -t academiq:latest .

# Run with Docker Compose
docker compose up

# Stop
docker compose down

Bottom: docker-compose.yml highlights
• Port mapping: 5000:5000
• Named volume for database persistence
• Environment variables for configuration
• restart: unless-stopped

==============================================================
SLIDE 17 — VERSION CONTROL (GIT)
==============================================================
Title: Phase 3 — Version Control System (Git)

Left side — What is Git?
Git tracks and manages all changes to the source code,
allowing collaboration, revision history, and the ability
to revert to any previous state.

Right side — Git Configuration:
git config --global user.name "Your Name"
git config --global user.email "you@auca.ac.rw"
git init
git add .
git commit -m "message"

[INSERT SCREENSHOT OF git log --oneline OUTPUT]
Shows all 15 commits

Branching Strategy (Git Flow):
• main — production-ready code
• develop — integration branch
• feature/* — new features
• hotfix/* — urgent fixes

What Git captures:
✅ Python source code (src/)
✅ Tests (tests/)
✅ Dockerfile & docker-compose
✅ Requirements & configuration
✅ Documentation & diagrams
❌ .env secrets (in .gitignore)
❌ Database files (in .gitignore)

==============================================================
SLIDE 18 — TEST PLAN OVERVIEW (PHASE 4)
==============================================================
Title: Phase 4 — Software Test Plan

Test Objectives (left):
1. Verify authentication security
2. Verify role-based access control
3. Verify policy enforcement (max 20 hours)
4. Verify KPI formula accuracy
5. Verify input validation
6. Verify data persistence
7. Verify UI functionality
8. Verify Docker deployment

Test Types (right):
• Unit Tests — pytest (individual functions)
• Integration Tests — pytest-flask (API endpoints)
• Manual UI Tests — Browser testing
• Manual API Tests — curl / Postman
• Smoke Tests — Docker deployment
• Regression Tests — after every code change

Test Environment:
• OS: Windows 10/11
• Python: 3.12
• Framework: Flask 3.0.3
• Test DB: SQLite in-memory
• Tool: pytest 8.2.2

==============================================================
SLIDE 19 — TEST CASES & RESULTS (PHASE 4)
==============================================================
Title: Phase 4 — Test Cases & Automated Test Results

Test Cases Summary (table):
Module          | Cases | Status
----------------|-------|-------
Authentication  |   7   |  ✅ Pass
Workload        |   7   |  ✅ Pass
Feedback        |   6   |  ✅ Pass
KPI Computation |   5   |  ✅ Pass
Performance     |   3   |  ✅ Pass
Frontend UI     |   8   |  ✅ Pass (manual)
Docker          |   5   |  ✅ Pass (manual)
TOTAL           |  35   |  ✅ All Pass

[INSERT SCREENSHOT OF pytest OUTPUT]
Shows: 21 passed in 3.78s

Defect Management:
• bug:critical — fix immediately
• bug:high — fix before release
• bug:medium — fix in next sprint
• bug:low — fix when possible

==============================================================
SLIDE 20 — CONCLUSION
==============================================================
Title: Conclusion

AcademiQ successfully addresses all problems identified
at Adventist University of Central Africa (AUCA):

✅ Automated workload assignment with policy enforcement
✅ Real-time KPI computation from student feedback
✅ Role-based access for Admin, HoD, Lecturer, Student, HR
✅ Professional web interface with sidebar navigation
✅ Repository Pattern for clean, maintainable code
✅ Dockerized for consistent deployment anywhere
✅ Git version control with 15 meaningful commits
✅ 35 test cases — 21 automated tests all passing

Technology Stack:
• Backend:  Python 3.12 + Flask 3.0.3
• Database: SQLite (SQLAlchemy ORM)
• Frontend: HTML5 + CSS3 + JavaScript
• Pattern:  Repository Pattern
• Testing:  pytest + pytest-flask
• Docker:   Docker + Docker Compose
• VCS:      Git

Thank You!
Questions?
