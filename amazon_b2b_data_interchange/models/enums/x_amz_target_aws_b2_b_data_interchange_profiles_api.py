from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsB2BDataInterchangeProfilesApi(str, Enum):
    B2_BI_CREATE_PROFILE = "B2BI.CreateProfile"

    __str__ = str.__str__


XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsB2BDataInterchangeProfilesApi | str, open_enum_validator(XAmzTargetAwsB2BDataInterchangeProfilesApi)
]
