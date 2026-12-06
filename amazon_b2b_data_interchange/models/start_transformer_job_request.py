from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class StartTransformerJobRequest(SdkBaseModel):
    input_file: S3Location = Field(alias="inputFile")
    output_location: S3Location = Field(alias="outputLocation")
    transformer_id: str = Field(alias="transformerId")
    """Specifies the system-assigned unique identifier for the transformer."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Reserved for future use."""


class StartTransformerJobRequestDict(TypedDict):
    input_file: S3LocationDict
    output_location: S3LocationDict
    transformer_id: str
    client_token: NotRequired[str]
