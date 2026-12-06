from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPartnership(str, Enum):
    B2_BI_GET_PARTNERSHIP = "B2BI.GetPartnership"

    __str__ = str.__str__


XAmzTargetGetPartnershipOrStr: TypeAlias = Annotated[
    XAmzTargetGetPartnership | str, open_enum_validator(XAmzTargetGetPartnership)
]
