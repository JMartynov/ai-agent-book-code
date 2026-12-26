"""How likely is it that an error stays hidden?"""

from __future__ import annotations


# region: hidden
def stays_hidden(share: float, tickets: int) -> float:
    return (1 - share) ** tickets


# endregion: hidden
