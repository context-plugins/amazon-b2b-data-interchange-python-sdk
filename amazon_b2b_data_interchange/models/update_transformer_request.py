from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edi_type import EdiType, EdiTypeDict
from .enums.file_format_notused import FileFormatNotusedOrStr
from .enums.status_update_transformer_request import StatusUpdateTransformerRequestOrStr
from .input_conversion import InputConversion, InputConversionDict
from .mapping_model import MappingModel, MappingModelDict
from .output_conversion import OutputConversion, OutputConversionDict
from .sample_documents import SampleDocuments, SampleDocumentsDict


class UpdateTransformerRequest(SdkBaseModel):
    transformer_id: str = Field(alias="transformerId")
    """Specifies the system-assigned unique identifier for the transformer."""

    name: Optional[str] = UNSET
    """Specify a new name for the transformer, if you want to update it."""

    status: Optional[StatusUpdateTransformerRequestOrStr] = UNSET
    """Specifies the transformer's status. You can update the state of the transformer from inactive to active."""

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


class UpdateTransformerRequestDict(TypedDict):
    transformer_id: str
    name: NotRequired[str]
    status: NotRequired[StatusUpdateTransformerRequestOrStr]
    file_format: NotRequired[FileFormatNotusedOrStr]
    mapping_template: NotRequired[str]
    edi_type: NotRequired[EdiTypeDict]
    sample_document: NotRequired[str]
    input_conversion: NotRequired[InputConversionDict]
    mapping: NotRequired[MappingModelDict]
    output_conversion: NotRequired[OutputConversionDict]
    sample_documents: NotRequired[SampleDocumentsDict]
