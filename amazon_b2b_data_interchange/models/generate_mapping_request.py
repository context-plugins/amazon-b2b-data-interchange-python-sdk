from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mapping_type_generate_mapping_request import MappingTypeGenerateMappingRequestOrStr


class GenerateMappingRequest(SdkBaseModel):
    input_file_content: str = Field(alias="inputFileContent")
    """Provide the contents of a sample X12 EDI file, either in JSON or XML format, to use as a starting point for the
    mapping."""

    output_file_content: str = Field(alias="outputFileContent")
    """Provide the contents of a sample X12 EDI file, either in JSON or XML format, to use as a target for the
    mapping."""

    mapping_type: MappingTypeGenerateMappingRequestOrStr = Field(alias="mappingType")
    """Specify the mapping type: either JSONATA or XSLT."""


class GenerateMappingRequestDict(TypedDict):
    input_file_content: str
    output_file_content: str
    mapping_type: MappingTypeGenerateMappingRequestOrStr
