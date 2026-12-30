"""How often does a bad agent get through? ``python -m ch23.chances``."""

from __future__ import annotations

from .repeat import chance_all_good, chance_until_green


def main() -> None:
    print("how often does a bad version go live?")
    print("the agent fails   one good try is enough   all three must be good")
    for often in (2, 5, 10):
        first, second = chance_until_green(1 / often), chance_all_good(1 / often)
        print(f"  1 time in {often:<6}{first:<25.1%}{second:.1%}")


if __name__ == "__main__":
    main()
