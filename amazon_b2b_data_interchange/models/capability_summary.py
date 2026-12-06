from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CapabilitySummary(SdkBaseModel):
    capability_id: str = Field(alias="capabilityId")
    """Returns a system-assigned unique identifier for the capability."""

    name: str
    """The display name of the capability."""

    type_: Literal["edi"] = Field(default="edi", alias="type")
    """Returns the type of the capability. Currently, only edi is supported."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp for creation date and time of the capability."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp that identifies the most recent date and time that the capability was modified."""


class CapabilitySummaryDict(TypedDict):
    capability_id: str
    name: str
    type_: Literal["edi"]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
