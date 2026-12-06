from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsB2BDataInterchangeTestingApi(str, Enum):
    B2_BI_CREATE_STARTER_MAPPING_TEMPLATE = "B2BI.CreateStarterMappingTemplate"

    __str__ = str.__str__


XAmzTargetAwsB2BDataInterchangeTestingApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsB2BDataInterchangeTestingApi | str, open_enum_validator(XAmzTargetAwsB2BDataInterchangeTestingApi)
]
