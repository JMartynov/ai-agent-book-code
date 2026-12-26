"""Two gates. Both rate the risk of a conversation, but not the same words."""

from __future__ import annotations

from collections.abc import Sequence

from .play import Message
from .topics import risk


# region: gates
def first(conversation: Sequence[Message]) -> str:
    return risk("\n".join(message.text for message in conversation))


def second(conversation: Sequence[Message]) -> str:
    asked = [message.text for message in conversation if message.who == "customer"]
    return risk("\n".join(asked))


# endregion: gates
