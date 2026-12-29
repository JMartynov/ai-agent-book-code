"""Three cheap checks on twenty invented tickets. Not in the chapter."""

from __future__ import annotations

import re
from dataclasses import dataclass

from ch03.gate import Evidence

#: Text of a support ticket, and the article that a person would send.
SAMPLE = [
    ("I forgot my password", "password"),
    ("Password reset mail never arrives", "password"),
    ("Please reset my password", "password"),
    ("My account is locked after three wrong passwords", "password"),
    ("The program cannot connect to the server", "connect"),
    ("Connect fails since this morning", "connect"),
    ("Timeout when I connect from home", "connect"),
    ("Server not found", "connect"),
    ("How do I export a table to a file?", "export"),
    ("Export stops at 1000 rows", "export"),
    ("The exported file is empty", "export"),
    ("I need the table as a spreadsheet", "export"),
    ("Where is my invoice?", "invoice"),
    ("Invoice has the old address", "invoice"),
    ("Please send the invoice again", "invoice"),
    ("Can I pay by bank transfer?", "invoice"),
    ("Install fails with an error", "install"),
    ("Install on a second computer", "install"),
    ("Which version do I install?", "install"),
    ("The new version does not start", "install"),
]

#: The plain script: one word, one answer.
RULES = {"password": "password"}


@dataclass(frozen=True)
class Helpdesk:
    name: str
    articles: dict[str, str]
    internal_notes: bool | None


GOOD_ARTICLES = {
    "password": "Reset a forgotten password, unlock a locked account",
    "connect": "Connect to a server, host name, timeout",
    "export": "Export a table to a file, limits, formats",
    "invoice": "Invoice, change the address, get a copy",
    "install": "Install the program, versions, requirements",
}
POOR_ARTICLES = {
    "password": "Access management handbook",
    "connect": "Network topics, part 2",
    "export": "Working with a table",
    "invoice": "Commercial topics, invoice",
    "install": "Release notes",
}
HELPDESKS = [
    Helpdesk("Helpdesk A", GOOD_ARTICLES, internal_notes=True),
    Helpdesk("Helpdesk B", POOR_ARTICLES, internal_notes=True),
    Helpdesk("Helpdesk C", GOOD_ARTICLES, internal_notes=False),
    Helpdesk("Helpdesk D", GOOD_ARTICLES, internal_notes=None),
]


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{4,}", text.lower()))


def best_article(ticket: str, articles: dict[str, str]) -> str | None:
    """The article that shares most words with the ticket. No model is involved."""
    shared = {name: len(words(ticket) & words(a)) for name, a in articles.items()}
    best = max(shared, key=lambda name: shared[name])
    return best if shared[best] else None


# region: look
def look_at(desk: Helpdesk) -> Evidence:
    by_rule = [
        any(word in words(text) and RULES[word] == right for word in RULES)
        for text, right in SAMPLE
    ]
    by_search = [best_article(text, desk.articles) == right for text, right in SAMPLE]
    return Evidence(sum(by_rule), sum(by_search), desk.internal_notes)


# endregion: look
