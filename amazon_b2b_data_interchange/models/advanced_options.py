from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .x12_advanced_options import X12AdvancedOptions, X12AdvancedOptionsDict


class AdvancedOptions(SdkBaseModel):
    x12: Optional[X12AdvancedOptions] = UNSET


class AdvancedOptionsDict(TypedDict):
    x12: NotRequired[X12AdvancedOptionsDict]
