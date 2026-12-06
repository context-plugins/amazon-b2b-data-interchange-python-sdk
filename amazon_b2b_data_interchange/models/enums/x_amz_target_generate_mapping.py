from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGenerateMapping(str, Enum):
    B2_BI_GENERATE_MAPPING = "B2BI.GenerateMapping"

    __str__ = str.__str__


XAmzTargetGenerateMappingOrStr: TypeAlias = Annotated[
    XAmzTargetGenerateMapping | str, open_enum_validator(XAmzTargetGenerateMapping)
]
