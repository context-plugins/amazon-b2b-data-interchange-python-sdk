from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteProfile(str, Enum):
    B2_BI_DELETE_PROFILE = "B2BI.DeleteProfile"

    __str__ = str.__str__


XAmzTargetDeleteProfileOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteProfile | str, open_enum_validator(XAmzTargetDeleteProfile)
]
