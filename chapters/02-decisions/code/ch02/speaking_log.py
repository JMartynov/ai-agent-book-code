"""Finds contradictions inside the records, such as a link in one direction.

It cannot see what is really in effect, and it does not open the file that a record
names under ``check``.
"""

from __future__ import annotations

from ch02.records import Record


# region: status
def status_problems(records: list[Record]) -> list[str]:
    found: list[str] = []
    for record in records:
        if record.status in ("proposed", "rejected") and record.in_effect == "yes":
            found.append(f"{record.id} is in effect, but {record.owner} has not agreed")
        if (record.status == "replaced") != bool(record.replaced_by):
            found.append(f"{record.id}: the status and 'replaced by' do not fit")
        if record.check_missing:
            found.append(f"{record.id} still waits for its check")
        elif record.status == "accepted" and not (record.check or record.no_check):
            found.append(f"{record.id} has no check and no reason for that")
    return found


# endregion: status


# region: links
def link_problems(records: list[Record]) -> list[str]:
    forward = {(r.id, r.replaced_by) for r in records if r.replaced_by}
    back = {(r.replaces, r.id) for r in records if r.replaces}
    known = {r.id for r in records}
    named = {i for pair in forward | back for i in pair}
    return [
        *(f"{name} does not exist" for name in sorted(named - known)),
        *(f"{old} does not name {new}" for old, new in sorted(back - forward)),
        *(f"{new} does not name {old}" for old, new in sorted(forward - back)),
    ]


# endregion: links
