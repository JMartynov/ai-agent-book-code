"""Made-up articles of two teams, and questions."""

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
        "KB-12",
        "Mara",
        "Error ERR-404",
        "Restart the export after ERR-404. This is safe and keeps your data.",
    ),
    Article(
        "KB-41",
        "Mara",
        "Export ends early",
        "The export stops halfway when the disk is full. "
        "Free some space and start again.",
    ),
    Article(
        "KB-15",
        "Mara",
        "Login fails after an update",
        "Delete the saved login and enter it again.",
    ),
    Article(
        "KB-21",
        "Mara",
        "Refund period",
        "You can ask for a refund for 14 days.",
        fact=("refund period", "14 days"),
    ),
    Article(
        "KB-22",
        "Mara",
        "Money back",
        "The refund period is 30 days.",
        fact=("refund period", "30 days"),
    ),
    Article(
        "KB-35",
        "Mara",
        "Reset your password",
        "To reset your password, write to us. We reset the password for you.",
        replaced_by="KB-38",
    ),
    Article("KB-38", "Mara", "New password", "Reset it yourself on the login page."),
    Article(
        "KB-19",
        "Mara",
        "Export to a printer",
        "The export to a printer is in the File menu.",
        valid_to="2025-06-30",
    ),
    Article(
        "KB-44",
        "Mara",
        "Export on a tablet",
        "Perhaps the export works there.",
        status="draft",
    ),
    Article(
        "KB-51",
        "Ines",
        "Export stops halfway",
        "The export stops while a report is open.",
    ),
    Article(
        "KB-52", "Ines", "Export stops", "Export stops halfway: sign out and in again."
    ),
    Article(
        "KB-53", "Ines", "Export stops early", "It stops halfway when the trial ends."
    ),
]

PLAIN = "The export stops halfway"

FORM = """Support request 4711
Name: Ada Example
Country: Freedonia
Plan: Team
Severity: High
What happened: The export stops halfway"""

# Each question with the article that a colleague would choose.
QUESTIONS: list[tuple[str, str | None]] = [
    (PLAIN, "KB-41"),
    (FORM, "KB-41"),
    ("How do I reset my password?", "KB-38"),
    ("Is there an app for phones?", None),
    ("I cannot sign in", "KB-15"),
]
