from uuid import UUID
from domain.exceptions.http_exceptions import not_found_exception
from domain.repositories.i_base_repository import IBaseRepository
from sqlmodel import Session, select, func
from typing import List, Optional, Tuple, TypeVar


T = TypeVar("T")

class BaseSQLRepository(IBaseRepository):
    def __init__(self, session: Session):
        self._session = session

    def get_all(self) -> List[T]:
        query = select(self.model)
        return self._session.exec(query).all()

    def get_by_id(self, id: UUID) -> Optional[T]:
        query = select(self.model).where(self.model.id == id)
        return self._session.exec(query).first()

    def create(self, payload: T) -> T:
        model = self.model(**payload.model_dump())
        self._session.add(model)
        return model

    def update(self, id: UUID, payload: T) -> None:
        model = self._session.get(self.model, id)
        if not model:
            raise not_found_exception(f"Record with id {id} not found")
        
        # Get the update data from payload (excluding unset fields)
        update_data = payload.model_dump(exclude_unset=True)
        
        # Update each field on the model object
        for field, value in update_data.items():
            setattr(model, field, value)
        
        self._session.add(model)

    def remove(self, id: UUID) -> None:
        model = self._session.get(self.model, id)
        if not model:
            raise not_found_exception(f"Record with id {id} not found")
        self._session.delete(model)
    
    def get_paginated(self, page: int, page_size: int) -> Tuple[List[T], int]:
        offset = page * page_size
        # Query for items with pagination
        query = select(self.model).offset(offset).limit(page_size)
        items = self._session.exec(query).all()
        
        # Query for total count
        total = self.count()
        
        return items, total
    
    def count(self) -> int:
        """Get total count of records."""
        query = select(func.count()).select_from(self.model)
        return self._session.exec(query).one()