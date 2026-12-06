from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCapabilityRequest(SdkBaseModel):
    capability_id: str = Field(alias="capabilityId")
    """Specifies a system-assigned unique identifier for the capability."""


class GetCapabilityRequestDict(TypedDict):
    capability_id: str
