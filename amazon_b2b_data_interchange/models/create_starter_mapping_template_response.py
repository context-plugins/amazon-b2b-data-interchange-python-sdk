from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateStarterMappingTemplateResponse(SdkBaseModel):
    mapping_template: str = Field(alias="mappingTemplate")
    """Returns a string that represents the mapping template."""


class CreateStarterMappingTemplateResponseDict(TypedDict):
    mapping_template: str
