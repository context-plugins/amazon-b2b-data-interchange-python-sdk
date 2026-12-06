from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capability_options import CapabilityOptions, CapabilityOptionsDict


class UpdatePartnershipResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile connected to this partnership."""

    partnership_id: str = Field(alias="partnershipId")
    """Returns the unique, system-generated identifier for a partnership."""

    partnership_arn: str = Field(alias="partnershipArn")
    """Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability,
    partnership, profile, or transformer."""

    name: Optional[str] = UNSET
    """The name of the partnership, used to identify it."""

    email: Optional[str] = UNSET
    """Returns the email address associated with this trading partner."""

    phone: Optional[str] = UNSET
    """Returns the phone number associated with the partnership."""

    capabilities: Optional[list[str]] = UNSET
    """Returns one or more capabilities associated with this partnership."""

    capability_options: Optional[CapabilityOptions] = Field(default=UNSET, alias="capabilityOptions")
    trading_partner_id: Optional[str] = Field(default=UNSET, alias="tradingPartnerId")
    """Returns the unique, system-generated identifier for a trading partner."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp that identifies the most recent date and time that the partnership was modified."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp that identifies the most recent date and time that the partnership was modified."""


class UpdatePartnershipResponseDict(TypedDict):
    profile_id: str
    partnership_id: str
    partnership_arn: str
    name: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    capabilities: NotRequired[list[str]]
    capability_options: NotRequired[CapabilityOptionsDict]
    trading_partner_id: NotRequired[str]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
