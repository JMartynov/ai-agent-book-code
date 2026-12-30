"""The same questions to the next version: ``python -m ch17.next_version``."""

from __future__ import annotations

from ch17.common import surprises
from ch17.desks import NextProduct, Product, TaughtEmulator


def main() -> None:
    for name, helpdesk in (("in use", Product), ("next", NextProduct)):
        found = surprises(TaughtEmulator, helpdesk)
        print(f"the version {name + ':':<8} {', '.join(found) or 'nothing new'}")


if __name__ == "__main__":
    main()
