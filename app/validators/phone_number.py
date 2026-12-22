import re

from sqlalchemy.orm import Mapped, mapped_column, validates
from sqlalchemy import String

from app.messages.accounts import Messages


class PhoneNumberMixin:

    phone_number: Mapped[str] = mapped_column(
        String(length=11),
        unique=True,
        index=True,
        nullable=False
    )

    @validates("phone_number")
    def validate_phone_number(self, key: str, value: str) -> str:

        pattern = r"^09\d{9}$"

        if not re.match(pattern, value):
            raise ValueError(
                Messages.phonenumber_not_match_with_pattern
            )

        return value