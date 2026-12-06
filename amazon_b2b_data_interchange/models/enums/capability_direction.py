from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapabilityDirection(str, Enum):
    """Specifies whether this is capability is for inbound or outbound transformations."""

    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"

    __str__ = str.__str__


CapabilityDirectionOrStr: TypeAlias = Annotated[CapabilityDirection | str, open_enum_validator(CapabilityDirection)]
