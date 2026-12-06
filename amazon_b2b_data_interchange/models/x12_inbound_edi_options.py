from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_acknowledgment_options import X12AcknowledgmentOptions, X12AcknowledgmentOptionsDict


class X12InboundEdiOptions(SdkBaseModel):
    acknowledgment_options: Optional[X12AcknowledgmentOptions] = Field(default=UNSET, alias="acknowledgmentOptions")


class X12InboundEdiOptionsDict(TypedDict):
    acknowledgment_options: NotRequired[X12AcknowledgmentOptionsDict]
