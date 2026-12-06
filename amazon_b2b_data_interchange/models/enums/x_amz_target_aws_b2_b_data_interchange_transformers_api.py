from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsB2BDataInterchangeTransformersApi(str, Enum):
    B2_BI_CREATE_TRANSFORMER = "B2BI.CreateTransformer"

    __str__ = str.__str__


XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsB2BDataInterchangeTransformersApi | str,
    open_enum_validator(XAmzTargetAwsB2BDataInterchangeTransformersApi),
]
