from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capability_options import CapabilityOptions, CapabilityOptionsDict


class PartnershipSummary(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile connected to this partnership."""

    partnership_id: str = Field(alias="partnershipId")
    """Returns the unique, system-generated identifier for a partnership."""

    name: Optional[str] = UNSET
    """Returns the name of the partnership."""

    capabilities: Optional[list[str]] = UNSET
    """Returns one or more capabilities associated with this partnership."""

    capability_options: Optional[CapabilityOptions] = Field(default=UNSET, alias="capabilityOptions")
    trading_partner_id: Optional[str] = Field(default=UNSET, alias="tradingPartnerId")
    """Returns the unique, system-generated identifier for a trading partner."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp for creation date and time of the partnership."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp that identifies the most recent date and time that the partnership was modified."""


class PartnershipSummaryDict(TypedDict):
    profile_id: str
    partnership_id: str
    name: NotRequired[str]
    capabilities: NotRequired[list[str]]
    capability_options: NotRequired[CapabilityOptionsDict]
    trading_partner_id: NotRequired[str]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
