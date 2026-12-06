from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartTransformerJob(str, Enum):
    B2_BI_START_TRANSFORMER_JOB = "B2BI.StartTransformerJob"

    __str__ = str.__str__


XAmzTargetStartTransformerJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartTransformerJob | str, open_enum_validator(XAmzTargetStartTransformerJob)
]
