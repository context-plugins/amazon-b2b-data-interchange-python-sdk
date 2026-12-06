from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Logging(str, Enum):
    """Specifies whether or not logging is enabled for this profile."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LoggingOrStr: TypeAlias = Annotated[Logging | str, open_enum_validator(Logging)]
