from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class X12InterchangeControlHeaders(SdkBaseModel):
    sender_id_qualifier: Optional[str] = Field(default=UNSET, alias="senderIdQualifier")
    """Located at position ISA-05 in the header. Qualifier for the sender ID. Together, the ID and qualifier uniquely
    identify the sending trading partner."""

    sender_id: Optional[str] = Field(default=UNSET, alias="senderId")
    """Located at position ISA-06 in the header. This value (along with the senderIdQualifier) identifies the sender of
    the interchange."""

    receiver_id_qualifier: Optional[str] = Field(default=UNSET, alias="receiverIdQualifier")
    """Located at position ISA-07 in the header. Qualifier for the receiver ID. Together, the ID and qualifier uniquely
    identify the receiving trading partner."""

    receiver_id: Optional[str] = Field(default=UNSET, alias="receiverId")
    """Located at position ISA-08 in the header. This value (along with the receiverIdQualifier) identifies the intended
    recipient of the interchange."""

    repetition_separator: Optional[str] = Field(default=UNSET, alias="repetitionSeparator")
    """Located at position ISA-11 in the header. This string makes it easier when you need to group similar adjacent
    element values together without using extra segments. This parameter is only honored for version greater than 401
    (VERSION_4010 and higher). For versions less than 401, this field is called StandardsId, in which case our service
    sets the value to U."""

    acknowledgment_requested_code: Optional[str] = Field(default=UNSET, alias="acknowledgmentRequestedCode")
    """Located at position ISA-14 in the header. The value "1" indicates that the sender is requesting an interchange
    acknowledgment at receipt of the interchange. The value "0" is used otherwise."""

    usage_indicator_code: Optional[str] = Field(default=UNSET, alias="usageIndicatorCode")
    """Located at position ISA-15 in the header. Specifies how this interchange is being used: T indicates this
    interchange is for testing. P indicates this interchange is for production. I indicates this interchange is
    informational."""


class X12InterchangeControlHeadersDict(TypedDict):
    sender_id_qualifier: NotRequired[str]
    sender_id: NotRequired[str]
    receiver_id_qualifier: NotRequired[str]
    receiver_id: NotRequired[str]
    repetition_separator: NotRequired[str]
    acknowledgment_requested_code: NotRequired[str]
    usage_indicator_code: NotRequired[str]
