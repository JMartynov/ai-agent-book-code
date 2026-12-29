"""All runs of the chapter: ``python -m ch08.demo``."""

from __future__ import annotations

from ch08 import after, before, order, thread_demo


def main() -> None:
    print("EVERYTHING BUT THE FORBIDDEN FIELDS")
    before.main()
    print("\nONE TEXT, TWO STEPS, TWO ORDERS")
    order.main()
    print("\nA LONG TICKET")
    thread_demo.main()
    print("\nONLY THE ALLOWED FIELDS")
    after.main()


if __name__ == "__main__":
    main()
