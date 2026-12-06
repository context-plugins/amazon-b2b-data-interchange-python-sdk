from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_summary import CapabilitySummary, CapabilitySummaryDict


class ListCapabilitiesResponse(SdkBaseModel):
    capabilities: list[CapabilitySummary]
    """Returns one or more capabilities associated with this partnership."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When additional results are obtained from the command, a NextToken parameter is returned in the output. You can
    then pass the NextToken parameter in a subsequent command to continue listing additional resources."""


class ListCapabilitiesResponseDict(TypedDict):
    capabilities: list[CapabilitySummaryDict]
    next_token: NotRequired[str]
