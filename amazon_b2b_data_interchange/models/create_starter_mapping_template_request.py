from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mapping_type import MappingTypeOrStr
from .s3_location import S3Location, S3LocationDict
from .template_details import TemplateDetails, TemplateDetailsDict


class CreateStarterMappingTemplateRequest(SdkBaseModel):
    output_sample_location: Optional[S3Location] = Field(default=UNSET, alias="outputSampleLocation")
    mapping_type: MappingTypeOrStr = Field(alias="mappingType")
    """Specify the format for the mapping template: either JSONATA or XSLT."""

    template_details: TemplateDetails = Field(alias="templateDetails")
    """Exactly one member is set."""


class CreateStarterMappingTemplateRequestDict(TypedDict):
    output_sample_location: NotRequired[S3LocationDict]
    mapping_type: MappingTypeOrStr
    template_details: TemplateDetailsDict
