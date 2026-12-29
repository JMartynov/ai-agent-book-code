"""Guards the decision that the core knows no helpdesk.

It searches for names. It cannot find an assumption that is written without one.
"""

from __future__ import annotations

import re


# region: names
def names_in(source: str, helpdesks: list[str]) -> list[str]:
    names = re.compile("|".join(map(re.escape, helpdesks)), re.IGNORECASE)
    return [
        f"Line {number} names a helpdesk: {line.strip()}\n"
        "The core asks what a helpdesk can do, never which one it is.\n"
        "Why: the next helpdesk has another name.\n"
        "Move the difference into the connector, or ask for a capability."
        for number, line in enumerate(source.splitlines(), 1)
        if names.search(line)
    ]


# endregion: names
