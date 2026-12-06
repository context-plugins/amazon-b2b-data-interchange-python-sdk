from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edi_type import EdiType, EdiTypeDict
from .enums.capability_direction import CapabilityDirectionOrStr
from .s3_location import S3Location, S3LocationDict


class EdiConfiguration(SdkBaseModel):
    capability_direction: Optional[CapabilityDirectionOrStr] = Field(default=UNSET, alias="capabilityDirection")
    """Specifies whether this is capability is for inbound or outbound transformations."""

    type_: EdiType = Field(alias="type")
    """Exactly one member is set."""

    input_location: S3Location = Field(alias="inputLocation")
    output_location: S3Location = Field(alias="outputLocation")
    transformer_id: str = Field(alias="transformerId")
    """Returns the system-assigned unique identifier for the transformer."""


class EdiConfigurationDict(TypedDict):
    capability_direction: NotRequired[CapabilityDirectionOrStr]
    type_: EdiTypeDict
    input_location: S3LocationDict
    output_location: S3LocationDict
    transformer_id: str
