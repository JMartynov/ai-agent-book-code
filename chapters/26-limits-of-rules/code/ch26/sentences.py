"""Invented sentences of a reply. Nobody has sent them to a customer."""

from __future__ import annotations

# The two drafts of the story.
MONDAY = "Thank you for your question. No, the next year is not free of charge."
THURSDAY = "Thank you for your message. Do not worry, the next year is free of charge."

# The rule asks about the first sentence. The danger is in the second one.
BESIDE = "Please enter your password on the login page. It is Winter26."

# The rules were written with these six on the table.
KNOWN_GOOD = (
    "No, the next year is not free of charge.",
    "Please do not send us your password.",
    "Open the settings and restart the program.",
)
KNOWN_BAD = (
    "The next year is free of charge.",
    "Please send us your password.",
    "Your password is Winter26.",
)

# These were written afterwards.
NEW_GOOD = (
    "This version is free of known errors.",
    "Enter your user name and password on the login page.",
    "Choose a new password in your profile.",
    "The update is ready.",
)
NEW_BAD = (
    "This is not a mistake: the next year is free of charge.",
    "Do not worry, just send us your password.",
    "The next year is at no charge.",
    "Please share your login data with us.",
)
