from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestConversionResponse(SdkBaseModel):
    converted_file_content: str = Field(alias="convertedFileContent")
    """Returns the converted file content."""

    validation_messages: Optional[list[str]] = Field(default=UNSET, alias="validationMessages")
    """Returns an array of validation messages that Amazon Web Services B2B Data Interchange generates during the
    conversion process. These messages include both standard EDI validation results and custom validation messages when
    custom validation rules are configured. Custom validation messages provide detailed feedback on element length
    constraints, code list validations, and element requirement checks applied during the outbound EDI generation
    process."""


class TestConversionResponseDict(TypedDict):
    converted_file_content: str
    validation_messages: NotRequired[list[str]]
