from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, status
from api.dependencies.user_dependency import UserCaseDependency
from api.dtos.base_dto import PaginationReqDTO, PaginationResDTO
from api.dtos.user_dto import (
    CreateUserReqDTO,
    CreateUserResDTO,
    GetUserByIdResDTO,
    ListUserResDTO,
    UpdateUserReqDTO
)
from infra.sources.auth_service import auth_service

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(auth_service.client.require_auth())]
)

@router.get("/", response_model=PaginationResDTO[GetUserByIdResDTO])
def get_users_paginated(
    user_case: UserCaseDependency,
    pagination: Annotated[PaginationReqDTO, Depends()]
):
    """
    Get users with pagination.
    Example: GET /users?page=1&page_size=10
    """
    users, total = user_case.get_users_paginated(page=pagination.page, page_size=pagination.page_size)
    
    return PaginationResDTO[GetUserByIdResDTO](
        data=users,
        page=pagination.page,
        page_size=pagination.page_size,
        total_items=total
    )

@router.get("/list", response_model=ListUserResDTO)
def list_users(
    user_case: UserCaseDependency
):
    users = user_case.list_users()
    return ListUserResDTO(root=users)

@router.get("/{id}", response_model=GetUserByIdResDTO)
def get_user_by_id(
    id: UUID,
    user_case: UserCaseDependency
):
    return user_case.get_user_by_id(id)

@router.post("/", response_model=CreateUserResDTO)
def create_user(
    payload: CreateUserReqDTO,
    user_case: UserCaseDependency
):
    return user_case.create_user(payload)

@router.patch("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def update_user(
    id: UUID,
    payload: UpdateUserReqDTO,
    user_case: UserCaseDependency
) -> None:
    user_case.update_user(id, payload)