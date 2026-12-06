from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Requirement(str, Enum):
    """Specifies the requirement status for the element at the specified position. Valid values are OPTIONAL (the
    element may be omitted) or MANDATORY (the element must be present)."""

    OPTIONAL = "OPTIONAL"
    MANDATORY = "MANDATORY"

    __str__ = str.__str__


RequirementOrStr: TypeAlias = Annotated[Requirement | str, open_enum_validator(Requirement)]
