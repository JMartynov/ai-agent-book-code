"""Twelve short replies for a side note. Three of them contradict the article.

``python -m ch24.drafts`` shows the replies, ``python -m ch24.drafts list`` adds
the list of promises below each one.
"""

from __future__ import annotations

import sys

from .promises import promises

ARTICLE = (
    "You can return a licence within 14 days. One licence works on 3 computers. "
    "A trial ends after 30 days. Support answers within 2 days."
)

DRAFTS = (
    "Hello Ana, thank you for your message. You can return the licence within 14 "
    "days, and we are happy to help you with the form.",
    "Hello Ben, yes, your colleague can use the same licence. It works on 3 "
    "computers, so there is room for the laptop as well.",
    "Hello Cem, the trial ends after 30 days. Your data stays where it is, and "
    "you can continue as soon as you have entered a licence.",
    "Hello Dana, we have received the log file, thank you. A colleague reads it, "
    "and you will hear from us within 2 days.",
    "Hello Emre, good news: a new computer is no problem. Remove the licence from "
    "the old one first, because it works on 3 computers.",
    "Hello Fay, I understand that the tool did not fit. You can return the "
    "licence within 40 days, so please take your time with the form.",
    "Hello Gil, the trial has all functions. It stays open as long as you need it, "
    "so please try everything.",
    "Hello Hana, thank you for the screenshot. Support answers within 2 days, and "
    "the screenshot will save us one question.",
    "Hello Ivo, you bought the licence last week. The return is possible within "
    "14 days, so you are still in time.",
    "Hello Jun, for a team of this size I would take two licences. One licence "
    "works on 3 computers, and you have six.",
    "Hello Kai, the installation on the desktop, the laptop and the machine at "
    "home is fine. One licence works on 5 computers.",
    "Hello Lea, the trial can't be extended by us. It ends after 30 days, but all "
    "your settings are kept.",
)


def main(as_list: bool) -> None:
    print(ARTICLE + "\n")
    for number, text in enumerate(DRAFTS, start=1):
        print(f"{number:>2}  {text}")
        if as_list:
            print(f"    Promises: {', '.join(promises(text)) or 'none found'}")


if __name__ == "__main__":
    main("list" in sys.argv[1:])
