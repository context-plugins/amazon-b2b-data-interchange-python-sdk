from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.logging import LoggingOrStr
from .tag_model import TagModel, TagModelDict


class CreateProfileRequest(SdkBaseModel):
    name: str
    """Specifies the name of the profile."""

    email: Optional[str] = UNSET
    """Specifies the email address associated with this customer profile."""

    phone: str
    """Specifies the phone number associated with the profile."""

    business_name: str = Field(alias="businessName")
    """Specifies the name for the business associated with this profile."""

    logging: LoggingOrStr
    """Specifies whether or not logging is enabled for this profile."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Reserved for future use."""

    tags: Optional[list[TagModel]] = UNSET
    """Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You
    can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""


class CreateProfileRequestDict(TypedDict):
    name: str
    email: NotRequired[str]
    phone: str
    business_name: str
    logging: LoggingOrStr
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
