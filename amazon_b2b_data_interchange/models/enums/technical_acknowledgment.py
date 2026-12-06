from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TechnicalAcknowledgment(str, Enum):
    """Specifies whether technical acknowledgments (TA1) should be generated for incoming X12 interchanges. Valid values
    are DO_NOT_GENERATE and GENERATE_ALL_SEGMENTS and."""

    DO_NOT_GENERATE = "DO_NOT_GENERATE"
    GENERATE_ALL_SEGMENTS = "GENERATE_ALL_SEGMENTS"

    __str__ = str.__str__


TechnicalAcknowledgmentOrStr: TypeAlias = Annotated[
    TechnicalAcknowledgment | str, open_enum_validator(TechnicalAcknowledgment)
]
