from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_options import AdvancedOptions, AdvancedOptionsDict
from .format_options import FormatOptions, FormatOptionsDict


class OutputConversion(SdkBaseModel):
    to_format: Literal["X12"] = Field(default="X12", alias="toFormat")
    """The format for the output from an outbound transformer: only X12 is currently supported."""

    format_options: Optional[FormatOptions] = Field(default=UNSET, alias="formatOptions")
    """Exactly one member is set."""

    advanced_options: Optional[AdvancedOptions] = Field(default=UNSET, alias="advancedOptions")


class OutputConversionDict(TypedDict):
    to_format: Literal["X12"]
    format_options: NotRequired[FormatOptionsDict]
    advanced_options: NotRequired[AdvancedOptionsDict]
