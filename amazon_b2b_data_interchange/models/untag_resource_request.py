from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """Specifies an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability,
    partnership, profile, or transformer."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You
    can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
