from sqlmodel import SQLModel, Field
from sqlalchemy import DateTime, UUID as SQLAlchemyUUID
from domain.entities.base_entity import BaseEntity
from uuid import uuid4, UUID
from datetime import datetime


class BaseModel(BaseEntity, SQLModel):
    id: UUID | None = Field(default_factory=uuid4, primary_key=True, sa_type=SQLAlchemyUUID)

    created_at: datetime | None = Field(default_factory=datetime.now, nullable=False, sa_type=DateTime)
    updated_at: datetime | None = Field(default_factory=datetime.now, nullable=False, sa_type=DateTime)
    deleted_at: datetime | None = Field(default=None, sa_type=DateTime)
