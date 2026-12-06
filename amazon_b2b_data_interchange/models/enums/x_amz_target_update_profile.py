from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateProfile(str, Enum):
    B2_BI_UPDATE_PROFILE = "B2BI.UpdateProfile"

    __str__ = str.__str__


XAmzTargetUpdateProfileOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateProfile | str, open_enum_validator(XAmzTargetUpdateProfile)
]
