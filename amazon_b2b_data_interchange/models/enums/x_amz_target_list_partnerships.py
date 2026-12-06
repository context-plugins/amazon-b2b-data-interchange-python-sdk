from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPartnerships(str, Enum):
    B2_BI_LIST_PARTNERSHIPS = "B2BI.ListPartnerships"

    __str__ = str.__str__


XAmzTargetListPartnershipsOrStr: TypeAlias = Annotated[
    XAmzTargetListPartnerships | str, open_enum_validator(XAmzTargetListPartnerships)
]
