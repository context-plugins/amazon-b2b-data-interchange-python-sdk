from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class X12CodeListValidationRule(SdkBaseModel):
    element_id: str = Field(alias="elementId")
    """Specifies the four-digit element ID to which the code list modifications apply. This identifies which X12 element
    will have its allowed code values modified."""

    codes_to_add: Optional[list[str]] = Field(default=UNSET, alias="codesToAdd")
    """Specifies a list of code values to add to the element's allowed values. These codes will be considered valid for
    the specified element in addition to the standard codes defined by the X12 specification."""

    codes_to_remove: Optional[list[str]] = Field(default=UNSET, alias="codesToRemove")
    """Specifies a list of code values to remove from the element's allowed values. These codes will be considered
    invalid for the specified element, even if they are part of the standard codes defined by the X12 specification."""


class X12CodeListValidationRuleDict(TypedDict):
    element_id: str
    codes_to_add: NotRequired[list[str]]
    codes_to_remove: NotRequired[list[str]]
