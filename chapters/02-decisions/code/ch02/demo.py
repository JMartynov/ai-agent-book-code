"""Everything in one run: ``python -m ch02.demo``."""

from __future__ import annotations

from textwrap import indent

from ch02 import after, before, boundary, silent_log, speaking_log
from ch02.records import LATER, read_records

CHANGE = """\
from connector_alpha import send_note

send_note("T1", "Look at the host name.")
"""


def report(question: str, findings: list[str]) -> None:
    print(f"  {question} {'NO' if findings else 'yes'}")
    for finding in findings:
        print(indent(finding, "    "))


def main() -> None:
    print("Without a record")
    before.main()
    print("\nWith a record and a check")
    after.main()

    records, later = read_records(), read_records(LATER)
    core_rule = next(r for r in records if r.id == "D-001")
    print("\nAnother change, in a part that knows no helpdesk")
    print(indent(CHANGE, "    "))
    report("Does the change respect D-001?", boundary.refusals(CHANGE, core_rule))
    print("\nThe records of today, and those of a year later")
    report("Are all fields filled in?", silent_log.problems(records + later))
    report("Is each status honest?", speaking_log.status_problems(records + later))
    report("Do old and new records name each other?", speaking_log.link_problems(later))


if __name__ == "__main__":
    main()
