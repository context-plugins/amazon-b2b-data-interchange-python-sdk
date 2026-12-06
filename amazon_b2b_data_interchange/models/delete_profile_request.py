from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteProfileRequest(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """Specifies the unique, system-generated identifier for the profile."""


class DeleteProfileRequestDict(TypedDict):
    profile_id: str
