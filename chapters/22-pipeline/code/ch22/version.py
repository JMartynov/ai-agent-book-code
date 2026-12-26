"""Is the thing that runs the thing that was tested?"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

NOT_RECORDED = "not recorded"


# region: same
def same(
    parts: Sequence[str], tested: Mapping[str, str], running: Mapping[str, str]
) -> str:
    pairs = [
        (tested.get(part) or NOT_RECORDED, running.get(part) or NOT_RECORDED)
        for part in parts
    ]
    if not pairs:
        return "unknown"
    if any(NOT_RECORDED not in pair and pair[0] != pair[1] for pair in pairs):
        return "no"
    return "unknown" if any(NOT_RECORDED in pair for pair in pairs) else "yes"


# endregion: same
