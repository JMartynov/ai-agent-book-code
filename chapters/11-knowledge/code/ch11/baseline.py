"""What does a search do with questions whose answer we know?"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable

from ch11.articles import QUESTIONS


# region: hits
def hits(search: Callable[[str], list[str]]) -> Counter[str]:
    count: Counter[str] = Counter()
    for text, right in QUESTIONS:
        found = search(text)
        first = found[0] if found else None
        if first == right:
            count["right"] += 1
        else:
            count["wrong article" if first else "nothing found"] += 1
    return count


# endregion: hits
