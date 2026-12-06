from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.split_by import SplitByOrStr


class X12SplitOptions(SdkBaseModel):
    split_by: SplitByOrStr = Field(alias="splitBy")
    """Specifies the method used to split X12 EDI files. Valid values include TRANSACTION (split by individual
    transaction sets), or NONE (no splitting)."""


class X12SplitOptionsDict(TypedDict):
    split_by: SplitByOrStr
