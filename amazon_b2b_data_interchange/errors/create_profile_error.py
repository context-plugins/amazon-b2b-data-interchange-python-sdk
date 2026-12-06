from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateProfileError:
    def map(self, status_code: int, content: bytes) -> CreateProfileErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_profile_error_mapper: Final[ErrorMapper[CreateProfileErrorBody]] = _CreateProfileError()
