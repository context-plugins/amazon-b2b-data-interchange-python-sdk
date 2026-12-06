from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_configuration import CapabilityConfiguration, CapabilityConfigurationDict
from .s3_location import S3Location, S3LocationDict
from .tag_model import TagModel, TagModelDict


class CreateCapabilityRequest(SdkBaseModel):
    name: str
    """Specifies the name of the capability, used to identify it."""

    type_: Literal["edi"] = Field(default="edi", alias="type")
    """Specifies the type of the capability. Currently, only edi is supported."""

    configuration: CapabilityConfiguration
    """Exactly one member is set."""

    instructions_documents: Optional[list[S3Location]] = Field(default=UNSET, alias="instructionsDocuments")
    """Specifies one or more locations in Amazon S3, each specifying an EDI document that can be used with this
    capability. Each item contains the name of the bucket and the key, to identify the document's location."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Reserved for future use."""

    tags: Optional[list[TagModel]] = UNSET
    """Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You
    can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""


class CreateCapabilityRequestDict(TypedDict):
    name: str
    type_: Literal["edi"]
    configuration: CapabilityConfigurationDict
    instructions_documents: NotRequired[list[S3LocationDict]]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
