from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LoggingGetProfileResponse(str, Enum):
    """Returns whether or not logging is enabled for this profile."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LoggingGetProfileResponseOrStr: TypeAlias = Annotated[
    LoggingGetProfileResponse | str, open_enum_validator(LoggingGetProfileResponse)
]
