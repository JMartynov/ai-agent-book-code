"""Two statements that must hold for every text: ``python -m ch16.always``."""

from __future__ import annotations

from ch16.fitting_tests import damage, leak, random_texts
from ch16.rule import mask, old_mask


def show(found: str | None) -> str:
    return "no text" if found is None else repr(found)


def main() -> None:
    texts = random_texts(2_000, seed=16)
    for name, rule in (("the old rule", old_mask), ("the repaired rule", mask)):
        print(name)
        print(f"  a number stays visible in:  {show(leak(rule, texts))}")
        print(f"  something else is lost in:  {show(damage(rule, texts))}")


if __name__ == "__main__":
    main()
