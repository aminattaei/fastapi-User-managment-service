from app.shared import UserStatus

from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: str | None = Field(default=None, max_length=50)
    last_name: str | None = Field(default=None, max_length=80)
    email: EmailStr | None = Field(default=None, max_length=255)
    phone_number: str | None = Field(
        default=None,
        min_length=11,
        max_length=11,
        pattern=r"^09[0-9]{9}$"
    )

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str = Field(max_length=50)
    last_name: str = Field(max_length=80)
    email: EmailStr
    phone_number: str = Field(
        min_length=11,
        max_length=11,
        pattern=r"^09[0-9]{9}$"
    )
    status: UserStatus