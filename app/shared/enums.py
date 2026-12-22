from enum import Enum


class UserStatus(str, Enum):
    ACTIVE = "active"
    PENDING = "pending"
    DEACTIVE = "deactive"