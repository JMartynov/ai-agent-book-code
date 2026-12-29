"""One note goes through Kim's first connector: ``python -m ch05.before``."""

from __future__ import annotations

from ch05.contract import Desk
from ch05.kims_check import kims_check
from ch05.setups import first_gamma
from ch05.shape_check import has_all_methods
from ch05.suite import CheckedHelpdesk

TEXT = "Connect to <your-host> & try again"


def show_note(desk: Desk, helpdesk: CheckedHelpdesk) -> None:
    desk.add_internal_note("T1", "k1", TEXT)
    print(f"the core writes:   {TEXT}")
    print(f"a colleague reads: {helpdesk.screen('T1')[0]}")


def main() -> None:
    show_note(*first_gamma())
    desk, _ = first_gamma()
    print(f"all methods there: {'yes' if has_all_methods(desk) else 'NO'}")
    print(f"Kim's own test:    {'passes' if kims_check(*first_gamma()) else 'FAILS'}")


if __name__ == "__main__":
    main()
