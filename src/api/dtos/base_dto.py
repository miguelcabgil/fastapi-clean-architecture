from typing import Any, Generic, List, TypeVar
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
import math

T = TypeVar('T')

class BaseResponseDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID = Field(example="123e4567-e89b-12d3-a456-426614174000", description="The unique identifier of the entity")

class PaginationReqDTO(BaseModel):
    page: int = Field(default=1, example=1, description="The page number (1-indexed in query, 0-indexed after validation)", ge=0)
    page_size: int = Field(default=10, example=10, description="The number of items per page", ge=1, le=100)
    
    @field_validator('page', mode='before')
    @classmethod
    def transform_page(cls, v):
        """Transform page to 0-indexed: max(value - 1, 0)"""
        if v is None:
            return 0
        # Convert to int and apply transformation (subtract 1 for 0-indexed)
        try:
            page_value = int(v)
            return max(page_value - 1, 0)
        except (ValueError, TypeError):
            return 0
    
    @field_validator('page_size', mode='before')
    @classmethod
    def transform_page_size(cls, v):
        """Ensure minimum page_size: max(value, 1)"""
        if v is None:
            return 10
        # Convert to int and ensure minimum of 1
        try:
            size_value = int(v)
            return max(size_value, 1)
        except (ValueError, TypeError):
            return 10

class PaginationResDTO(BaseModel, Generic[T]):
    """
    Generic pagination response DTO.
    
    Usage:
        PaginationResDTO[GetUserByIdResDTO](
            data=[...],
            page=0,
            page_size=10,
            total_items=100
        )
    """
    model_config = ConfigDict(from_attributes=True, validate_assignment=False)
    
    data: List[T] = Field(description="The list of items")
    page: int = Field(description="The current page number", example=1)
    page_size: int = Field(description="The number of items per page", example=10)
    total_items: int = Field(description="The total number of items", example=20)
    total_pages: int = Field(description="The total number of pages", example=2)
    
    @model_validator(mode='wrap')
    @classmethod
    def transform_pagination(cls, values: Any, handler) -> Any:
        """Transform page and calculate total_pages only once during creation."""
        if isinstance(values, dict):
            # Calculate total_pages if not provided
            if 'total_pages' not in values:
                total_items = values.get('total_items', 0)
                page_size = values.get('page_size', 1)
                values['total_pages'] = math.ceil(total_items / page_size) if page_size > 0 else 0
            
            # Transform page from 0-indexed to 1-indexed
            if 'page' in values:
                values['page'] = values['page'] + 1
        
        # Call the default validation handler
        return handler(values)
