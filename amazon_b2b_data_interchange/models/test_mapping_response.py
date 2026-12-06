from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestMappingResponse(SdkBaseModel):
    mapped_file_content: str = Field(alias="mappedFileContent")
    """Returns a string for the mapping that can be used to identify the mapping. Similar to a fingerprint"""


class TestMappingResponseDict(TypedDict):
    mapped_file_content: str
