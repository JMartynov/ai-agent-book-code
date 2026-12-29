"""Kim's change without a record: ``python -m ch02.before``."""

from __future__ import annotations

from ch02 import kims_change
from ch02.desk import FakeHelpdesk
from ch02.kims_change import DRAFT, TICKETS, KimsDesk


def main() -> None:
    helpdesk = FakeHelpdesk(TICKETS)
    kims_change.handle("T3", KimsDesk(helpdesk), DRAFT)
    old = "passes" if kims_change.old_test_passes(helpdesk) else "FAILS"
    new = "passes" if kims_change.kims_test_passes(helpdesk) else "FAILS"
    print(f"T3  {helpdesk.get('T3')}")
    print(f"  the old test:          {old}")
    print(f"  the test, corrected:   {new}")
    for _, text in helpdesk.sent_to_customer:
        print(f"  sent to the customer:  {text}")


if __name__ == "__main__":
    main()
