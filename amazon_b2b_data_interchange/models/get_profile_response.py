from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.logging_get_profile_response import LoggingGetProfileResponseOrStr


class GetProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile."""

    profile_arn: str = Field(alias="profileArn")
    """Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability,
    partnership, profile, or transformer."""

    name: str
    """Returns the name of the profile, used to identify it."""

    email: Optional[str] = UNSET
    """Returns the email address associated with this customer profile."""

    phone: str
    """Returns the phone number associated with the profile."""

    business_name: str = Field(alias="businessName")
    """Returns the name for the business associated with this profile."""

    logging: Optional[LoggingGetProfileResponseOrStr] = UNSET
    """Returns whether or not logging is enabled for this profile."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """Returns the name of the logging group."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp for creation date and time of the transformer."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp for last time the profile was modified."""


class GetProfileResponseDict(TypedDict):
    profile_id: str
    profile_arn: str
    name: str
    email: NotRequired[str]
    phone: str
    business_name: str
    logging: NotRequired[LoggingGetProfileResponseOrStr]
    log_group_name: NotRequired[str]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
