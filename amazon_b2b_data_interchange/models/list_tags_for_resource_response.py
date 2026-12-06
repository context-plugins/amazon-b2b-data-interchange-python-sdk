from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Returns the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You can
    attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
