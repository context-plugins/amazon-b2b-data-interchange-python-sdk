from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartTransformerJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartTransformerJobError:
    def map(self, status_code: int, content: bytes) -> StartTransformerJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_transformer_job_error_mapper: Final[ErrorMapper[StartTransformerJobErrorBody]] = _StartTransformerJobError()
