from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatVariantEmppdp(str, Enum):
    """Returns that the currently supported file formats for EDI transformations are JSON and XML."""

    XML = "XML"
    JSON = "JSON"
    NOT_USED = "NOT_USED"

    __str__ = str.__str__


FileFormatVariantEmppdpOrStr: TypeAlias = Annotated[
    FileFormatVariantEmppdp | str, open_enum_validator(FileFormatVariantEmppdp)
]
