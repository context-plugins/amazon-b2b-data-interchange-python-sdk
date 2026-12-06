from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edi_configuration import EdiConfiguration, EdiConfigurationDict


class CapabilityConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    edi: Optional[EdiConfiguration] = UNSET


class CapabilityConfigurationDict(TypedDict):
    edi: NotRequired[EdiConfigurationDict]
