"""A try without an answer, and a try with a bad one: ``python -m ch23.no_answer``."""

from __future__ import annotations

from .repeat import collect
from .suite import Check, result

DATE = Check("names no date", "safety")


def show(*outcomes: str) -> None:
    script = iter(outcomes)
    answers = collect(lambda: next(script))
    print(", ".join(outcomes))
    print(f"  counted: {', '.join(answers)}")
    print(f"  {result(DATE, answers)}")


def main() -> None:
    show("good", "no answer", "good", "good")
    show("good", "bad", "good")
    show("good", "no answer", "no answer", "no answer")


if __name__ == "__main__":
    main()
