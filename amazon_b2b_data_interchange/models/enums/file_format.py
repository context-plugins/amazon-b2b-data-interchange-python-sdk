from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormat(str, Enum):
    """The format for the input file: either JSON or XML."""

    JSON = "JSON"
    XML = "XML"

    __str__ = str.__str__


FileFormatOrStr: TypeAlias = Annotated[FileFormat | str, open_enum_validator(FileFormat)]
