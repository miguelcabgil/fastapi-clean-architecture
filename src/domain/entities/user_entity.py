from domain.entities.base_entity import BaseEntity
from domain.value_objects.email_vo import EmailVO


class UserEntity(BaseEntity):
    first_name: str
    last_name: str
    email: EmailVO
