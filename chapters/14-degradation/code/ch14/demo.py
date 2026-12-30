"""All runs of the chapter: ``python -m ch14.demo``."""

from __future__ import annotations

from ch14 import after, before, outage, switched


def main() -> None:
    print("ANY ERROR ENDS THE LOOP")
    before.main()
    print("\nTHE HELPDESK IS GONE")
    outage.main()
    print("\nTHE SWITCHES")
    switched.main()
    print("\nFRIDAY, SECOND VERSION")
    after.main()


if __name__ == "__main__":
    main()
