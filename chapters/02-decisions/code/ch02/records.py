"""Reads decision records. A real one is longer; this part is for the machine."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RECORDS = Path(__file__).parent / "records"
#: D-003 and D-004 after the team has changed its mind.
LATER = Path(__file__).parent / "records_later"
STATUSES = ("proposed", "accepted", "rejected", "replaced")


@dataclass(frozen=True)
class Record:
    id: str
    title: str
    status: str  # one of STATUSES
    owner: str = ""
    why: str = ""
    rejected: str = ""  # the best alternative, and why we did not take it
    price: str = ""
    reopen_when: str = ""
    check: str = ""  # what fails when somebody breaks the decision
    no_check: str = ""  # or the reason why no program can check it
    check_missing: str = ""  # or what still has to be built
    in_effect: str = ""  # "yes" if people already live by it
    replaces: str = ""
    replaced_by: str = ""


def read_record(record_id: str, text: str) -> Record:
    fields: dict[str, str] = {}
    for line in filter(str.strip, text.splitlines()):
        name, colon, value = line.partition(":")
        if not colon:
            raise ValueError(f"{record_id}: write each field on one line: {line}")
        fields[name.strip().replace(" ", "_")] = value.strip()
    if fields.get("status") not in STATUSES:
        raise ValueError(f"{record_id}: status must be one of {', '.join(STATUSES)}")
    if fields.get("in_effect", "yes") != "yes":
        raise ValueError(f"{record_id}: write 'in effect: yes', or leave it out")
    try:
        return Record(id=record_id, **fields)
    except TypeError as error:  # a field is unknown, or the title is missing
        raise ValueError(f"{record_id}: {error}") from error


def read_records(folder: Path = RECORDS) -> list[Record]:
    files = sorted(folder.glob("*.md"))
    return [read_record(file.stem, file.read_text(encoding="utf-8")) for file in files]
