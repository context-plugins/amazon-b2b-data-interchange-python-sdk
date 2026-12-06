from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCapabilitiesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When additional results are obtained from the command, a NextToken parameter is returned in the output. You can
    then pass the NextToken parameter in a subsequent command to continue listing additional resources."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Specifies the maximum number of capabilities to return."""


class ListCapabilitiesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
