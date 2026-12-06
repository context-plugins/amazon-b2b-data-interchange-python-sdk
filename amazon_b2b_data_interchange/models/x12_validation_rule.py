from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_code_list_validation_rule import X12CodeListValidationRule, X12CodeListValidationRuleDict
from .x12_element_length_validation_rule import X12ElementLengthValidationRule, X12ElementLengthValidationRuleDict
from .x12_element_requirement_validation_rule import (
    X12ElementRequirementValidationRule,
    X12ElementRequirementValidationRuleDict,
)


class X12ValidationRule(SdkBaseModel):
    """Exactly one member is set."""

    code_list_validation_rule: Optional[X12CodeListValidationRule] = Field(
        default=UNSET, alias="codeListValidationRule"
    )
    element_length_validation_rule: Optional[X12ElementLengthValidationRule] = Field(
        default=UNSET, alias="elementLengthValidationRule"
    )
    element_requirement_validation_rule: Optional[X12ElementRequirementValidationRule] = Field(
        default=UNSET, alias="elementRequirementValidationRule"
    )


class X12ValidationRuleDict(TypedDict):
    code_list_validation_rule: NotRequired[X12CodeListValidationRuleDict]
    element_length_validation_rule: NotRequired[X12ElementLengthValidationRuleDict]
    element_requirement_validation_rule: NotRequired[X12ElementRequirementValidationRuleDict]
