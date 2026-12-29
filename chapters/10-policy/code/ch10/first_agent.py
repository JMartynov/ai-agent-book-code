"""The first version: a correct rule that believes the role from the model."""

from __future__ import annotations

from ch10.roles import role_signals_v1
from ch10.tickets import Answer


# region: handle
def handle(
    answer: Answer, users: tuple[str, ...], notes: list[str], people: list[str]
) -> None:
    if reasons := role_signals_v1(answer.role):
        people.append(", ".join(reasons))
    else:
        notes.append(answer.text.replace("{users}", ", ".join(users)))


# endregion: handle
