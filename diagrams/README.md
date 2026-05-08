# AUCA Smart Academic Workload & Lecturer Performance Management System
# UML Diagrams

## Files

| File | Diagram |
|------|---------|
| `01_use_case_diagram.puml` | Use Case Diagram |
| `02_component_diagram.puml` | Component Diagram |
| `03_functional_diagram.puml` | Functional Diagram |
| `04_sequence_diagram.puml` | Sequence Diagram (4 scenarios) |
| `05_activity_diagram.puml` | Activity Diagram (3 workflows) |

---

## How to view (no install needed)

1. Open any `.puml` file with **Notepad**
2. Press `Ctrl+A` then `Ctrl+C`
3. Go to **https://www.plantuml.com/plantuml/uml/**
4. Paste → diagram appears → download PNG

---

## What each diagram covers

### Use Case — 17 use cases, 6 actors
- Admin, HoD, Lecturer, Student, HR Admin, System
- Workload assignment, policy enforcement, feedback, KPI, reports

### Component — 5 layers
- Presentation, Application (Flask), Service, Repository, Data
- Shows Repository Pattern implementation

### Functional — 7 modules
- Auth, Course Registry, Workload Engine, Feedback Portal,
  KPI Engine, Performance Reporting, Notifications

### Sequence — 4 scenarios
- SD1: HoD assigns workload (with policy check)
- SD2: Lecturer accepts assignment
- SD3: Student submits feedback + KPI recalculated
- SD4: Admin views performance report

### Activity — 3 swimlane workflows
- AD1: Workload assignment (HoD | System | Lecturer)
- AD2: Feedback & KPI computation (Student | System)
- AD3: Performance report viewing (Admin/HR | System)

---

## KPI Formula
- Feedback component = (avg_score / 5) x 60  [60% weight]
- Workload component = min(hours / 20, 1) x 40 [40% weight]
- KPI Score = feedback + workload (range: 0 to 100)
