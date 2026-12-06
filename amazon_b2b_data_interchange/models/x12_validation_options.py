from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_validation_rule import X12ValidationRule, X12ValidationRuleDict


class X12ValidationOptions(SdkBaseModel):
    validation_rules: Optional[list[X12ValidationRule]] = Field(default=UNSET, alias="validationRules")
    """Specifies a list of validation rules to apply during EDI document processing. These rules can include code list
    modifications, element length constraints, and element requirement changes."""


class X12ValidationOptionsDict(TypedDict):
    validation_rules: NotRequired[list[X12ValidationRuleDict]]
