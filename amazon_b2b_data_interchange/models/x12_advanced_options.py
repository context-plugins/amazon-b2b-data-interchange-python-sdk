from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_split_options import X12SplitOptions, X12SplitOptionsDict
from .x12_validation_options import X12ValidationOptions, X12ValidationOptionsDict


class X12AdvancedOptions(SdkBaseModel):
    split_options: Optional[X12SplitOptions] = Field(default=UNSET, alias="splitOptions")
    validation_options: Optional[X12ValidationOptions] = Field(default=UNSET, alias="validationOptions")


class X12AdvancedOptionsDict(TypedDict):
    split_options: NotRequired[X12SplitOptionsDict]
    validation_options: NotRequired[X12ValidationOptionsDict]
