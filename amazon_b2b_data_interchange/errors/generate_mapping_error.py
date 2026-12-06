from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GenerateMappingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GenerateMappingError:
    def map(self, status_code: int, content: bytes) -> GenerateMappingErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


generate_mapping_error_mapper: Final[ErrorMapper[GenerateMappingErrorBody]] = _GenerateMappingError()
