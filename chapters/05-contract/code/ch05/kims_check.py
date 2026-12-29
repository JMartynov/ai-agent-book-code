"""The test that Kim wrote for the first connector. It is not wrong."""

from __future__ import annotations

from ch05.contract import Desk
from ch05.helpdesk import FakeHelpdesk


# region: check
def kims_check(desk: Desk, helpdesk: FakeHelpdesk) -> bool:
    desk.add_internal_note("T1", "k1", "Hello")
    return helpdesk.screen("T1") == ["Hello"]


# endregion: check
