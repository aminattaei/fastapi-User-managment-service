# app/models/user.py
from datetime import datetime

from sqlalchemy import DateTime, Enum as SAEnum, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.shared import UserStatus
from app.validators.email import EmailMixin
from app.validators.phone_number import PhoneNumberMixin


class UserModel(Base, EmailMixin, PhoneNumberMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True, index=True
    )

    first_name: Mapped[str | None] = mapped_column(
        String(length=50), nullable=True
    )
    last_name: Mapped[str | None] = mapped_column(
        String(length=80), nullable=True
    )

    status: Mapped[UserStatus] = mapped_column(
        SAEnum(UserStatus, name="user_status"),
        default=UserStatus.PENDING,
        server_default=UserStatus.PENDING.value,
        nullable=False,
        index=True,
    )

    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
        server_default=func.now(),
        nullable=False,
        index=True,
    )

    updated_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
        server_default=func.now(),
        server_onupdate=func.now(),
        nullable=False,
    )