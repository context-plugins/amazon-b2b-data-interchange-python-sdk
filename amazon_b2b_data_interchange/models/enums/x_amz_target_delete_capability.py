from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCapability(str, Enum):
    B2_BI_DELETE_CAPABILITY = "B2BI.DeleteCapability"

    __str__ = str.__str__


XAmzTargetDeleteCapabilityOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCapability | str, open_enum_validator(XAmzTargetDeleteCapability)
]
