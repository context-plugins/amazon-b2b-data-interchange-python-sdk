from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wrap_options import WrapOptions, WrapOptionsDict
from .x12_outbound_edi_headers import X12OutboundEdiHeaders, X12OutboundEdiHeadersDict


class X12Envelope(SdkBaseModel):
    common: Optional[X12OutboundEdiHeaders] = UNSET
    wrap_options: Optional[WrapOptions] = Field(default=UNSET, alias="wrapOptions")


class X12EnvelopeDict(TypedDict):
    common: NotRequired[X12OutboundEdiHeadersDict]
    wrap_options: NotRequired[WrapOptionsDict]
