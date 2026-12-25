from app.core.database import Base

from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String,func
from sqlalchemy import Enum


from app.validators.email import EmailMixin
from app.validators.phone_number import PhoneNumberMixin

from datetime import datetime
from app.shared import UserStatus


class UserModel(Base,EmailMixin,PhoneNumberMixin):
    __tablename__="users"

    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True,index=True)
    first_name:Mapped[str] = mapped_column(String(length=50),nullable=False)
    last_name:Mapped[str] = mapped_column(String(length=80),nullable=False)

    status: Mapped[UserStatus] = mapped_column(
            Enum(UserStatus, name="user_status"),
            default=UserStatus.PENDING,
            nullable=False,
            index=True
        )

    created_date: Mapped[datetime] = mapped_column(
    server_default=func.now(),
    nullable=False,
    index=True
    )

    updated_date: Mapped[datetime] = mapped_column(
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )