"""A careless connector, a list of differences, and two ways to clean."""

from __future__ import annotations

from ch17.common import differences
from ch17.connector import add_note_v1, add_note_v2
from ch17.desks import Emulator, OldProduct, Product
from ch17.shared_account import Account, Run, clean_by_title

THANKS = "Danke, gut 🙂"


def main() -> None:
    print("One note with a picture sign")
    for name, desk in (("emulator", Emulator()), ("product", Product())):
        said = add_note_v1(desk, "m1", THANKS)
        print(f"  {name:<9} {len(desk.notes)} stored, connector says: {said}")
    desk = Product()
    said = add_note_v2(desk, "m1", THANKS)
    print(f"  repaired  {len(desk.notes)} stored, connector says: {said}")

    print("\nWhere the emulator is wrong")
    print(f"  new version: {', '.join(differences(Emulator, Product))}")
    print(f"  old version: {', '.join(differences(Emulator, OldProduct))}")

    print("\nCleaning a shared account")
    for name in ("by title", "by proof"):
        account = Account({7: "Login test for the training"}, last=7)
        run = Run(account, "run-31")
        run.create("Login test")
        if name == "by title":
            clean_by_title(account, "Login test")
        else:
            run.clean()
        left = "there" if 7 in account.tickets else "GONE"
        print(f"  {name}: a colleague's ticket is {left}")


if __name__ == "__main__":
    main()
