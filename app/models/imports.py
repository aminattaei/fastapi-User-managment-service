from core.database import Base

from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String,func

from validators.email import EmailMixin
from validators.phone_number import PhoneNumberMixin

from datetime import datetime
from shared import UserStatus
from sqlalchemy import Enum
