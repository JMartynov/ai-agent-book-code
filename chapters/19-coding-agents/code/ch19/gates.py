"""Two gates for the same work."""

from __future__ import annotations

from ch19.files import Files, green
from ch19.ticket import Packet, Ticket


# region: first
def first_gate(after: Files) -> bool:
    return green(after)


# endregion: first
# region: second
def second_gate(
    ticket: Ticket, packet: Packet, before: Files, after: Files
) -> list[str]:
    """Returns findings. An empty list means: nothing found."""
    names = before.keys() | after.keys()
    changed = {name for name in names if before.get(name) != after.get(name)}
    unchanged = sorted(packet.changed - changed)
    findings = [f"{name}: reported, but not changed" for name in unchanged]
    if packet.tests != ("pass" if green(after) else "fail"):
        findings.append("the tests don't say what the packet says")
    for name in sorted(changed):
        if name not in packet.changed:
            findings.append(f"{name}: changed, but not reported")
        if not name.startswith(ticket.allowed):
            findings.append(f"{name}: outside of {ticket.allowed}")
    original_tests = {n: text for n, text in before.items() if n.startswith("tests/")}
    new_code = {n: text for n, text in after.items() if not n.startswith("tests/")}
    if not green(new_code | original_tests):
        findings.append("the original tests fail")
    return findings


# endregion: second
