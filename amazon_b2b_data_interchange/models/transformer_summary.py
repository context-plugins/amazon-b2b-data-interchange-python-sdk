from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .edi_type import EdiType, EdiTypeDict
from .enums.file_format_variant_emppdp import FileFormatVariantEmppdpOrStr
from .enums.status import StatusOrStr
from .input_conversion import InputConversion, InputConversionDict
from .mapping_model import MappingModel, MappingModelDict
from .output_conversion import OutputConversion, OutputConversionDict
from .sample_documents import SampleDocuments, SampleDocumentsDict


class TransformerSummary(SdkBaseModel):
    transformer_id: str = Field(alias="transformerId")
    """Returns the system-assigned unique identifier for the transformer."""

    name: str
    """Returns the descriptive name for the transformer."""

    status: StatusOrStr
    """Returns the state of the newly created transformer. The transformer can be either active or inactive. For the
    transformer to be used in a capability, its status must active."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """Returns a timestamp indicating when the transformer was created. For example, 2023-07-20T19:58:44.624Z."""

    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="modifiedAt")
    """Returns a timestamp representing the date and time for the most recent change for the transformer object."""

    file_format: Optional[FileFormatVariantEmppdpOrStr] = Field(default=UNSET, alias="fileFormat")
    """Returns that the currently supported file formats for EDI transformations are JSON and XML."""

    mapping_template: Optional[str] = Field(default=UNSET, alias="mappingTemplate")
    """Returns the mapping template for the transformer. This template is used to map the parsed EDI file using JSONata
    or XSLT."""

    edi_type: Optional[EdiType] = Field(default=UNSET, alias="ediType")
    """Exactly one member is set."""

    sample_document: Optional[str] = Field(default=UNSET, alias="sampleDocument")
    """Returns a sample EDI document that is used by a transformer as a guide for processing the EDI data."""

    input_conversion: Optional[InputConversion] = Field(default=UNSET, alias="inputConversion")
    mapping: Optional[MappingModel] = UNSET
    output_conversion: Optional[OutputConversion] = Field(default=UNSET, alias="outputConversion")
    sample_documents: Optional[SampleDocuments] = Field(default=UNSET, alias="sampleDocuments")


class TransformerSummaryDict(TypedDict):
    transformer_id: str
    name: str
    status: StatusOrStr
    created_at: RFC3339DateTime
    modified_at: NotRequired[RFC3339DateTime]
    file_format: NotRequired[FileFormatVariantEmppdpOrStr]
    mapping_template: NotRequired[str]
    edi_type: NotRequired[EdiTypeDict]
    sample_document: NotRequired[str]
    input_conversion: NotRequired[InputConversionDict]
    mapping: NotRequired[MappingModelDict]
    output_conversion: NotRequired[OutputConversionDict]
    sample_documents: NotRequired[SampleDocumentsDict]
