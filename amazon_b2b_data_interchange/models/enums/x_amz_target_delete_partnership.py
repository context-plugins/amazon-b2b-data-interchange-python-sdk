from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePartnership(str, Enum):
    B2_BI_DELETE_PARTNERSHIP = "B2BI.DeletePartnership"

    __str__ = str.__str__


XAmzTargetDeletePartnershipOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePartnership | str, open_enum_validator(XAmzTargetDeletePartnership)
]
