from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTransformerRequest(SdkBaseModel):
    transformer_id: str = Field(alias="transformerId")
    """Specifies the system-assigned unique identifier for the transformer."""


class GetTransformerRequestDict(TypedDict):
    transformer_id: str
