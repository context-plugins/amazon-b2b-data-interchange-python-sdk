from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transformer_summary import TransformerSummary, TransformerSummaryDict


class ListTransformersResponse(SdkBaseModel):
    transformers: list[TransformerSummary]
    """Returns an array of one or more transformer objects. For each transformer, a TransformerSummary object is
    returned. The TransformerSummary contains all the details for a specific transformer."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When additional results are obtained from the command, a NextToken parameter is returned in the output. You can
    then pass the NextToken parameter in a subsequent command to continue listing additional resources."""


class ListTransformersResponseDict(TypedDict):
    transformers: list[TransformerSummaryDict]
    next_token: NotRequired[str]
