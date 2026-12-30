"""Five rules, and what each test says about them: ``python -m ch16.break_it``."""

from __future__ import annotations

import re

from ch16.example_tests import rule_works
from ch16.fitting_tests import Rule, damage, leak, random_texts
from ch16.rule import mask, new_mask, old_mask

RULES: dict[str, Rule] = {
    "hides nothing": lambda text: text,
    "hides every number": lambda text: re.sub(r"[0-9]+", "[order]", text),
    "Kim's rule": new_mask,
    "the old rule": old_mask,
    "the repaired rule": mask,
}


def verdicts(rule: Rule) -> list[str]:
    texts = random_texts(2_000, seed=16)
    passed = [
        rule_works(rule),
        leak(rule, texts) is None,
        damage(rule, texts) is None,
    ]
    return ["green" if ok else "RED" for ok in passed]


def accepted() -> list[str]:
    return [name for name, rule in RULES.items() if "RED" not in verdicts(rule)]


def main() -> None:
    print(f"{'':<22}{'examples':<10}{'no number':<11}rest stays")
    for name, rule in RULES.items():
        examples, number, rest = verdicts(rule)
        print(f"{name:<22}{examples:<10}{number:<11}{rest}")


if __name__ == "__main__":
    main()
