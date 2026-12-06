from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Gs05TimeFormat(str, Enum):
    HHMM = "HHMM"
    HHMMSS = "HHMMSS"
    HHMMSSDD = "HHMMSSDD"

    __str__ = str.__str__


Gs05TimeFormatOrStr: TypeAlias = Annotated[Gs05TimeFormat | str, open_enum_validator(Gs05TimeFormat)]
