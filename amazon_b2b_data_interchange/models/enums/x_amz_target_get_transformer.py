from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTransformer(str, Enum):
    B2_BI_GET_TRANSFORMER = "B2BI.GetTransformer"

    __str__ = str.__str__


XAmzTargetGetTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetGetTransformer | str, open_enum_validator(XAmzTargetGetTransformer)
]
