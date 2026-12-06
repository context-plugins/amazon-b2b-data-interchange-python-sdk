from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListProfiles(str, Enum):
    B2_BI_LIST_PROFILES = "B2BI.ListProfiles"

    __str__ = str.__str__


XAmzTargetListProfilesOrStr: TypeAlias = Annotated[
    XAmzTargetListProfiles | str, open_enum_validator(XAmzTargetListProfiles)
]
