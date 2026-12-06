from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCapabilities(str, Enum):
    B2_BI_LIST_CAPABILITIES = "B2BI.ListCapabilities"

    __str__ = str.__str__


XAmzTargetListCapabilitiesOrStr: TypeAlias = Annotated[
    XAmzTargetListCapabilities | str, open_enum_validator(XAmzTargetListCapabilities)
]
