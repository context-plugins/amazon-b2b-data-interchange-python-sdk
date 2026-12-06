from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class X12FunctionalGroupHeaders(SdkBaseModel):
    application_sender_code: Optional[str] = Field(default=UNSET, alias="applicationSenderCode")
    """A value representing the code used to identify the party transmitting a message, at position GS-02."""

    application_receiver_code: Optional[str] = Field(default=UNSET, alias="applicationReceiverCode")
    """A value representing the code used to identify the party receiving a message, at position GS-03."""

    responsible_agency_code: Optional[str] = Field(default=UNSET, alias="responsibleAgencyCode")
    """A code that identifies the issuer of the standard, at position GS-07."""


class X12FunctionalGroupHeadersDict(TypedDict):
    application_sender_code: NotRequired[str]
    application_receiver_code: NotRequired[str]
    responsible_agency_code: NotRequired[str]
