from sqlmodel import Field
from domain.entities.user_entity import UserEntity
from domain.value_objects.email_vo import EmailVO
from .base_model import BaseModel
from sqlmodel import VARCHAR
from pydantic import field_validator, field_serializer


class UserModel(BaseModel, UserEntity, table=True):
    __tablename__ = "users"

    first_name: str = Field(description="The first name of the user", nullable=False, sa_type=VARCHAR)
    last_name: str = Field(description="The last name of the user", nullable=True, sa_type=VARCHAR)
    email: EmailVO = Field(description="The email of the user",
                       index=True, unique=True, nullable=False, sa_type=VARCHAR)
    
    @field_validator('email', mode='before')
    @classmethod
    def validate_email(cls, v):
        """Convert string from database to EmailVO"""
        if isinstance(v, str):
            return EmailVO(v)
        return v
    
    @field_serializer('email')
    def serialize_email(self, email: EmailVO | str) -> str:
        """Serialize EmailVO to string for database"""
        if isinstance(email, EmailVO):
            return email.root
        return email