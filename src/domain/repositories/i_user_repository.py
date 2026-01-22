from abc import abstractmethod
from typing import List, Optional, Tuple
from uuid import UUID

from domain.entities.user_entity import UserEntity
from .i_base_repository import IBaseRepository


class IUserRepository(IBaseRepository):
    @abstractmethod
    def get_all(self) -> List[UserEntity]:
        raise NotImplementedError()

    @abstractmethod
    def get_by_id(self, id: UUID) -> Optional[UserEntity]:
        raise NotImplementedError()

    @abstractmethod
    def create(self, payload: UserEntity) -> UserEntity:
        raise NotImplementedError()

    @abstractmethod
    def update(self, id: UUID, payload: UserEntity) -> None:
        raise NotImplementedError()
    
    @abstractmethod
    def get_paginated(self, page: int, page_size: int) -> Tuple[List[UserEntity], int]:
        raise NotImplementedError()
    
    @abstractmethod
    def count(self) -> int:
        raise NotImplementedError()