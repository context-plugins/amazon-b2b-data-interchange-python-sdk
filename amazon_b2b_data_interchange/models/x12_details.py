from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.transaction_set import TransactionSetOrStr
from .enums.version import VersionOrStr


class X12Details(SdkBaseModel):
    transaction_set: Optional[TransactionSetOrStr] = Field(default=UNSET, alias="transactionSet")
    """Returns an enumerated type where each value identifies an X12 transaction set. Transaction sets are maintained by
    the X12 Accredited Standards Committee."""

    version: Optional[VersionOrStr] = UNSET
    """Returns the version to use for the specified X12 transaction set."""


class X12DetailsDict(TypedDict):
    transaction_set: NotRequired[TransactionSetOrStr]
    version: NotRequired[VersionOrStr]
