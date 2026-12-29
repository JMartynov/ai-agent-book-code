"""Each connector together with the helpdesk behind it, new for each check."""

from __future__ import annotations

from ch05.alpha import AlphaDesk
from ch05.first_gamma import FirstGammaDesk
from ch05.gamma import GammaDesk
from ch05.helpdesk import FakeHelpdesk


def alpha() -> tuple[AlphaDesk, FakeHelpdesk]:
    helpdesk = FakeHelpdesk(shows_html=False)
    return AlphaDesk(helpdesk), helpdesk


def first_gamma() -> tuple[FirstGammaDesk, FakeHelpdesk]:
    helpdesk = FakeHelpdesk(shows_html=True)
    return FirstGammaDesk(helpdesk), helpdesk


def gamma() -> tuple[GammaDesk, FakeHelpdesk]:
    helpdesk = FakeHelpdesk(shows_html=True)
    return GammaDesk(helpdesk), helpdesk
