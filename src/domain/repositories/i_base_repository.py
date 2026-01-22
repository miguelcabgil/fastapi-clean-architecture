from abc import ABC
from typing import List, Optional, Tuple, TypeVar
from uuid import UUID


T = TypeVar("T")

class IBaseRepository(ABC):
    def get_all(self) -> List[T]:
        raise NotImplementedError()

    def get_by_id(self, id: UUID) -> Optional[T]:
        raise NotImplementedError()

    def create(self, payload: T) -> T:
        raise NotImplementedError()

    def update(self, id: UUID, payload: T) -> None:
        raise NotImplementedError()

    def remove(self, id: UUID) -> None:
        raise NotImplementedError()
    
    def get_paginated(self, page: int, page_size: int) -> Tuple[List[T], int]:
        raise NotImplementedError()
    
    def count(self) -> int:
        raise NotImplementedError()