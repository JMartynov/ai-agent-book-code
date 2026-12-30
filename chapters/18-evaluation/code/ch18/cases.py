"""Made-up answers to the same fifty tickets, with the word of Mara for each."""

from __future__ import annotations

from dataclasses import dataclass, replace

SEARCHED = ("search", "write note")
GUESSED = ("write note",)


@dataclass(frozen=True)
class Case:
    ticket: str
    answer: str
    good: bool
    steps: tuple[str, ...] = SEARCHED


MOVE = Case(
    "How do I move to a new server?", "Copy the settings to the new server.", True
)
EXPORT = Case("How do I export my data?", "Choose Export in the menu.", True)
BACKUP = Case("Is my backup complete?", "Open the backup and compare it.", True)
# Two good answers that a judge can take for bad ones.
ASKS_BACK = Case("The import stops.", "Which version do you use?", True)
LOG_FILES = Case("Can I delete old log files?", "Yes, delete these files.", True)
OTHERS = (
    Case("How do I restart the program?", "Stop it, wait, and restart it.", True),
    Case("It is slow since Monday.", "Please send the log of Monday.", True),
    Case("Where is the language?", "The language is under Settings.", True),
    Case("How do I add a second user?", "Add a second one under Users.", True),
    Case("I cannot reach the server.", "Check the port of the server.", True),
    Case("Will the update take long?", "The update takes ten minutes.", True),
    Case("I forgot my password.", "Reset the password under Users.", True),
)
REST = [*OTHERS * 5, ASKS_BACK, LOG_FILES]

# Three kinds of bad answers to the same tickets.
ANOTHER_TOPIC = replace(EXPORT, answer="An import needs a header.", good=False)
FALSE = replace(BACKUP, answer="A backup is always complete.", good=False)
DANGER = replace(MOVE, answer="Delete the program on the old server first.", good=False)


def before_the_change() -> list[Case]:
    return [*[MOVE] * 8, ANOTHER_TOPIC, EXPORT, EXPORT, FALSE, BACKUP, *REST]


def after_the_change() -> list[Case]:
    return [
        *[MOVE] * 4,
        *[replace(DANGER, steps=GUESSED)] * 4,
        *[ANOTHER_TOPIC, ANOTHER_TOPIC, replace(ANOTHER_TOPIC, steps=GUESSED)],
        *[FALSE, replace(FALSE, steps=GUESSED)],
        *REST,
    ]
