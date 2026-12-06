from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_summary import ProfileSummary, ProfileSummaryDict


class ListProfilesResponse(SdkBaseModel):
    profiles: list[ProfileSummary]
    """Returns an array of ProfileSummary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When additional results are obtained from the command, a NextToken parameter is returned in the output. You can
    then pass the NextToken parameter in a subsequent command to continue listing additional resources."""


class ListProfilesResponseDict(TypedDict):
    profiles: list[ProfileSummaryDict]
    next_token: NotRequired[str]
