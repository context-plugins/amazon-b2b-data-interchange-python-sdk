from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTransformers(str, Enum):
    B2_BI_LIST_TRANSFORMERS = "B2BI.ListTransformers"

    __str__ = str.__str__


XAmzTargetListTransformersOrStr: TypeAlias = Annotated[
    XAmzTargetListTransformers | str, open_enum_validator(XAmzTargetListTransformers)
]
