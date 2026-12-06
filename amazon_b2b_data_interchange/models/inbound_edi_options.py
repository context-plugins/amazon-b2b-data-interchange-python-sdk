from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_inbound_edi_options import X12InboundEdiOptions, X12InboundEdiOptionsDict


class InboundEdiOptions(SdkBaseModel):
    x12: Optional[X12InboundEdiOptions] = UNSET


class InboundEdiOptionsDict(TypedDict):
    x12: NotRequired[X12InboundEdiOptionsDict]
