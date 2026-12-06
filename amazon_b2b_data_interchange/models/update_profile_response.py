from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.logging import LoggingOrStr


class UpdateProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile."""

    profile_arn: str = Field(alias="profileArn")
    """Returns an Amazon Resource Name (ARN) for the profile."""

    name: str
    """Returns the name of the profile."""

    email: Optional[str] = UNSET
    """Returns the email address associated with this customer profile."""

    phone: str
    """Returns the phone number associated with the profile."""

    business_name: str = Field(alias="businessName")
    """Returns the name for the business associated with this profile."""

    logging: Optional[LoggingOrStr] = UNSET
    """Specifies whether or not logging is enabled for this profile."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """Returns the name of the logging group."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp for creation date and time of the profile."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp for last time the profile was modified."""


class UpdateProfileResponseDict(TypedDict):
    profile_id: str
    profile_arn: str
    name: str
    email: NotRequired[str]
    phone: str
    business_name: str
    logging: NotRequired[LoggingOrStr]
    log_group_name: NotRequired[str]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
