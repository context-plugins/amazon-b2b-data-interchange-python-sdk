from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.line_terminator import LineTerminatorOrStr
from .enums.wrap_by import WrapByOrStr


class WrapOptions(SdkBaseModel):
    wrap_by: WrapByOrStr = Field(alias="wrapBy")
    """Specifies the method used for wrapping lines in the EDI output. Valid values: SEGMENT: Wraps by segment.
    ONE_LINE: Indicates that the entire content is on a single line. When you specify ONE_LINE, do not provide either
    the line length nor the line terminator value. LINE_LENGTH: Wraps by character count, as specified by lineLength
    value."""

    line_terminator: Optional[LineTerminatorOrStr] = Field(default=UNSET, alias="lineTerminator")
    """Specifies the character sequence used to terminate lines when wrapping. Valid values: CRLF: carriage return and
    line feed LF: line feed) CR: carriage return"""

    line_length: Optional[int] = Field(default=UNSET, alias="lineLength")
    """Specifies the maximum length of a line before wrapping occurs. This value is used when wrapBy is set to
    LINE_LENGTH."""


class WrapOptionsDict(TypedDict):
    wrap_by: WrapByOrStr
    line_terminator: NotRequired[LineTerminatorOrStr]
    line_length: NotRequired[int]
