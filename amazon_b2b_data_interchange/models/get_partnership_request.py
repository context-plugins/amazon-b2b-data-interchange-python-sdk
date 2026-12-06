from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPartnershipRequest(SdkBaseModel):
    partnership_id: str = Field(alias="partnershipId")
    """Specifies the unique, system-generated identifier for a partnership."""


class GetPartnershipRequestDict(TypedDict):
    partnership_id: str
