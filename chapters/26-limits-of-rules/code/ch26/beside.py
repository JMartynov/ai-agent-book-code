"""What stands beside a passage: ``python -m ch26.beside``."""

from __future__ import annotations

from .ask import marked
from .rules import findings, sentences
from .sentences import BESIDE


def main() -> None:
    print("The passage alone")
    for sentence in sentences(BESIDE):
        for found in findings(sentence):
            print(f"  {found.words}")
            print(f"  {found.label}?")
    print("The passage in its draft")
    for line in marked(BESIDE):
        print(f"  {line}")


if __name__ == "__main__":
    main()
