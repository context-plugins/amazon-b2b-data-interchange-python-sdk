from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Returns the state of the newly created transformer. The transformer can be either active or inactive. For the
    transformer to be used in a capability, its status must active."""

    ACTIVE = "active"
    INACTIVE = "inactive"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
