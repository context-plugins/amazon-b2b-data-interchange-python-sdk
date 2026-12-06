from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.functional_acknowledgment import FunctionalAcknowledgmentOrStr
from .enums.technical_acknowledgment import TechnicalAcknowledgmentOrStr


class X12AcknowledgmentOptions(SdkBaseModel):
    functional_acknowledgment: FunctionalAcknowledgmentOrStr = Field(alias="functionalAcknowledgment")
    """Specifies whether functional acknowledgments (997/999) should be generated for incoming X12 transactions. Valid
    values are DO_NOT_GENERATE, GENERATE_ALL_SEGMENTS and GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP. If you choose
    GENERATE_WITHOUT_TRANSACTION_SET_RESPONSE_LOOP, Amazon Web Services B2B Data Interchange skips the AK2_Loop when
    generating an acknowledgment document."""

    technical_acknowledgment: TechnicalAcknowledgmentOrStr = Field(alias="technicalAcknowledgment")
    """Specifies whether technical acknowledgments (TA1) should be generated for incoming X12 interchanges. Valid values
    are DO_NOT_GENERATE and GENERATE_ALL_SEGMENTS and."""


class X12AcknowledgmentOptionsDict(TypedDict):
    functional_acknowledgment: FunctionalAcknowledgmentOrStr
    technical_acknowledgment: TechnicalAcknowledgmentOrStr
