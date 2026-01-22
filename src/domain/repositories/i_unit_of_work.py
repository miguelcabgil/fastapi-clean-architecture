from abc import ABC, abstractmethod

from domain.repositories.i_user_repository import IUserRepository


class IUnitOfWork(ABC):
    users: IUserRepository

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.rollback()

    @abstractmethod
    def commit(self) -> None:
        raise NotImplementedError()

    @abstractmethod
    def rollback(self) -> None:
        raise NotImplementedError()