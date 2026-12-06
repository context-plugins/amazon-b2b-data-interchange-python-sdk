from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LineTerminator(str, Enum):
    """Specifies the character sequence used to terminate lines when wrapping. Valid values: CRLF: carriage return and
    line feed LF: line feed) CR: carriage return"""

    CRLF = "CRLF"
    LF = "LF"
    CR = "CR"

    __str__ = str.__str__


LineTerminatorOrStr: TypeAlias = Annotated[LineTerminator | str, open_enum_validator(LineTerminator)]
