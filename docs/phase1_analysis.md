# PHASE 1 — System Analysis & Design
## Topic: Smart Academic Workload & Lecturer Performance Management System
## Case Study: Adventist University of Central Africa (AUCA)

---

## i. General Description & Analysis

Adventist University of Central Africa (AUCA) is a private Christian university
located in Kigali, Rwanda. It offers undergraduate and postgraduate programmes
across faculties including Business, Education, Theology, and Information
Technology. AUCA has over 3,000 enrolled students and approximately 150
academic staff members.

Currently, academic workload allocation is handled manually by Heads of
Department using spreadsheets and paper forms. Lecturer performance appraisals
are conducted separately by the HR department with no link to actual teaching
data, student feedback, or contact hours. This creates inconsistencies,
overloads, and accountability gaps across the institution.

**Key Stakeholders:**
- Vice Chancellor / Academic Board
- Deans & Heads of Department (HoDs)
- Lecturers
- Students
- HR Department
- Registrar's Office

**Current Pain Points:**
- Workload over/under-assignment is discovered only after semester starts
- No real-time visibility into lecturer availability or specialisation
- Performance reviews are subjective and disconnected from teaching metrics
- No audit trail for workload decisions
- Duplicate data entry across HR, Registrar, and Faculty systems

**Proposed Solution — AcademiQ (AUCA):**
A web-based system that centralises course assignment, workload calculation,
student feedback collection, and KPI-based performance scoring into a single
platform, enforcing AUCA policy rules automatically.

---

## ii. Functional Diagram (Internal Working)

```
┌─────────────────────────────────────────────────────────────────┐
│                        AcademiQ Platform                        │
│                                                                 │
│  ┌──────────┐   assigns    ┌──────────────┐  calculates  ┌────┐ │
│  │   HoD    │─────────────▶│  Workload    │─────────────▶│KPI │ │
│  └──────────┘              │  Engine      │              └────┘ │
│                            └──────┬───────┘                     │
│  ┌──────────┐   submits           │ notifies                    │
│  │ Lecturer │◀────────────────────┘                             │
│  └────┬─────┘                                                   │
│       │ teaches                                                 │
│  ┌────▼─────┐   rates    ┌──────────────┐  feeds   ┌─────────┐ │
│  │ Students │───────────▶│   Feedback   │─────────▶│ Reports │ │
│  └──────────┘            │   Module     │          └─────────┘ │
│                          └──────────────┘                       │
│  ┌──────────┐   reviews                                         │
│  │   HR /   │◀──────────────────────────────────────────────── │
│  │  Admin   │                                                   │
│  └──────────┘                                                   │
└─────────────────────────────────────────────────────────────────┘
```

**Core Modules:**
1. User & Role Management
2. Course & Curriculum Registry
3. Workload Assignment Engine (policy-enforced)
4. Lecturer Performance Tracker
5. Student Feedback Portal
6. Reporting & Analytics Dashboard

---

## iii. Problems Faced by AUCA

| # | Problem | Impact |
|---|---------|--------|
| 1 | Manual workload allocation via spreadsheets | Errors, overloads, delays |
| 2 | No enforcement of max/min contact-hour policy | Labour law & accreditation risk |
| 3 | Performance appraisals not linked to teaching data | Biased, incomplete reviews |
| 4 | Student feedback collected on paper | Lost data, no trend analysis |
| 5 | No single source of truth for academic records | Conflicting reports across offices |
| 6 | No audit trail for assignment decisions | Accountability gaps |

---

## iv. OO System Analysis & Design

### 1. Use Case Diagram (PlantUML)

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Head of Department" as HoD
actor "Lecturer" as Lec
actor "Student" as Stu
actor "HR Admin" as HR
actor "System" as Sys

rectangle AcademiQ {
  usecase "Manage Courses" as UC1
  usecase "Assign Workload" as UC2
  usecase "View My Workload" as UC3
  usecase "Submit Feedback" as UC4
  usecase "View Performance Report" as UC5
  usecase "Generate Analytics" as UC6
  usecase "Manage Users & Roles" as UC7
  usecase "Enforce Policy Rules" as UC8
  usecase "Send Notifications" as UC9
}

HoD --> UC1
HoD --> UC2
HoD --> UC6
Lec --> UC3
Lec --> UC5
Stu --> UC4
HR  --> UC5
HR  --> UC7
HR  --> UC6
Sys --> UC8
Sys --> UC9

