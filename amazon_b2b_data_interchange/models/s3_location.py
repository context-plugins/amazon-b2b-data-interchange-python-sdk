from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """Specifies the name of the Amazon S3 bucket."""

    key: Optional[str] = UNSET
    """Specifies the Amazon S3 key for the file location."""


class S3LocationDict(TypedDict):
    bucket_name: NotRequired[str]
    key: NotRequired[str]
