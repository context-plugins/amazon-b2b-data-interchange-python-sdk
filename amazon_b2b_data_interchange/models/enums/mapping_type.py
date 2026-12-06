from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MappingType(str, Enum):
    """Specify the format for the mapping template: either JSONATA or XSLT."""

    JSONATA = "JSONATA"
    XSLT = "XSLT"

    __str__ = str.__str__


MappingTypeOrStr: TypeAlias = Annotated[MappingType | str, open_enum_validator(MappingType)]
