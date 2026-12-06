from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateProfileRequest(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Specifies the unique, system-generated identifier for the profile."""

    name: Optional[str] = UNSET
    """The name of the profile, used to identify it."""

    email: Optional[str] = UNSET
    """Specifies the email address associated with this customer profile."""

    phone: Optional[str] = UNSET
    """Specifies the phone number associated with the profile."""

    business_name: Optional[str] = Field(default=UNSET, alias="businessName")
    """Specifies the name for the business associated with this profile."""


class UpdateProfileRequestDict(TypedDict):
    profile_id: str
    name: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    business_name: NotRequired[str]
