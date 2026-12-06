from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.template_language import TemplateLanguageOrStr


class MappingModel(SdkBaseModel):
    template_language: TemplateLanguageOrStr = Field(alias="templateLanguage")
    """The transformation language for the template, either XSLT or JSONATA."""

    template: Optional[str] = UNSET
    """A string that represents the mapping template, in the transformation language specified in templateLanguage."""


class MappingModelDict(TypedDict):
    template_language: TemplateLanguageOrStr
    template: NotRequired[str]
