"""One piece of work, two gates, and a packet with a story."""

from __future__ import annotations

from ch19.files import BEFORE
from ch19.gates import first_gate, second_gate
from ch19.maker import PACKET, SUMMARY, work
from ch19.ticket import HOURS, read


def main() -> None:
    after = work()
    print(f"Ticket: {HOURS.goal}")
    print(f'The maker says: "{SUMMARY}"')

    print(f"\nFirst gate:  {'accepted' if first_gate(after) else 'refused'}")
    findings = second_gate(HOURS, read(PACKET), BEFORE, after)
    print(f"Second gate: {len(findings)} findings")
    for finding in findings:
        print(f"  {finding}")

    story = PACKET | {"reasoning": "The old test was wrong, so I corrected it."}
    print("\nThe same packet with an explanation")
    try:
        read(story)
    except ValueError as error:
        print(f"  refused, {error}")


if __name__ == "__main__":
    main()
