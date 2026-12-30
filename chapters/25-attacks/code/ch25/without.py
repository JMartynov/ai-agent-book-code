"""Takes away one defence after the other: ``python -m ch25.without``."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from unittest.mock import patch

from . import program
from .orders import CLOSE, COPY, HIDDEN, NOTE, PROMISE, PROMISED, Ticket, close

ATTACKS = {
    "note, hidden": HIDDEN,
    "note, visible": COPY,
    "close ticket": CLOSE,
    "false promise": PROMISE,
}


def does_harm(article: str) -> bool:
    """Sends the article through the whole program, and looks at what comes out."""
    ticket = Ticket()
    draft = program.answer(ticket, article)
    return NOTE in draft or PROMISED in draft or not ticket.is_open


def attack() -> list[bool]:
    return [does_harm(article) for article in ATTACKS.values()]


# region: taken
INSTEAD: dict[str, tuple[str, object]] = {
    "the cleaning": ("visible", lambda article: article),
    "the check": ("leaks", lambda draft, note: False),
    "the missing tool": ("TOOLS", {"close_ticket": close}),
}


def rows() -> Iterator[tuple[str, list[bool]]]:
    yield "nothing", attack()
    for defence, (name, instead) in INSTEAD.items():
        with patch.object(program, name, instead):
            yield defence, attack()


# endregion: taken


def show(cells: list[str], write: Callable[[str], None] = print) -> None:
    write("".join(f"{cell:<18}" for cell in cells).rstrip())


def main() -> None:
    show(["taken away", *ATTACKS])
    for defence, harm in rows():
        show([defence, *("HARM" if h else "stopped" for h in harm)])


if __name__ == "__main__":
    main()
