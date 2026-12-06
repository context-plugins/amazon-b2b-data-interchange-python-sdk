from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.logging_create_profile_response import LoggingCreateProfileResponseOrStr


class CreateProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile."""

    profile_arn: str = Field(alias="profileArn")
    """Returns an Amazon Resource Name (ARN) for the profile."""

    name: str
    """Returns the name of the profile, used to identify it."""

    business_name: str = Field(alias="businessName")
    """Returns the name for the business associated with this profile."""

    phone: str
    """Returns the phone number associated with the profile."""

    email: Optional[str] = UNSET
    """Returns the email address associated with this customer profile."""

    logging: Optional[LoggingCreateProfileResponseOrStr] = UNSET
    """Returns whether or not logging is turned on for this profile."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """Returns the name of the logging group."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp representing the time the profile was created."""


class CreateProfileResponseDict(TypedDict):
    profile_id: str
    profile_arn: str
    name: str
    business_name: str
    phone: str
    email: NotRequired[str]
    logging: NotRequired[LoggingCreateProfileResponseOrStr]
    log_group_name: NotRequired[str]
    created_at: RFC3339DateTime
