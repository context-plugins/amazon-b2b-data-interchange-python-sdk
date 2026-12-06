from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPartnershipsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPartnershipsError:
    def map(self, status_code: int, content: bytes) -> ListPartnershipsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_partnerships_error_mapper: Final[ErrorMapper[ListPartnershipsErrorBody]] = _ListPartnershipsError()
