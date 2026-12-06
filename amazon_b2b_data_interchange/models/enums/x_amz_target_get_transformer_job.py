from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTransformerJob(str, Enum):
    B2_BI_GET_TRANSFORMER_JOB = "B2BI.GetTransformerJob"

    __str__ = str.__str__


XAmzTargetGetTransformerJobOrStr: TypeAlias = Annotated[
    XAmzTargetGetTransformerJob | str, open_enum_validator(XAmzTargetGetTransformerJob)
]
