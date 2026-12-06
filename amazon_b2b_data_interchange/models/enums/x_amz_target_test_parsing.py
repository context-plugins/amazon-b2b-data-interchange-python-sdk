from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestParsing(str, Enum):
    B2_BI_TEST_PARSING = "B2BI.TestParsing"

    __str__ = str.__str__


XAmzTargetTestParsingOrStr: TypeAlias = Annotated[
    XAmzTargetTestParsing | str, open_enum_validator(XAmzTargetTestParsing)
]
