from typing import Callable
from domain.repositories.i_unit_of_work import IUnitOfWork
from sqlmodel import Session
from .user_repository import UserRepository


class UnitOfWork(IUnitOfWork):
    def __init__(self, session_factory: Callable[[], Session]) -> None:
        """Create a new unit of work instance.

        Args:
            session_factory: This function is used to create new session instances.
        """
        self._session_factory = session_factory

    def __enter__(self):
        """Enter the context manager."""
        self._session = self._session_factory()
        self.users = UserRepository(self._session)
        return super().__enter__()

    def __exit__(self, exc_type, exc_value, traceback):
        """Close the session properly."""
        if exc_type is not None:
            self.rollback()
        self._session.close()

    def commit(self) -> None:
        """Commit the session."""
        self._session.commit()

    def rollback(self) -> None:
        """Rollback the session."""
        self._session.rollback()
