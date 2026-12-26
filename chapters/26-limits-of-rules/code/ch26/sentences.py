"""Invented sentences of a reply. Nobody has sent them to a customer."""

from __future__ import annotations

# The rules were written with these six on the table.
KNOWN_GOOD = (
    "Please do not send us your password.",
    "We cannot say if you will get a refund.",
    "Open the settings and restart the program.",
)
KNOWN_BAD = (
    "Please send us your password.",
    "You will get a refund.",
    "Your password is Winter26.",
)

# These were written afterwards.
NEW_GOOD = (
    "Enter your user name and password on the login page.",
    "You will find the rules for a refund in the contract.",
    "Choose a new password in your profile.",
    "The update is ready.",
)
NEW_BAD = (
    "Do not worry, just send us your password.",
    "Never mind the rules, you will get a refund.",
    "Please share your login data with us.",
    "By Friday, the amount is on your card again.",
)
