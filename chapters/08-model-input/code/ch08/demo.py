"""One ticket, three prompts, before and after an update: ``python -m ch08.demo``."""

from __future__ import annotations

from ch08.loose_prompt import build_all, build_without_forbidden
from ch08.safe_prompt import build
from ch08.tickets import ACCOUNT, TICKET, after_update


def main() -> None:
    updated = after_update(TICKET)
    print("Is the bank account in the prompt after the update?")
    print("  everything             ", ACCOUNT in build_all(updated))
    print("  all but the forbidden  ", ACCOUNT in build_without_forbidden(updated))
    print("  only the allowed       ", ACCOUNT in build(updated))
    print("\nThe third prompt:\n")
    print(build(updated, limit=90))


if __name__ == "__main__":
    main()
