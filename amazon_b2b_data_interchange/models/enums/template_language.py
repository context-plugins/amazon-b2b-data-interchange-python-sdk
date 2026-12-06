from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateLanguage(str, Enum):
    """The transformation language for the template, either XSLT or JSONATA."""

    XSLT = "XSLT"
    JSONATA = "JSONATA"

    __str__ = str.__str__


TemplateLanguageOrStr: TypeAlias = Annotated[TemplateLanguage | str, open_enum_validator(TemplateLanguage)]
