from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTransformer(str, Enum):
    B2_BI_UPDATE_TRANSFORMER = "B2BI.UpdateTransformer"

    __str__ = str.__str__


XAmzTargetUpdateTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTransformer | str, open_enum_validator(XAmzTargetUpdateTransformer)
]
