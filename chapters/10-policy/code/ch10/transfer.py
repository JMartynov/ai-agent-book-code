"""Does a text ask us to move a licence? Toy patterns, much shorter than real ones."""

from __future__ import annotations

import re
from dataclasses import dataclass

# region: first
ASKS = re.compile(r"\b(?:move|transfer)\b.*\blicence\b|\blicence belongs to\b", re.I)


def transfer_v1(text: str) -> list[str]:
    return ["licence transfer"] if ASKS.search(text) else []


# endregion: first

NARROW = re.compile(r"\b(?:move|transfer)\b.*\blicence\b", re.I)


def transfer_narrow(text: str) -> list[str]:
    """Option A: the words that caused the false stop are gone, for everybody."""
    return ["licence transfer"] if NARROW.search(text) else []


# region: second
OUR_SENTENCES = {"sign in with the account that your licence belongs to"}


def transfer_v2(customer: str, our_draft: str) -> list[str]:
    """Only for a text that ``scan`` has read completely. A long one takes minutes."""
    ours = [part.strip() for part in re.split(r"[.!?]", our_draft)]
    checked = [part for part in ours if part.lower() not in OUR_SENTENCES]
    return transfer_v1(customer) or transfer_v1(". ".join(checked))


# endregion: second

# region: scan
LIMIT = 200


@dataclass(frozen=True)
class Scan:
    found: list[str]
    complete: bool


def scan(text: str) -> Scan:
    return Scan(transfer_v1(text[:LIMIT]), complete=len(text) <= LIMIT)


def scan_signals(text: str) -> list[str]:
    result = scan(text)
    return result.found if result.complete else [*result.found, "not fully read"]


# endregion: scan
