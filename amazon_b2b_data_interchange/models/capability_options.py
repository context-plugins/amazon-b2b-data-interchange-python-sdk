from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_edi_options import InboundEdiOptions, InboundEdiOptionsDict
from .outbound_edi_options import OutboundEdiOptions, OutboundEdiOptionsDict


class CapabilityOptions(SdkBaseModel):
    outbound_edi: Optional[OutboundEdiOptions] = Field(default=UNSET, alias="outboundEdi")
    """Exactly one member is set."""

    inbound_edi: Optional[InboundEdiOptions] = Field(default=UNSET, alias="inboundEdi")


class CapabilityOptionsDict(TypedDict):
    outbound_edi: NotRequired[OutboundEdiOptionsDict]
    inbound_edi: NotRequired[InboundEdiOptionsDict]
