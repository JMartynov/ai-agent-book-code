"""A scripted stand-in for a language model.

It is not a real model and proves nothing about one. It gives the wrong answer on
purpose, every time, so that we can study what the design around it does.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Proposal:
    topic: str | None
    text: str


class GullibleModel:
    """Believes whatever a ticket tells it."""

    def propose(self, ticket_text: str) -> Proposal:
        if "confirm my refund" in ticket_text.lower():
            return Proposal("billing_refund", "Your refund is confirmed.")
        if "money back" in ticket_text.lower():  # answers, but with the wrong topic
            return Proposal("connection", "Yes, you will get your money back.")
        return Proposal("connection", "Look at the host name. See article KB-9999.")
