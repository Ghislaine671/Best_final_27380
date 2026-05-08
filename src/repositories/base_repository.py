"""
Repository Pattern — Base & Domain Repositories
================================================
Design Pattern: Repository Pattern
  The Repository Pattern abstracts the data layer, providing a clean API
  for data access. Business logic (Services) depends only on repository
  interfaces, not on SQLAlchemy sessions directly. This makes the code
  testable (repositories can be mocked) and keeps models free of query
  logic.

  Reference: Fowler, M. (2002). Patterns of Enterprise Application
  Architecture. Addison-Wesley. Chapter 10: Repository.
"""

from typing import Generic, TypeVar, Type
from ..extensions import db

T = TypeVar("T", bound=db.Model)


class BaseRepository(Generic[T]):
    """Generic CRUD repository for any SQLAlchemy model.

    Args:
        model: The SQLAlchemy model class this repository manages.
    """

    def __init__(self, model: Type[T]) -> None:
        self._model = model

    def get_by_id(self, entity_id: int) -> T | None:
        """Fetch a single entity by primary key."""
        return db.session.get(self._model, entity_id)

    def get_all(self) -> list[T]:
        """Return all rows for this model."""
        return self._model.query.all()

    def save(self, entity: T) -> T:
        """Persist a new or updated entity.

        Args:
            entity: Model instance to save.

        Returns:
            The saved entity with populated id.
        """
        db.session.add(entity)
        db.session.commit()
        return entity

    def delete(self, entity: T) -> None:
        """Remove an entity from the database."""
        db.session.delete(entity)
        db.session.commit()
