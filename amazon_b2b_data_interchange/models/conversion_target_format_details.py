from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_details import X12Details, X12DetailsDict


class ConversionTargetFormatDetails(SdkBaseModel):
    """Exactly one member is set."""

    x12: Optional[X12Details] = UNSET


class ConversionTargetFormatDetailsDict(TypedDict):
    x12: NotRequired[X12DetailsDict]
