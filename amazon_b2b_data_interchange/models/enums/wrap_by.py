from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WrapBy(str, Enum):
    """Specifies the method used for wrapping lines in the EDI output. Valid values: SEGMENT: Wraps by segment.
    ONE_LINE: Indicates that the entire content is on a single line. When you specify ONE_LINE, do not provide either
    the line length nor the line terminator value. LINE_LENGTH: Wraps by character count, as specified by lineLength
    value."""

    SEGMENT = "SEGMENT"
    ONE_LINE = "ONE_LINE"
    LINE_LENGTH = "LINE_LENGTH"

    __str__ = str.__str__


WrapByOrStr: TypeAlias = Annotated[WrapBy | str, open_enum_validator(WrapBy)]
