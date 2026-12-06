from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_details import X12Details, X12DetailsDict


class EdiType(SdkBaseModel):
    """Exactly one member is set."""

    x12_details: Optional[X12Details] = Field(default=UNSET, alias="x12Details")


class EdiTypeDict(TypedDict):
    x12_details: NotRequired[X12DetailsDict]
