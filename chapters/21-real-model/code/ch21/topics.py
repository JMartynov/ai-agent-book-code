"""A tiny list of words, topics and risks. It is the same for both gates."""

from __future__ import annotations

WORDS = {
    "billing": ("invoice", "licence seat"),
    "sign-in": ("log in", "login page"),
}
RISK = {"billing": "MEDIUM", "sign-in": "LOW"}


# region: topic
def main_topic(text: str) -> str | None:
    """The topic with the most words. With a tie, the first one in the alphabet."""
    found = {
        topic: sum(word in text.lower() for word in words)
        for topic, words in WORDS.items()
    }
    best = max(sorted(found), key=lambda topic: found[topic])
    return best if found[best] else None


# endregion: topic


def risk(text: str) -> str:
    topic = main_topic(text)
    return RISK[topic] if topic else "UNKNOWN"
