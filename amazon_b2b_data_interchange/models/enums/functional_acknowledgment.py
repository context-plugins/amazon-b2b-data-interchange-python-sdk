from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FunctionalAcknowledgment(str, Enum):
    """Specifies whether functional acknowledgments (997/999) should be generated for incoming X12 transactions. Valid
    values are DO_NOT_GENERATE, GENERATE_ALL_SEGMENTS and GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP. If you choose
    GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP, Amazon Web Services B2B Data Interchange skips the AK2_Loop when
    generating an acknowledgment document."""

    DO_NOT_GENERATE = "DO_NOT_GENERATE"
    GENERATE_ALL_SEGMENTS = "GENERATE_ALL_SEGMENTS"
    GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP = "GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP"

    __str__ = str.__str__


FunctionalAcknowledgmentOrStr: TypeAlias = Annotated[
    FunctionalAcknowledgment | str, open_enum_validator(FunctionalAcknowledgment)
]
