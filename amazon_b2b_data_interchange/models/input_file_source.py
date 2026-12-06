from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InputFileSource(SdkBaseModel):
    """Exactly one member is set."""

    file_content: Optional[str] = Field(default=UNSET, alias="fileContent")
    """Specify the input contents, as a string, for the source of an outbound transformation."""


class InputFileSourceDict(TypedDict):
    file_content: NotRequired[str]
