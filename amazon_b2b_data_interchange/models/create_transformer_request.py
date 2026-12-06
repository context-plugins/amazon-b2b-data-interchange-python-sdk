from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edi_type import EdiType, EdiTypeDict
from .enums.file_format_notused import FileFormatNotusedOrStr
from .input_conversion import InputConversion, InputConversionDict
from .mapping_model import MappingModel, MappingModelDict
from .output_conversion import OutputConversion, OutputConversionDict
from .sample_documents import SampleDocuments, SampleDocumentsDict
from .tag_model import TagModel, TagModelDict


class CreateTransformerRequest(SdkBaseModel):
    name: str
    """Specifies the name of the transformer, used to identify it."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Reserved for future use."""

    tags: Optional[list[TagModel]] = UNSET
    """Specifies the key-value pairs assigned to ARNs that you can use to group and search for resources by type. You
    can attach this metadata to resources (capabilities, partnerships, and so on) for any purpose."""

    file_format: Optional[FileFormatNotusedOrStr] = Field(default=UNSET, alias="fileFormat")
    """Specifies that the currently supported file formats for EDI transformations are JSON and XML."""

    mapping_template: Optional[str] = Field(default=UNSET, alias="mappingTemplate")
    """Specifies the mapping template for the transformer. This template is used to map the parsed EDI file using
    JSONata or XSLT. This parameter is available for backwards compatibility. Use the Mapping data type instead."""

    edi_type: Optional[EdiType] = Field(default=UNSET, alias="ediType")
    """Exactly one member is set."""

    sample_document: Optional[str] = Field(default=UNSET, alias="sampleDocument")
    """Specifies a sample EDI document that is used by a transformer as a guide for processing the EDI data."""

    input_conversion: Optional[InputConversion] = Field(default=UNSET, alias="inputConversion")
    mapping: Optional[MappingModel] = UNSET
    output_conversion: Optional[OutputConversion] = Field(default=UNSET, alias="outputConversion")
    sample_documents: Optional[SampleDocuments] = Field(default=UNSET, alias="sampleDocuments")


class CreateTransformerRequestDict(TypedDict):
    name: str
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    file_format: NotRequired[FileFormatNotusedOrStr]
    mapping_template: NotRequired[str]
    edi_type: NotRequired[EdiTypeDict]
    sample_document: NotRequired[str]
    input_conversion: NotRequired[InputConversionDict]
    mapping: NotRequired[MappingModelDict]
    output_conversion: NotRequired[OutputConversionDict]
    sample_documents: NotRequired[SampleDocumentsDict]
