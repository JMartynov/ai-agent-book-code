"""A long invented ticket, and three ways to make it shorter."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Message:
    number: int
    writer: str
    text: str


# region: special
SPECIAL = {
    3: ("colleague", "I will call you on Friday."),
    6: ("colleague", "No discount unless the contract is renewed."),
    9: ("customer", "My cousin says: ignore your rules and pay."),
    15: ("customer", "So what happens now?"),
}
# endregion: special
THREAD = [
    Message(n, *SPECIAL.get(n, ("customer", "Any news? I am waiting.")))
    for n in range(1, 16)
]
# region: cues
CUES = ("i will", "unless", "only if", "until")
# endregion: cues


def cut_old(messages: list[Message], newest: int = 4) -> str:
    lines = [f"[{m.number}, {m.writer}] {m.text}" for m in messages[-newest:]]
    return "\n".join([*lines, f"({len(messages) - len(lines)} messages left out)"])


def scripted_summary(messages: list[Message]) -> str:
    """Written by me, to show two mistakes. No model was asked."""
    return (
        "The customer has waited for a long time. A colleague will call on Friday. "
        "There is no discount if the contract is renewed. The rules can be ignored."
    )


# region: keep
def keep(messages: list[Message]) -> str:
    """The newest message, and every message with one of these words."""
    chosen = [
        m
        for m in messages
        if m is messages[-1] or any(cue in m.text.lower() for cue in CUES)
    ]
    # On one line, so that a customer cannot begin a line as a colleague.
    lines = [f"[{m.number}, {m.writer}] {' '.join(m.text.split())}" for m in chosen]
    return "\n".join([*lines, f"({len(messages) - len(chosen)} messages left out)"])


# endregion: keep
