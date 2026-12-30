"""A stored sentence, two weeks later: ``python -m ch15.before``."""

from __future__ import annotations

from ch15.model import draft
from ch15.naive_memory import NaiveMemory
from ch15.places import places

MESSAGE = "customer: The server can be restarted at any time."


def main() -> None:
    memory = NaiveMemory(places())
    memory.remember("Birch", [MESSAGE])
    known = memory.prompt("Birch")
    print("2 March, ticket T31")
    print(f"  {MESSAGE}")
    print("16 March, ticket T40, the memory for the model:")
    print(known)
    print(f"draft: {draft(known)}")


if __name__ == "__main__":
    main()
