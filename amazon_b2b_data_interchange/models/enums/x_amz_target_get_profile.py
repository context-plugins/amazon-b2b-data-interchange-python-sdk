from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProfile(str, Enum):
    B2_BI_GET_PROFILE = "B2BI.GetProfile"

    __str__ = str.__str__


XAmzTargetGetProfileOrStr: TypeAlias = Annotated[XAmzTargetGetProfile | str, open_enum_validator(XAmzTargetGetProfile)]
