"""Kim's first connector for Gamma: the right methods, and four broken promises."""

from __future__ import annotations

from ch05.helpdesk import FakeHelpdesk


# region: desk
class FirstGammaDesk:
    def __init__(self, helpdesk: FakeHelpdesk) -> None:
        self._helpdesk = helpdesk

    def add_internal_note(self, ticket: str, key: str, text: str) -> None:
        try:
            self._helpdesk.post(ticket, key, text)
        except TimeoutError:  # no answer came, so send it once more
            self._helpdesk.post(ticket, key, text)

    def has_note(self, ticket: str, key: str) -> bool:
        return key in self._helpdesk.keys(ticket)


# endregion: desk
