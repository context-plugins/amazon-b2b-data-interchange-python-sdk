from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SplitBy(str, Enum):
    """Specifies the method used to split X12 EDI files. Valid values include TRANSACTION (split by individual
    transaction sets), or NONE (no splitting)."""

    NONE = "NONE"
    TRANSACTION = "TRANSACTION"

    __str__ = str.__str__


SplitByOrStr: TypeAlias = Annotated[SplitBy | str, open_enum_validator(SplitBy)]
