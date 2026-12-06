from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_configuration import CapabilityConfiguration, CapabilityConfigurationDict
from .s3_location import S3Location, S3LocationDict


class UpdateCapabilityRequest(SdkBaseModel):
    capability_id: str = Field(alias="capabilityId")
    """Specifies a system-assigned unique identifier for the capability."""

    name: Optional[str] = UNSET
    """Specifies a new name for the capability, to replace the existing name."""

    configuration: Optional[CapabilityConfiguration] = UNSET
    """Exactly one member is set."""

    instructions_documents: Optional[list[S3Location]] = Field(default=UNSET, alias="instructionsDocuments")
    """Specifies one or more locations in Amazon S3, each specifying an EDI document that can be used with this
    capability. Each item contains the name of the bucket and the key, to identify the document's location."""


class UpdateCapabilityRequestDict(TypedDict):
    capability_id: str
    name: NotRequired[str]
    configuration: NotRequired[CapabilityConfigurationDict]
    instructions_documents: NotRequired[list[S3LocationDict]]
