"""Which words of a text belong to which topic? The same small list for both gates."""

from __future__ import annotations

# region: words
WORDS = {
    "invoice": ("invoice", "licence seat"),
    "sign-in": ("log in", "login page"),
}


def points(text: str) -> dict[str, int]:
    """One point for each word of the list that occurs in the text."""
    return {
        topic: sum(word in text.lower() for word in words)
        for topic, words in WORDS.items()
    }


# endregion: words
