from typing import List, Tuple
from uuid import UUID
from domain.entities.user_entity import UserEntity
from domain.exceptions.http_exceptions import not_found_exception
from domain.repositories.i_unit_of_work import IUnitOfWork

class UserCase:
    def __init__(self, uow: IUnitOfWork):
        self.uow = uow

    def create_user(self, payload: UserEntity) -> UserEntity:
        with self.uow as uow:
            user = uow.users.create(payload)
            uow.commit()
            return user

    def get_user_by_id(self, id: UUID) -> UserEntity:
        with self.uow as uow:
            user = uow.users.get_by_id(id)
            if not user:
                raise not_found_exception(f"User with id {id} not found")
            return user

    def update_user(self, id: UUID, payload: UserEntity) -> None:
        with self.uow as uow:
            user = uow.users.get_by_id(id)
            if not user:
                raise not_found_exception(f"User with id {id} not found")
            uow.users.update(id=id, payload=payload)
            uow.commit()

    def list_users(self) -> List[UserEntity]:
        with self.uow as uow:
            users = uow.users.get_all()
            return users
    
    def get_users_paginated(self, page: int, page_size: int) -> Tuple[List[UserEntity], int]:
        with self.uow as uow:
            users, total = uow.users.get_paginated(page=page, page_size=page_size)
            return users, total