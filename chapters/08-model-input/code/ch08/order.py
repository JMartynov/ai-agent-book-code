"""Two correct steps in two orders: ``python -m ch08.order``."""

from __future__ import annotations

from ch08.safe_prompt import cut, mask
from ch08.tickets import TICKET


def main() -> None:
    text = TICKET["text"]
    print(f"cut, then mask:  {mask(cut(text, 22))}")
    print(f"mask, then cut:  {cut(mask(text), 22)}")


if __name__ == "__main__":
    main()
