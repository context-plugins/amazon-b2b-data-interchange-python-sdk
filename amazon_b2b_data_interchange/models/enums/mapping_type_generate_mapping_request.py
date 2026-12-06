from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MappingTypeGenerateMappingRequest(str, Enum):
    """Specify the mapping type: either JSONATA or XSLT."""

    JSONATA = "JSONATA"
    XSLT = "XSLT"

    __str__ = str.__str__


MappingTypeGenerateMappingRequestOrStr: TypeAlias = Annotated[
    MappingTypeGenerateMappingRequest | str, open_enum_validator(MappingTypeGenerateMappingRequest)
]
