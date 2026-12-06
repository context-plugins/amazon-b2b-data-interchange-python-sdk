from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SampleDocumentKeys(SdkBaseModel):
    input: Optional[str] = UNSET
    """An array of keys for your input sample documents."""

    output: Optional[str] = UNSET
    """An array of keys for your output sample documents."""


class SampleDocumentKeysDict(TypedDict):
    input: NotRequired[str]
    output: NotRequired[str]
