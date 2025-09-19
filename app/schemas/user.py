from pydantic import BaseModel, field_serializer
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None
    created_at: str
    updated_at: str
    is_deleted: Optional[bool] = False
    delete_by: Optional[str] = None

class UserCreate(BaseModel):
    name: str
    email: str
    age: int
    city: str


class UserUpdate(UserBase):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None


class UserResponse(UserBase):
    id: int

class UserRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None

class UserResponseUser(BaseModel):
    id: int
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    city: Optional[str] = None



