"""
AcademiQ — Smart Academic Workload & Lecturer Performance Management System
Case Study: Nexus University (NXU)

Design Pattern: Repository Pattern
  - Separates data-access logic from business logic.
  - Each domain entity has a dedicated Repository class.
  - Services depend on repository abstractions, not on SQLAlchemy directly.

Google Python Style Guide compliance:
  - snake_case for functions/variables, PascalCase for classes.
  - Docstrings on all public functions and classes.
  - Type hints throughout.
  - Max line length: 80 characters.
"""

from src.app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=False)
