from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCapability(str, Enum):
    B2_BI_UPDATE_CAPABILITY = "B2BI.UpdateCapability"

    __str__ = str.__str__


XAmzTargetUpdateCapabilityOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCapability | str, open_enum_validator(XAmzTargetUpdateCapability)
]
