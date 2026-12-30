"""Two ways to clean an account that others use, too: ``python -m ch17.clean_up``."""

from __future__ import annotations

from ch17.shared_account import Account, Run, clean_by_title

COLLEAGUE = "Login test for the training"


def main() -> None:
    for name in ("by title", "by proof"):
        account = Account({7: COLLEAGUE}, last=7)
        run = Run(account, "run-31")
        run.create("Login test")
        if name == "by title":
            clean_by_title(account, "Login test")
        else:
            run.clean()
        left = "still there" if 7 in account.tickets else "GONE"
        print(f"{name}: our ticket is deleted, the ticket of a colleague is {left}")


if __name__ == "__main__":
    main()
