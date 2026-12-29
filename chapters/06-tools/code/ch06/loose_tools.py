"""The first set: functions that were already there, offered to the model."""

from __future__ import annotations

from ch06.guides import TOPICS, find

NOTES: list[str] = []


# region: tools
def search(customer: str, words: str) -> str:
    """Searches the guides of a customer."""
    return "\n".join(find(customer, words))


def write_note(topic: str, text: str) -> str:
    """Writes an internal note."""
    if topic not in TOPICS:
        return "ERROR: invalid topic"
    NOTES.append(f"[{topic}] {text}")
    return "OK"


# endregion: tools

TOOLS = {"search": search, "write_note": write_note}
