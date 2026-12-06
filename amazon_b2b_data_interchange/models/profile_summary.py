from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.logging import LoggingOrStr


class ProfileSummary(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Returns the unique, system-generated identifier for the profile."""

    name: str
    """Returns the display name for profile."""

    business_name: str = Field(alias="businessName")
    """Returns the name for the business associated with this profile."""

    logging: Optional[LoggingOrStr] = UNSET
    """Specifies whether or not logging is enabled for this profile."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """Returns the name of the logging group."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns the timestamp for creation date and time of the profile."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns the timestamp that identifies the most recent date and time that the profile was modified."""


class ProfileSummaryDict(TypedDict):
    profile_id: str
    name: str
    business_name: str
    logging: NotRequired[LoggingOrStr]
    log_group_name: NotRequired[str]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
