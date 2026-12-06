from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatNotused(str, Enum):
    """Specifies that the currently supported file formats for EDI transformations are JSON and XML."""

    XML = "XML"
    JSON = "JSON"
    NOT_USED = "NOT_USED"

    __str__ = str.__str__


FileFormatNotusedOrStr: TypeAlias = Annotated[FileFormatNotused | str, open_enum_validator(FileFormatNotused)]
