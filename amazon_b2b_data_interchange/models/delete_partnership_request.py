from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePartnershipRequest(SdkBaseModel):
    partnership_id: str = Field(alias="partnershipId")
    """Specifies the unique, system-generated identifier for a partnership."""


class DeletePartnershipRequestDict(TypedDict):
    partnership_id: str
