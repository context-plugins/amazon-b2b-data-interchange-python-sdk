from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Version(str, Enum):
    """Returns the version to use for the specified X12 transaction set."""

    VERSION_4010 = "VERSION_4010"
    VERSION_4030 = "VERSION_4030"
    VERSION_4050 = "VERSION_4050"
    VERSION_4060 = "VERSION_4060"
    VERSION_5010 = "VERSION_5010"
    VERSION_5010_HIPAA = "VERSION_5010_HIPAA"

    __str__ = str.__str__


VersionOrStr: TypeAlias = Annotated[Version | str, open_enum_validator(Version)]
