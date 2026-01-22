from typing import List
from pydantic import BaseModel, ConfigDict, Field, RootModel
from .base_dto import BaseResponseDTO
from domain.value_objects.email_vo import EmailVO

class CreateUserReqDTO(BaseModel):
    first_name: str = Field(example="John", description="The first name of the user")
    last_name: str = Field(example="Doe", description="The last name of the user")
    email: EmailVO = Field(example="john.doe@example.com", description="The email of the user")

class CreateUserResDTO(BaseResponseDTO):
    pass

class GetUserByIdResDTO(BaseResponseDTO):
    first_name: str = Field(example="John", description="The first name of the user")
    last_name: str = Field(example="Doe", description="The last name of the user")
    email: EmailVO = Field(example="john.doe@example.com", description="The email of the user")

class UpdateUserReqDTO(BaseModel):
    first_name: str | None = Field(example="John", description="The first name of the user", default=None)
    last_name: str | None = Field(example="Doe", description="The last name of the user", default=None)

class ListUserResDTO(RootModel):
    model_config = ConfigDict(from_attributes=True)
    
    root: List[GetUserByIdResDTO]
