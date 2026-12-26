"""What the model reads about our tools: the last release, and now."""

from __future__ import annotations

Tools = dict[str, str]

SAVED: Tools = {
    "find_ticket(ticket_id)": "Finds a ticket by its number.",
    "add_note(ticket_id, text)": "Adds an internal note. The customer can't see it.",
}

NOW: Tools = {
    "find_ticket(ticket_id)": "Finds a ticket by its number.",
    "add_note(ticket_id, text)": "Adds an internal note.",
}
