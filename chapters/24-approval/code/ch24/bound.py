"""Second version: the approval names what was read, and it is signed.

Both halves run in one process here. In a real system, only the person's program
may hold the signing key and the access to the helpdesk.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace

from .desk import Desk, Draft

VALID_SECONDS = 600


def digest(value: str | Sequence[str]) -> str:
    return hashlib.sha256(json.dumps(value).encode()).hexdigest()


# region: approval
@dataclass(frozen=True)
class Approval:
    text: str  # a hash of the exact text
    recipient: str
    conversation: str  # a hash of messages and notes, without our own
    ends: float
    signature: str = ""


# endregion: approval


def sign(approval: Approval, signing_key: bytes) -> str:
    fields = asdict(replace(approval, signature=""))
    text = json.dumps(fields, sort_keys=True)
    return hmac.new(signing_key, text.encode(), "sha256").hexdigest()


@dataclass(frozen=True)
class Shown:
    """What was on the screen while the person read."""

    text: str
    recipient: str
    entries: tuple[str, ...]


def show(draft: Draft, desk: Desk) -> Shown:
    return Shown(draft.text, desk.customer, tuple(desk.entries))


# region: approve
def approve(shown: Shown, now: float, signing_key: bytes) -> Approval:
    """Uses only what was shown, not the ticket as it is now."""
    approval = Approval(
        text=digest(shown.text),
        recipient=shown.recipient,
        conversation=digest(shown.entries),
        ends=now + VALID_SECONDS,
    )
    return replace(approval, signature=sign(approval, signing_key))


# endregion: approve


# region: problem
def problem(a: Approval, draft: Draft, desk: Desk, now: float) -> str | None:
    if now >= a.ends:
        return "the approval has ended"
    if a.text != digest(draft.text):
        return "another text"
    if a.recipient != desk.customer:
        return "another recipient"
    if a.conversation != digest(desk.entries):
        return "somebody wrote"
    return None


# endregion: problem


# region: send
class Sender:
    def __init__(self, signing_key: bytes) -> None:
        self.signing_key = signing_key
        self.used: set[str] = set()

    def send(self, a: Approval, draft: Draft, desk: Desk, now: float) -> str:
        genuine = sign(a, self.signing_key)
        if not hmac.compare_digest(a.signature.encode(), genuine.encode()):
            return "refused: not a genuine approval"
        if a.signature in self.used:
            return "refused: already used"
        self.used.add(a.signature)  # before the post, not after it
        reason = problem(a, draft, desk, now)
        if reason is not None:
            return f"refused: {reason}"
        desk.post(a.recipient, draft.text)
        if a.conversation != digest(desk.entries):
            return "sent, but somebody wrote meanwhile"
        return "sent"


# endregion: send
