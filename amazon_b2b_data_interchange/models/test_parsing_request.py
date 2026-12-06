from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_options import AdvancedOptions, AdvancedOptionsDict
from .edi_type import EdiType, EdiTypeDict
from .enums.file_format_notused import FileFormatNotusedOrStr
from .s3_location import S3Location, S3LocationDict


class TestParsingRequest(SdkBaseModel):
    input_file: S3Location = Field(alias="inputFile")
    file_format: FileFormatNotusedOrStr = Field(alias="fileFormat")
    """Specifies that the currently supported file formats for EDI transformations are JSON and XML."""

    edi_type: EdiType = Field(alias="ediType")
    """Exactly one member is set."""

    advanced_options: Optional[AdvancedOptions] = Field(default=UNSET, alias="advancedOptions")


class TestParsingRequestDict(TypedDict):
    input_file: S3LocationDict
    file_format: FileFormatNotusedOrStr
    edi_type: EdiTypeDict
    advanced_options: NotRequired[AdvancedOptionsDict]
