import re
from sqlalchemy.orm import Mapped, mapped_column, validates
from sqlalchemy import String

from app.messages import Messages


class EmailMixin:

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True
    )

    @validates("email")
    def validate_email(self, key: str, value: str) -> str:
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        if not re.match(pattern, value):
            raise ValueError(Messages.email_is_invalid)

        return value