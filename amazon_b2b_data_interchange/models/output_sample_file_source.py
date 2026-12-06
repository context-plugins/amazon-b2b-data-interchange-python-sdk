from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class OutputSampleFileSource(SdkBaseModel):
    """Exactly one member is set."""

    file_location: Optional[S3Location] = Field(default=UNSET, alias="fileLocation")


class OutputSampleFileSourceDict(TypedDict):
    file_location: NotRequired[S3LocationDict]
