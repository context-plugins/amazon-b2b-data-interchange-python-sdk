from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LoggingCreateProfileResponse(str, Enum):
    """Returns whether or not logging is turned on for this profile."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LoggingCreateProfileResponseOrStr: TypeAlias = Annotated[
    LoggingCreateProfileResponse | str, open_enum_validator(LoggingCreateProfileResponse)
]
