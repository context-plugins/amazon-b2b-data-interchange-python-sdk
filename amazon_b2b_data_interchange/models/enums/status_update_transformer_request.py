from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateTransformerRequest(str, Enum):
    """Specifies the transformer's status. You can update the state of the transformer from inactive to active."""

    ACTIVE = "active"
    INACTIVE = "inactive"

    __str__ = str.__str__


StatusUpdateTransformerRequestOrStr: TypeAlias = Annotated[
    StatusUpdateTransformerRequest | str, open_enum_validator(StatusUpdateTransformerRequest)
]
