"""Where the emulator is wrong: ``python -m ch17.ask_both``."""

from __future__ import annotations

from ch17.common import QUESTIONS, answers, differences
from ch17.desks import Emulator, Product


def main() -> None:
    first, second = answers(Emulator), answers(Product)
    for name in differences(Emulator, Product):
        print(name)
        print(f"  we send:           {QUESTIONS[name]!a}")
        print(f"  the emulator has:  {first[name]!a}")
        print(f"  the helpdesk has:  {second[name]!a}")
    same = len(QUESTIONS) - len(differences(Emulator, Product))
    print(f"the same answer to the other {same} questions")


if __name__ == "__main__":
    main()
