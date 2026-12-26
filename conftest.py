"""Lets every chapter's tests import the code of that chapter."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).parent
for code in [*sorted(ROOT.glob("chapters/*/code")), ROOT / "assembly" / "code"]:
    sys.path.insert(0, str(code))
