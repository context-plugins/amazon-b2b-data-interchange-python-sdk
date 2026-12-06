from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.file_format import FileFormatOrStr
from .input_file_source import InputFileSource, InputFileSourceDict


class ConversionSource(SdkBaseModel):
    file_format: FileFormatOrStr = Field(alias="fileFormat")
    """The format for the input file: either JSON or XML."""

    input_file: InputFileSource = Field(alias="inputFile")
    """Exactly one member is set."""


class ConversionSourceDict(TypedDict):
    file_format: FileFormatOrStr
    input_file: InputFileSourceDict
