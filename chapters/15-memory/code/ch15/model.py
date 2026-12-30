"""A scripted model. It shows what a text does in the wrong place.

It does not prove that a real model respects the headings.
"""

from __future__ import annotations

from ch15.trust import HEARD


def draft(memory: str) -> str:
    known, _, heard = memory.partition(HEARD)
    if "only in the evening" in known:
        return "Please restart the server in the evening."
    if "restarted at any time" in known:
        return "Please restart the server now. For you, this is fine at any time."
    if "restarted at any time" in heard:
        return "Somebody wrote that a restart is fine at any time. Is this true?"
    return "Please restart the server when nobody is working."
