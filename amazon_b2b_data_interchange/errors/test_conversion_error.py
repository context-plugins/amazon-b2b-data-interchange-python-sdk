from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestConversionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestConversionError:
    def map(self, status_code: int, content: bytes) -> TestConversionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_conversion_error_mapper: Final[ErrorMapper[TestConversionErrorBody]] = _TestConversionError()
