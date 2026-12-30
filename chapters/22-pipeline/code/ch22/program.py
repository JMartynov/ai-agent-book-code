"""The program in small: a note, the part that knows our own notes, and one ticket."""

from __future__ import annotations

from collections.abc import Callable

OLD_LINE = "Draft, check it"
NEW_LINE = "Suggestion of the program, please check"
RUNS_FOR_ONE_TICKET = 3


def note(first_line: str, draft: str) -> str:
    return f"{first_line}\n{draft}"


# region: ours
def is_ours(text: str) -> bool:
    """Part of the connector. It was not changed on Friday."""
    return text.startswith("Draft, check it")


# endregion: ours


def is_ours_repaired(text: str) -> bool:
    """Knows both lines, because open tickets still have old notes."""
    return text.startswith((OLD_LINE, NEW_LINE))


# region: play
def play(first_line: str, ours: Callable[[str], bool]) -> list[str]:
    """One question of a customer. Each change of the ticket starts a run."""
    ticket = ["I cannot log in."]
    answered: list[str] = []
    for _ in range(RUNS_FOR_ONE_TICKET):
        read = [text for text in ticket if not ours(text)]
        if read == answered:
            break  # only our own note is new
        answered = read
        ticket.append(note(first_line, "Please open the login page."))
    return ticket


# endregion: play
