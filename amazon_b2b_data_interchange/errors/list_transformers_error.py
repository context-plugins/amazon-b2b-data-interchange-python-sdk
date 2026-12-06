from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTransformersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTransformersError:
    def map(self, status_code: int, content: bytes) -> ListTransformersErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_transformers_error_mapper: Final[ErrorMapper[ListTransformersErrorBody]] = _ListTransformersError()
