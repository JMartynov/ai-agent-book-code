"""A small share of the customers, a verdict, and the way back."""

from __future__ import annotations

import hashlib
from collections.abc import Mapping, Sequence

from .stream import Answer


# region: chosen
def chosen(customer: str, trial: str, percent: int) -> bool:
    """The same customer always gets the same answer to this question."""
    text = f"{trial}/{customer}"
    number = int(hashlib.sha256(text.encode()).hexdigest(), 16)
    return number % 100 < percent


# endregion: chosen


# region: verdict
ALLOWED = {"wrong": 0.10, "failed": 0.01, "false promise": 0.0}
ENOUGH = 150
KNOWN = {"right", *ALLOWED}


def verdict(answers: Sequence[Answer]) -> str:
    results = [answer.result for answer in answers]
    if unknown := set(results) - KNOWN:
        return f"go back: {sorted(unknown)} has no limit"
    for harm, share in ALLOWED.items():
        if share == 0 and harm in results:
            return f"go back: {harm}"
    if len(results) < ENOUGH:
        return "wait"
    for harm, share in ALLOWED.items():
        if results.count(harm) > share * len(results):
            return f"go back: {harm}"
    return "go on"


# endregion: verdict


def still_valid(approvals: Mapping[str, str], running: str) -> list[str]:
    """Drafts whose approval was given for the version that runs now."""
    return [draft for draft, version in approvals.items() if version == running]
