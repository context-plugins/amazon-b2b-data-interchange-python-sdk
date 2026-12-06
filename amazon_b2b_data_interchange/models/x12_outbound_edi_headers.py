from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.gs05_time_format import Gs05TimeFormatOrStr
from .x12_control_numbers import X12ControlNumbers, X12ControlNumbersDict
from .x12_delimiters import X12Delimiters, X12DelimitersDict
from .x12_functional_group_headers import X12FunctionalGroupHeaders, X12FunctionalGroupHeadersDict
from .x12_interchange_control_headers import X12InterchangeControlHeaders, X12InterchangeControlHeadersDict


class X12OutboundEdiHeaders(SdkBaseModel):
    interchange_control_headers: Optional[X12InterchangeControlHeaders] = Field(
        default=UNSET, alias="interchangeControlHeaders"
    )
    functional_group_headers: Optional[X12FunctionalGroupHeaders] = Field(default=UNSET, alias="functionalGroupHeaders")
    delimiters: Optional[X12Delimiters] = UNSET
    validate_edi: Optional[bool] = Field(default=UNSET, alias="validateEdi")
    """Specifies whether or not to validate the EDI for this X12 object: TRUE or FALSE. When enabled, this performs both
    standard EDI validation and applies any configured custom validation rules including element length constraints,
    code list validations, and element requirement checks. Validation results are returned in the response validation
    messages."""

    control_numbers: Optional[X12ControlNumbers] = Field(default=UNSET, alias="controlNumbers")
    gs05_time_format: Optional[Gs05TimeFormatOrStr] = Field(default=UNSET, alias="gs05TimeFormat")


class X12OutboundEdiHeadersDict(TypedDict):
    interchange_control_headers: NotRequired[X12InterchangeControlHeadersDict]
    functional_group_headers: NotRequired[X12FunctionalGroupHeadersDict]
    delimiters: NotRequired[X12DelimitersDict]
    validate_edi: NotRequired[bool]
    control_numbers: NotRequired[X12ControlNumbersDict]
    gs05_time_format: NotRequired[Gs05TimeFormatOrStr]
