from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class X12ControlNumbers(SdkBaseModel):
    starting_interchange_control_number: Optional[int] = Field(default=UNSET, alias="startingInterchangeControlNumber")
    """Specifies the starting interchange control number (ISA13) to use for X12 EDI generation. This number is
    incremented for each new interchange. For the ISA (interchange) envelope, Amazon Web Services B2B Data Interchange
    generates an interchange control number that is unique for the ISA05 and ISA06 (sender) &amp; ISA07 and ISA08
    (receiver) combination."""

    starting_functional_group_control_number: Optional[int] = Field(
        default=UNSET, alias="startingFunctionalGroupControlNumber"
    )
    """Specifies the starting functional group control number (GS06) to use for X12 EDI generation. This number is
    incremented for each new functional group. For the GS (functional group) envelope, Amazon Web Services B2B Data
    Interchange generates a functional group control number that is unique to the sender ID, receiver ID, and functional
    identifier code combination."""

    starting_transaction_set_control_number: Optional[int] = Field(
        default=UNSET, alias="startingTransactionSetControlNumber"
    )
    """Specifies the starting transaction set control number (ST02) to use for X12 EDI generation. This number is
    incremented for each new transaction set."""


class X12ControlNumbersDict(TypedDict):
    starting_interchange_control_number: NotRequired[int]
    starting_functional_group_control_number: NotRequired[int]
    starting_transaction_set_control_number: NotRequired[int]
