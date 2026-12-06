from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """Requests the tags associated with a particular Amazon Resource Name (ARN). An ARN is an identifier for a specific
    Amazon Web Services resource, such as a capability, partnership, profile, or transformer."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
