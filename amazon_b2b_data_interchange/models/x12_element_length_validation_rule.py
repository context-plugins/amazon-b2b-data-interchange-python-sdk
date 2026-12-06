from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class X12ElementLengthValidationRule(SdkBaseModel):
    element_id: str = Field(alias="elementId")
    """Specifies the four-digit element ID to which the length constraints will be applied. This identifies which X12
    element will have its length requirements modified."""

    max_length: int = Field(alias="maxLength")
    """Specifies the maximum allowed length for the identified element. This value must be between 1 and 200 characters
    and defines the upper limit for the element's content length."""

    min_length: int = Field(alias="minLength")
    """Specifies the minimum required length for the identified element. This value must be between 1 and 200 characters
    and defines the lower limit for the element's content length."""


class X12ElementLengthValidationRuleDict(TypedDict):
    element_id: str
    max_length: int
    min_length: int
