from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateMappingResponse(SdkBaseModel):
    mapping_template: str = Field(alias="mappingTemplate")
    """Returns a mapping template based on your inputs."""

    mapping_accuracy: Optional[float] = Field(default=UNSET, alias="mappingAccuracy")
    """Returns a percentage that estimates the accuracy of the generated mapping."""


class GenerateMappingResponseDict(TypedDict):
    mapping_template: str
    mapping_accuracy: NotRequired[float]
