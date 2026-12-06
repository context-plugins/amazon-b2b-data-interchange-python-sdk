from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCapabilityRequest(SdkBaseModel):
    capability_id: str = Field(alias="capabilityId")
    """Specifies a system-assigned unique identifier for the capability."""


class DeleteCapabilityRequestDict(TypedDict):
    capability_id: str
