from app.shared import UserStatus

from pydantic import BaseModel, Field, EmailStr, ConfigDict

from datetime import datetime

class UserBaseSchema(BaseModel):
    first_name: str | None = Field(default=None, max_length=50)
    last_name: str | None = Field(default=None, max_length=80)
    phone_number: str | None = Field(
        default=None,
        min_length=11,
        max_length=11,
        pattern=r"^09[0-9]{9}$"
    )


class UserCreateSchema(UserBaseSchema):
    email: EmailStr = Field(..., max_length=255)


class UserUpdateSchema(UserBaseSchema):
    model_config = ConfigDict(extra="forbid")
    email: EmailStr | None = Field(default=None, max_length=255)
    

class UserResponseSchema(UserBaseSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    status: UserStatus
    created_date: datetime
    updated_date: datetime