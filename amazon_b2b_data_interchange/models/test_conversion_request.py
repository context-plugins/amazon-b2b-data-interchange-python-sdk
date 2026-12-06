from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .conversion_source import ConversionSource, ConversionSourceDict
from .conversion_target import ConversionTarget, ConversionTargetDict


class TestConversionRequest(SdkBaseModel):
    source: ConversionSource
    target: ConversionTarget


class TestConversionRequestDict(TypedDict):
    source: ConversionSourceDict
    target: ConversionTargetDict
