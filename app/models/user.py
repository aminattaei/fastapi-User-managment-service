from imports import *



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

    created_date: Mapped[datetime] = mapped_column(default=func.now(),index=True)
    updated_date: Mapped[datetime] = mapped_column(default=func.now(),onupdate=func.now())