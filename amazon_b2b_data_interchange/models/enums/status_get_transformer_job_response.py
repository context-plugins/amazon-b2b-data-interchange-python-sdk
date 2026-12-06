from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetTransformerJobResponse(str, Enum):
    """Returns the current state of the transformer job, either running, succeeded, or failed."""

    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    __str__ = str.__str__


StatusGetTransformerJobResponseOrStr: TypeAlias = Annotated[
    StatusGetTransformerJobResponse | str, open_enum_validator(StatusGetTransformerJobResponse)
]
