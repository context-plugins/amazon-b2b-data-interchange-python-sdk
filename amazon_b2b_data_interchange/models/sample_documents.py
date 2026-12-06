from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sample_document_keys import SampleDocumentKeys, SampleDocumentKeysDict


class SampleDocuments(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """Contains the Amazon S3 bucket that is used to hold your sample documents."""

    keys: list[SampleDocumentKeys]
    """Contains an array of the Amazon S3 keys used to identify the location for your sample documents."""


class SampleDocumentsDict(TypedDict):
    bucket_name: str
    keys: list[SampleDocumentKeysDict]
