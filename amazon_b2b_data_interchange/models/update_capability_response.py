from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capability_configuration import CapabilityConfiguration, CapabilityConfigurationDict
from .s3_location import S3Location, S3LocationDict


class UpdateCapabilityResponse(SdkBaseModel):
    capability_id: str = Field(alias="capabilityId")
    """Returns a system-assigned unique identifier for the capability."""

    capability_arn: str = Field(alias="capabilityArn")
    """Returns an Amazon Resource Name (ARN) for a specific Amazon Web Services resource, such as a capability,
    partnership, profile, or transformer."""

    name: str
    """Returns the name of the capability, used to identify it."""

    type_: Literal["edi"] = Field(default="edi", alias="type")
    """Returns the type of the capability. Currently, only edi is supported."""

    configuration: CapabilityConfiguration
    """Exactly one member is set."""

    instructions_documents: Optional[list[S3Location]] = Field(default=UNSET, alias="instructionsDocuments")
    """Returns one or more locations in Amazon S3, each specifying an EDI document that can be used with this
    capability. Each item contains the name of the bucket and the key, to identify the document's location."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp for creation date and time of the capability."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp for last time the capability was modified."""


class UpdateCapabilityResponseDict(TypedDict):
    capability_id: str
    capability_arn: str
    name: str
    type_: Literal["edi"]
    configuration: CapabilityConfigurationDict
    instructions_documents: NotRequired[list[S3LocationDict]]
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
