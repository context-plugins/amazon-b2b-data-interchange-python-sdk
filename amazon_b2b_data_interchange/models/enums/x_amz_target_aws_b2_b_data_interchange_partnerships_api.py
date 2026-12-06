from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsB2BDataInterchangePartnershipsApi(str, Enum):
    B2_BI_CREATE_PARTNERSHIP = "B2BI.CreatePartnership"

    __str__ = str.__str__


XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsB2BDataInterchangePartnershipsApi | str,
    open_enum_validator(XAmzTargetAwsB2BDataInterchangePartnershipsApi),
]
