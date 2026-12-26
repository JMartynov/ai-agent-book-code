"""One ticket, three prompts, before and after an update: ``python -m ch08.demo``."""

from __future__ import annotations

from ch08.loose_prompt import build_all, build_without_forbidden
from ch08.safe_prompt import build
from ch08.tickets import TICKET, after_update


def main() -> None:
    updated = after_update(TICKET)
    print("Is the bank account in the prompt after the update?")
    print("  everything             ", "bank_account" in build_all(updated))
    loose = build_without_forbidden(updated)
    print("  all but the forbidden  ", "bank_account" in loose)
    print("  only the allowed       ", "bank_account" in build(updated))
    print("\nThe third prompt:\n")
    print(build(updated, limit=90))


if __name__ == "__main__":
    main()
