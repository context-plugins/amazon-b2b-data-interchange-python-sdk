from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_options import CapabilityOptions, CapabilityOptionsDict
from .tag_model import TagModel, TagModelDict


class CreatePartnershipRequest(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Specifies the unique, system-generated identifier for the profile connected to this partnership."""

    name: str
    """Specifies a descriptive name for the partnership."""

    email: str
    """Specifies the email address associated with this trading partner."""

    phone: Optional[str] = UNSET
    """Specifies the phone number associated with the partnership."""

    capabilities: list[str]
    """Specifies a list of the capabilities associated with this partnership."""

    capability_options: Optional[CapabilityOptions] = Field(default=UNSET, alias="capabilityOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Reserved for future use."""

    tags: Optional[list[TagModel]] = UNSET
    """Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You
    can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""


class CreatePartnershipRequestDict(TypedDict):
    profile_id: str
    name: str
    email: str
    phone: NotRequired[str]
    capabilities: list[str]
    capability_options: NotRequired[CapabilityOptionsDict]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
