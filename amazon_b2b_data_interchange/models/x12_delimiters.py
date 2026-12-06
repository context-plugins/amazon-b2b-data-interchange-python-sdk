from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class X12Delimiters(SdkBaseModel):
    component_separator: Optional[str] = Field(default=UNSET, alias="componentSeparator")
    """The component, or sub-element, separator. The default value is : (colon)."""

    data_element_separator: Optional[str] = Field(default=UNSET, alias="dataElementSeparator")
    """The data element separator. The default value is * (asterisk)."""

    segment_terminator: Optional[str] = Field(default=UNSET, alias="segmentTerminator")
    """The segment terminator. The default value is ~ (tilde)."""


class X12DelimitersDict(TypedDict):
    component_separator: NotRequired[str]
    data_element_separator: NotRequired[str]
    segment_terminator: NotRequired[str]
