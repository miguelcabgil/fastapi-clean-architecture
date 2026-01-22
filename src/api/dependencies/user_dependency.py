from typing import Annotated
from fastapi import Depends
from application.use_cases.user_case import UserCase
from domain.repositories.i_unit_of_work import IUnitOfWork
from infra.repositories.unit_of_work import UnitOfWork
from infra.sources.postgres_source import session_factory


def get_unit_of_work() -> IUnitOfWork:
    return UnitOfWork(session_factory)

def user_case(
    uow: Annotated[IUnitOfWork, Depends(get_unit_of_work)]
) -> UserCase:
    return UserCase(uow)


UserCaseDependency = Annotated[UserCase, Depends(user_case)]