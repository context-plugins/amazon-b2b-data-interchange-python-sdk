from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestParsingResponse(SdkBaseModel):
    parsed_file_content: str = Field(alias="parsedFileContent")
    """Returns the contents of the input file being tested, parsed according to the specified EDI (electronic data
    interchange) type."""

    parsed_split_file_contents: Optional[list[str]] = Field(default=UNSET, alias="parsedSplitFileContents")
    """Returns an array of parsed file contents when the input file is split according to the specified split options.
    Each element in the array represents a separate split file's parsed content."""

    validation_messages: Optional[list[str]] = Field(default=UNSET, alias="validationMessages")
    """Returns an array of validation messages generated during EDI validation. These messages provide detailed
    information about validation errors, warnings, or confirmations based on the configured X12 validation rules such as
    element length constraints, code list validations, and element requirement checks. This field is populated when the
    TestParsing API validates EDI documents."""


class TestParsingResponseDict(TypedDict):
    parsed_file_content: str
    parsed_split_file_contents: NotRequired[list[str]]
    validation_messages: NotRequired[list[str]]
