from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestConversion(str, Enum):
    B2_BI_TEST_CONVERSION = "B2BI.TestConversion"

    __str__ = str.__str__


XAmzTargetTestConversionOrStr: TypeAlias = Annotated[
    XAmzTargetTestConversion | str, open_enum_validator(XAmzTargetTestConversion)
]
