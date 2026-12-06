from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTransformerJobRequest(SdkBaseModel):
    transformer_job_id: str = Field(alias="transformerJobId")
    """Specifies the unique, system-generated identifier for a transformer run."""

    transformer_id: str = Field(alias="transformerId")
    """Specifies the system-assigned unique identifier for the transformer."""


class GetTransformerJobRequestDict(TypedDict):
    transformer_job_id: str
    transformer_id: str
