from enum import Enum
from http import HTTPStatus
from fastapi import HTTPException
from pydantic import BaseModel, EmailStr, model_validator
from typing import Optional


class UserRole(str, Enum):
    ADMIN = "admin"
    TEACHER = "teacher"


class UserBase(BaseModel):
    email: EmailStr
    password: str


class UserCreate(UserBase):
    first_name: str
    last_name: str
    confirm_password: str
    role: Optional[UserRole] = UserRole.TEACHER

    @model_validator(mode="after")
    def validate_password(self):
        if self.password != self.confirm_password:
            raise HTTPException(HTTPStatus.BAD_REQUEST, detail="Passwords do not match")
        return self


class UserLogin(UserBase):
    pass
