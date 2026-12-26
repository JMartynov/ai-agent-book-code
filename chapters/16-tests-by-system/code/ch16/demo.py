"""The same three parts, tested in two ways."""

from __future__ import annotations

from ch16.example_tests import connector_works, rule_works, tools_work
from ch16.fitting_tests import (
    changed_tools,
    difference,
    leak,
    notes_after_a_lost_answer,
    random_texts,
)
from ch16.rule import new_mask, old_mask
from ch16.tools import NOW, SAVED


def main() -> None:
    print("One example each")
    for name, passed in (
        ("rule", rule_works()),
        ("connector", connector_works()),
        ("tools", tools_work()),
    ):
        print(f"  {name:<10} {'passed' if passed else 'FAILED'}")

    texts = random_texts(2_000, seed=16)
    print("\nA test for the way each part fails")
    print(
        f"  rule       old and new differ for {difference(old_mask, new_mask, texts)!r}"
    )
    print(f"  connector  {notes_after_a_lost_answer()} notes after a lost answer")
    print(f"  tools      changed: {', '.join(changed_tools(SAVED, NOW))}")

    print("\nIs the old rule right?")
    print(f"  a number stays visible in {leak(old_mask, texts)!r}")


if __name__ == "__main__":
    main()
