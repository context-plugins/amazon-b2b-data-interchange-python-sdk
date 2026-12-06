from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.requirement import RequirementOrStr


class X12ElementRequirementValidationRule(SdkBaseModel):
    element_position: str = Field(alias="elementPosition")
    """Specifies the position of the element within an X12 segment for which the requirement status will be modified.
    The format follows the pattern of segment identifier followed by element position (e.g., "ST-01" for the first
    element of the ST segment)."""

    requirement: RequirementOrStr
    """Specifies the requirement status for the element at the specified position. Valid values are OPTIONAL (the
    element may be omitted) or MANDATORY (the element must be present)."""


class X12ElementRequirementValidationRuleDict(TypedDict):
    element_position: str
    requirement: RequirementOrStr
