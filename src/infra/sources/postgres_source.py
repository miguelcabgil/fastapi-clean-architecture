from typing import Callable
from sqlmodel import create_engine, Session
from infra.config.env_service import EnvService

env_service = EnvService()

class PostgresSource:
    def __init__(self, database_url: str, **kwargs):
        self.engine = create_engine(url=database_url, **kwargs)

    def create_session(self) -> Callable[[], Session]:
        return lambda: Session(
            bind=self.engine,
            autocommit=False,
            autoflush=False,
            expire_on_commit=False  # Keep object data after commit
        )

engine = PostgresSource(database_url=env_service.get_postgres_url())
session_factory = engine.create_session()
