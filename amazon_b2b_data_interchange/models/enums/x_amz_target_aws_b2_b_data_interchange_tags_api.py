from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsB2BDataInterchangeTagsApi(str, Enum):
    B2_BI_LIST_TAGS_FOR_RESOURCE = "B2BI.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAwsB2BDataInterchangeTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsB2BDataInterchangeTagsApi | str, open_enum_validator(XAmzTargetAwsB2BDataInterchangeTagsApi)
]
