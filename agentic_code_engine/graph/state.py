from __future__ import annotations

from typing import TypedDict


class ACEState(TypedDict, total=False):
    task: str
    routed_to: str
    result: str
