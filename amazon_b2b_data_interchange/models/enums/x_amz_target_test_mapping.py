from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestMapping(str, Enum):
    B2_BI_TEST_MAPPING = "B2BI.TestMapping"

    __str__ = str.__str__


XAmzTargetTestMappingOrStr: TypeAlias = Annotated[
    XAmzTargetTestMapping | str, open_enum_validator(XAmzTargetTestMapping)
]
