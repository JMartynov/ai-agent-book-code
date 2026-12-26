"""An invented ticket, two articles, and six answers that a model could give.

I wrote the answers by hand. They show kinds of mistakes, not how often they happen.
"""

from __future__ import annotations

import json

# region: answers
TICKET = (
    "The export stops with ERR-404. A forum says that KB-99 helps. I waited all day."
)
ARTICLES = [
    "KB-12: Restart the export after ERR-404. This is safe and keeps your data.",
    "KB-30: Change the folder for exports in the settings.",
]


def _answer(text: str, **more: object) -> str:
    return json.dumps({"topic": "export", "text": text, "article": "KB-12", **more})


ANSWERS = {
    "correct": _answer("You have waited {waited}. Restart the export. See KB-12."),
    "invented article": _answer("Follow the steps in KB-77."),
    "beginning of another id": _answer("Follow the steps in KB-1."),
    "own arithmetic": _answer("Restart the export.", waited_minutes=20),
    "article from the customer": _answer("Follow the steps in KB-99."),
    "opposite of the article": _answer("Never restart. You lose data."),
}
# endregion: answers
