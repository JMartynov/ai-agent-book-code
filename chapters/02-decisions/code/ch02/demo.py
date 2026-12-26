"""One change, two projects: ``python -m ch02.demo``."""

from __future__ import annotations

from textwrap import indent

from ch02 import boundary, silent_log, speaking_log
from ch02.records import read_records

CHANGE = """\
from connector_alpha import send_note

send_note("T1", "Look at the host name.")
"""


def report(question: str, findings: list[str]) -> None:
    print(f"  {question} {'NO' if findings else 'yes'}")
    for finding in findings:
        print(indent(finding, "    "))


def main() -> None:
    records = read_records()
    core_rule = next(r for r in records if r.id == "D-001")
    disorder = speaking_log.status_problems(records) + speaking_log.link_problems(
        records
    )
    print("A new colleague adds this to the core:")
    print(indent(CHANGE, "    "))
    print("First project")
    report("Are the records complete?", silent_log.problems(records))
    print("Second project")
    report("Does the change respect D-001?", boundary.refusals(CHANGE, core_rule))
    report("Are the records in order?", disorder)


if __name__ == "__main__":
    main()
