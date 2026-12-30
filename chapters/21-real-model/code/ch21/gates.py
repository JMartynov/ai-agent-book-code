"""Two gates. Both look for the topic of a conversation, but not in the same words."""

from __future__ import annotations

from collections.abc import Sequence

from ch21.play import Message
from ch21.topics import points


# region: first
def first_gate(conversation: Sequence[Message]) -> str:
    found = points("\n".join(message.text for message in conversation))
    best = max(found, key=lambda topic: found[topic])  # equal: the first in the list
    return best if found[best] else "unknown"


# endregion: first


# region: second
def second_gate(conversation: Sequence[Message]) -> str:
    asked = [message.text for message in conversation if message.who == "customer"]
    found = points("\n".join(asked))
    if found["invoice"]:  # one word is enough, whatever else the text says
        return "invoice"
    return "sign-in" if found["sign-in"] else "unknown"


# endregion: second
