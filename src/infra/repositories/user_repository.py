from sqlmodel import Session
from infra.models.user_model import UserModel
from infra.repositories.base_sql_repository import BaseSQLRepository


class UserRepository(BaseSQLRepository):
    def __init__(self, session: Session):
        self._session = session
        self.model = UserModel

        super().__init__(session)
