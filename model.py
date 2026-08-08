from typing import Optional

from pydantic import BaseModel


class CreateUserRequest(BaseModel):
    id: str
    name: str
    gmail: str
    password: str
    is_login: bool


class UpdateUserRequest(BaseModel):
    name: Optional[str] = None
    gmail: Optional[str] = None
    password: Optional[str] = None
    is_login: Optional[bool] = None


class UserResponse(BaseModel):
    id: str
    name: str
    gmail: str
    password: str
    is_login: bool


