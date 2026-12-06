from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePartnership(str, Enum):
    B2_BI_UPDATE_PARTNERSHIP = "B2BI.UpdatePartnership"

    __str__ = str.__str__


XAmzTargetUpdatePartnershipOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePartnership | str, open_enum_validator(XAmzTargetUpdatePartnership)
]
