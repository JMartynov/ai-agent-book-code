"""What the model reads about its tools: the last release, and now."""

from __future__ import annotations

Tools = dict[str, str]

SAVED: Tools = {
    "search(words)": "Searches the guides for the customer of this ticket.",
    "write_note(topic, text)": "Writes an internal note. Customers never see it.",
}

NOW: Tools = {
    "search(words)": "Searches the guides for the customer of this ticket.",
    "write_note(topic, text)": "Writes an internal note.",
}
