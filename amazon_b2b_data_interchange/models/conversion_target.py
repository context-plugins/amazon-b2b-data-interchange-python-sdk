from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_options import AdvancedOptions, AdvancedOptionsDict
from .conversion_target_format_details import ConversionTargetFormatDetails, ConversionTargetFormatDetailsDict
from .output_sample_file_source import OutputSampleFileSource, OutputSampleFileSourceDict


class ConversionTarget(SdkBaseModel):
    file_format: Literal["X12"] = Field(default="X12", alias="fileFormat")
    """Currently, only X12 format is supported."""

    format_details: Optional[ConversionTargetFormatDetails] = Field(default=UNSET, alias="formatDetails")
    """Exactly one member is set."""

    output_sample_file: Optional[OutputSampleFileSource] = Field(default=UNSET, alias="outputSampleFile")
    """Exactly one member is set."""

    advanced_options: Optional[AdvancedOptions] = Field(default=UNSET, alias="advancedOptions")


class ConversionTargetDict(TypedDict):
    file_format: Literal["X12"]
    format_details: NotRequired[ConversionTargetFormatDetailsDict]
    output_sample_file: NotRequired[OutputSampleFileSourceDict]
    advanced_options: NotRequired[AdvancedOptionsDict]
