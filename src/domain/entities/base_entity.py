from pydantic import BaseModel, Field
from datetime import datetime
import uuid as uuid_lib

class BaseEntity(BaseModel):
    """
    Base entity for all entities.
    """
    id: uuid_lib.UUID = Field(default_factory=uuid_lib.uuid4)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    deleted_at: datetime | None = Field(default=None)