"""One internal warning, two cores, three helpdesks: ``python -m ch04.demo``."""

from __future__ import annotations

from collections.abc import Callable

from ch04 import core, named_core
from ch04.desks import AlphaDesk, BetaDesk, GammaDesk

WARNING = "This customer has threatened to sue us. Be careful."


def readers(desk: AlphaDesk) -> str:
    if desk.customer_reads:
        return "staff AND THE CUSTOMER"
    return "staff" if desk.staff_reads else "nobody"


def show(title: str, warn: Callable[[AlphaDesk, str, str], str]) -> None:
    print(title)
    for desk in (AlphaDesk(), BetaDesk(), GammaDesk()):
        result = warn(desk, "T1", WARNING)
        print(f"  {desk.name:6} {result}")
        print(f"  {'':6} read by: {readers(desk)}")


def main() -> None:
    print(f"Internal note: {WARNING}\n")
    show("The core that knows names", named_core.warn)
    show("The core that asks", core.warn)


if __name__ == "__main__":
    main()
