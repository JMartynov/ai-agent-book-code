"""Made-up articles and questions."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    id: str
    team: str
    title: str
    body: str
    status: str = "approved"
    valid_to: str = "9999-12-31"
    replaced_by: str | None = None
    fact: tuple[str, str] | None = None


ARTICLES = [
    Article(
        "S1",
        "support",
        "Export ends early",
        "The export stops halfway when the "
        "disk is full. Free some space and start again.",
    ),
    Article(
        "S2",
        "support",
        "Login fails after an update",
        "Delete the saved login and enter it again.",
    ),
    Article(
        "S3",
        "support",
        "Refund period",
        "You can ask for a refund for 14 days.",
        fact=("refund period", "14 days"),
    ),
    Article(
        "S4",
        "support",
        "Money back",
        "The refund period is 30 days.",
        fact=("refund period", "30 days"),
    ),
    Article(
        "S5",
        "support",
        "Reset your password",
        "To reset your password, write to us. We reset the password for you.",
        replaced_by="S6",
    ),
    Article("S6", "support", "New password", "Reset it yourself on the login page."),
    Article(
        "S7",
        "support",
        "Export to a printer",
        "The export to a printer is in the File menu.",
        valid_to="2025-06-30",
    ),
    Article(
        "S8",
        "support",
        "Export on a tablet",
        "Perhaps the export works there.",
        status="draft",
    ),
    Article("B1", "billing", "Export stops", "The export stops halfway: invoice list."),
    Article("B2", "billing", "Export stops halfway", "Export stops: tax report."),
    Article("B3", "billing", "Export stops", "Export stops halfway: price list."),
]

FORM = """Support request 4711
Name: Ada Example
Country: Freedonia
Plan: Team
Severity: High
What happened: The export stops halfway"""

# Each question with the article that a colleague would choose.
QUESTIONS: list[tuple[str, str | None]] = [
    (FORM, "S1"),
    ("The export stops halfway", "S1"),
    ("How do I reset my password?", "S6"),
    ("Is there an app for phones?", None),
    ("I cannot sign in", "S2"),
]
