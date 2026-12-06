from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partnership_summary import PartnershipSummary, PartnershipSummaryDict


class ListPartnershipsResponse(SdkBaseModel):
    partnerships: list[PartnershipSummary]
    """Specifies a list of your partnerships."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When additional results are obtained from the command, a NextToken parameter is returned in the output. You can
    then pass the NextToken parameter in a subsequent command to continue listing additional resources."""


class ListPartnershipsResponseDict(TypedDict):
    partnerships: list[PartnershipSummaryDict]
    next_token: NotRequired[str]
