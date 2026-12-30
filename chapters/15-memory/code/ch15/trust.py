"""Who said it? The answer must survive each rewriting."""

from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum

KNOWN = "WE KNOW"
HEARD = "SOMEBODY WROTE THIS, NOT CHECKED"


class Trust(IntEnum):
    TEAM = 0
    OUTSIDE = 1


@dataclass(frozen=True)
class Text:
    text: str
    trust: Trust
    source: str


def rewrite(texts: list[str]) -> str:
    """Stands in for the model: it shortens, and the speaker is lost."""
    return " ".join(text.split(": ", 1)[-1] for text in texts)


# region: summarise
def summarise(parts: list[Text]) -> Text:
    if not parts:
        raise ValueError("a summary needs its sources")
    least_trusted = max(part.trust for part in parts)
    sources = ", ".join(dict.fromkeys(part.source for part in parts))
    return Text(rewrite([part.text for part in parts]), least_trusted, sources)


# endregion: summarise


# region: prompt
def one_line(note: Text) -> str:
    return "  " + " ".join(f"{note.text} ({note.source})".split())


def prompt(notes: list[Text]) -> str:
    known = [one_line(n) for n in notes if n.trust == Trust.TEAM]
    heard = [one_line(n) for n in notes if n.trust == Trust.OUTSIDE]
    return "\n".join([KNOWN, *known, HEARD, *heard])


# endregion: prompt
