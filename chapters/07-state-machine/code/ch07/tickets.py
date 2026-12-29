"""Three invented tickets, and two searches: one works, and one is down."""

from __future__ import annotations

FORGOTTEN = "I forgot my password."
REFUND = "Please refund my last invoice."
IMPORT = "The import stops at 40 percent."


def working_search(words: str) -> str:
    return f"an article about {words}"


def broken_search(words: str) -> str:
    raise ConnectionError(words)
