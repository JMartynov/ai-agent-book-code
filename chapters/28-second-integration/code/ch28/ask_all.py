"""The new checks meet the connectors as they were: ``python -m ch28.ask_all``."""

from __future__ import annotations

from .checks import CHECKS, verdict
from .desks import FirstAlphaDesk, FirstDeltaDesk, FirstGammaDesk
from .texts import allow_all_signs


def main() -> None:
    allow_all_signs()
    print(f"Alpha: {verdict(FirstAlphaDesk, CHECKS)}")
    print(f"Gamma: {verdict(FirstGammaDesk, CHECKS)}")
    print(f"Delta: {verdict(FirstDeltaDesk, CHECKS)}")


if __name__ == "__main__":
    main()
