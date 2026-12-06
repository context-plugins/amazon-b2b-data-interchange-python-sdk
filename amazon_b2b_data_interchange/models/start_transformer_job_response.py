from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartTransformerJobResponse(SdkBaseModel):
    transformer_job_id: str = Field(alias="transformerJobId")
    """Returns the unique, system-generated identifier for a transformer run."""


class StartTransformerJobResponseDict(TypedDict):
    transformer_job_id: str
