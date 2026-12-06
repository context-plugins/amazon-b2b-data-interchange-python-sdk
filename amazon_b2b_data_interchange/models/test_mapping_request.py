from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.file_format_notused import FileFormatNotusedOrStr


class TestMappingRequest(SdkBaseModel):
    input_file_content: str = Field(alias="inputFileContent")
    """Specify the contents of the EDI (electronic data interchange) XML or JSON file that is used as input for the
    transform."""

    mapping_template: str = Field(alias="mappingTemplate")
    """Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using
    JSONata or XSLT. This parameter is available for backwards compatibility. Use the Mapping data type instead."""

    file_format: FileFormatNotusedOrStr = Field(alias="fileFormat")
    """Specifies that the currently supported file formats for EDI transformations are JSON and XML."""


class TestMappingRequestDict(TypedDict):
    input_file_content: str
    mapping_template: str
    file_format: FileFormatNotusedOrStr
