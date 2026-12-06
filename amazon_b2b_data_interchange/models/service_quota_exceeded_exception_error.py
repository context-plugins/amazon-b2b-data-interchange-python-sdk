from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID for the resource that exceeded the quota, which caused the exception."""

    resource_type: str = Field(alias="resourceType")
    """The resource type (profile, partnership, transformer, or capability) that exceeded the quota, which caused the
    exception."""

    service_code: str = Field(alias="serviceCode")
    """The code responsible for exceeding the quota, which caused the exception."""

    quota_code: str = Field(alias="quotaCode")
    """The quota that was exceeded, which caused the exception."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: str
    quota_code: str
