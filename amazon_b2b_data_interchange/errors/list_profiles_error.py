from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProfilesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProfilesError:
    def map(self, status_code: int, content: bytes) -> ListProfilesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_profiles_error_mapper: Final[ErrorMapper[ListProfilesErrorBody]] = _ListProfilesError()
