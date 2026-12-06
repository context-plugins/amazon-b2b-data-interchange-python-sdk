from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTransformer(str, Enum):
    B2_BI_DELETE_TRANSFORMER = "B2BI.DeleteTransformer"

    __str__ = str.__str__


XAmzTargetDeleteTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTransformer | str, open_enum_validator(XAmzTargetDeleteTransformer)
]
