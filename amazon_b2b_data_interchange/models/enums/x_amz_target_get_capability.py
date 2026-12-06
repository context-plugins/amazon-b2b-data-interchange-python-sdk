from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCapability(str, Enum):
    B2_BI_GET_CAPABILITY = "B2BI.GetCapability"

    __str__ = str.__str__


XAmzTargetGetCapabilityOrStr: TypeAlias = Annotated[
    XAmzTargetGetCapability | str, open_enum_validator(XAmzTargetGetCapability)
]
