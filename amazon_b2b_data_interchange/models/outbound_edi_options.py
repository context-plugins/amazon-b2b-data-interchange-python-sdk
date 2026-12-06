from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_envelope import X12Envelope, X12EnvelopeDict


class OutboundEdiOptions(SdkBaseModel):
    """Exactly one member is set."""

    x12: Optional[X12Envelope] = UNSET


class OutboundEdiOptionsDict(TypedDict):
    x12: NotRequired[X12EnvelopeDict]