UC2 ..> UC8 : <<include>>
UC2 ..> UC9 : <<include>>
UC5 ..> UC4 : <<extend>>
@enduml
```

---

### 2. Class Diagram (PlantUML)

```plantuml
@startuml
class User {
  +id: int
  +name: str
  +email: str
  +role: Role
  +password_hash: str
  +authenticate(): bool
}

class Lecturer {
  +staff_id: str
  +department: Department
  +specialisations: List[str]
  +max_hours: int
  +get_current_load(): int
}

class Course {
  +code: str
  +title: str
  +credit_hours: int
  +semester: str
  +department: Department
}

class WorkloadAssignment {
  +id: int
  +lecturer: Lecturer
  +course: Course
  +contact_hours: int
  +semester: str
  +assigned_by: User
  +assigned_at: datetime
  +status: AssignmentStatus
  +validate_policy(): bool
}

class PerformanceRecord {
  +id: int
  +lecturer: Lecturer
  +semester: str
  +avg_feedback_score: float
  +courses_taught: int
  +total_hours: int
  +kpi_score: float
  +compute_kpi(): float
}

class Feedback {
  +id: int
  +student_id: int
  +course: Course
  +lecturer: Lecturer
  +score: int
  +comment: str
  +submitted_at: datetime
}

class Department {
  +id: int
  +name: str
  +faculty: str
  +hod: Lecturer
}

enum Role {
  ADMIN
  HOD
  LECTURER
  STUDENT
  HR
}

enum AssignmentStatus {
  PENDING
  APPROVED
  REJECTED
}

User "1" -- "1" Lecturer : is-a
Lecturer "1" -- "*" WorkloadAssignment
Course "1" -- "*" WorkloadAssignment
Lecturer "1" -- "*" PerformanceRecord
Course "1" -- "*" Feedback
Lecturer "1" -- "*" Feedback
Department "1" -- "*" Lecturer
Department "1" -- "*" Course
@enduml
```

---

### 3. Activity Diagram — Workload Assignment (PlantUML)

```plantuml
@startuml
start
:HoD selects Lecturer & Course;
:System checks lecturer availability;
if (Lecturer available?) then (yes)
  :System checks policy\n(max contact hours);
  if (Within policy limits?) then (yes)
    :Create WorkloadAssignment (PENDING);
    :Notify Lecturer via email;
    :Lecturer reviews assignment;
    if (Lecturer accepts?) then (yes)
      :Status → APPROVED;
      :Update workload totals;
    else (no)
      :Status → REJECTED;
      :Notify HoD;
    endif
  else (no)
    :Show policy violation warning;
    :Prompt HoD to adjust;
  endif
else (no)
  :Show conflict/overload error;
endif
stop
@enduml
```

---

### 4. Sequence Diagram — Submit & Process Feedback (PlantUML)

```plantuml
@startuml
actor Student
participant "FeedbackController" as FC
participant "FeedbackService" as FS
participant "FeedbackRepository" as FR
participant "PerformanceService" as PS
database "Database" as DB

Student -> FC: POST /feedback {course_id, score, comment}
FC -> FS: submit_feedback(data)
FS -> FR: save(feedback)
FR -> DB: INSERT feedback
DB --> FR: feedback_id
FR --> FS: Feedback object
FS -> PS: recalculate_kpi(lecturer_id, semester)
PS -> FR: get_avg_score(lecturer_id, semester)
FR -> DB: SELECT AVG(score)
DB --> FR: avg_score
FR --> PS: avg_score
PS -> DB: UPDATE performance_records SET kpi_score
DB --> PS: OK
PS --> FS: updated KPI
FS --> FC: success response
FC --> Student: 201 Created
@enduml
```

---

### 5. Component Diagram (PlantUML)

```plantuml
@startuml
package "AcademiQ Web Application" {
  [Auth Module]
  [Workload Module]
  [Feedback Module]
  [Performance Module]
  [Reporting Module]
  [Notification Module]
}

package "Data Layer" {
  [Repository Layer]
  database "SQLite / PostgreSQL" as DB
}

package "External" {
  [Email Service (SMTP)]
  [Browser Client]
}

[Browser Client] --> [Auth Module]
[Browser Client] --> [Workload Module]
[Browser Client] --> [Feedback Module]
[Browser Client] --> [Reporting Module]

[Workload Module] --> [Notification Module]
[Feedback Module] --> [Performance Module]
[Performance Module] --> [Reporting Module]

[Auth Module] --> [Repository Layer]
[Workload Module] --> [Repository Layer]
[Feedback Module] --> [Repository Layer]
[Performance Module] --> [Repository Layer]

[Repository Layer] --> DB
[Notification Module] --> [Email Service (SMTP)]
@enduml
```
