from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_options import CapabilityOptions, CapabilityOptionsDict


class UpdatePartnershipRequest(SdkBaseModel):
    partnership_id: str = Field(alias="partnershipId")
    """Specifies the unique, system-generated identifier for a partnership."""

    name: Optional[str] = UNSET
    """The name of the partnership, used to identify it."""

    capabilities: Optional[list[str]] = UNSET
    """List of the capabilities associated with this partnership."""

    capability_options: Optional[CapabilityOptions] = Field(default=UNSET, alias="capabilityOptions")


class UpdatePartnershipRequestDict(TypedDict):
    partnership_id: str
    name: NotRequired[str]
    capabilities: NotRequired[list[str]]
    capability_options: NotRequired[CapabilityOptionsDict]
