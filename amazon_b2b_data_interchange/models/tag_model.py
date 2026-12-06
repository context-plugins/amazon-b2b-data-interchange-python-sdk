from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """Specifies the name assigned to the tag that you create."""

    value: str = Field(alias="Value")
    """Contains one or more values that you assigned to the key name that you create."""


class TagModelDict(TypedDict):
    key: str
    value: str
