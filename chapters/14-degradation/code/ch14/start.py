"""One start of the agent: if the helpdesk is gone, everything waits."""

from __future__ import annotations

from collections.abc import Callable

from ch14.breaker import Breaker
from ch14.desk import Desk, NoDesk
from ch14.queue_v2 import Queue, Suggest, work


# region: start
def start(
    queue: Queue,
    desk: Desk,
    suggest: Suggest,
    breaker: Breaker,
    tell: Callable[[str], None],
) -> None:
    if not breaker.allows():
        return  # still in the pause, everything waits
    try:
        work(queue, desk, suggest)
        breaker.success()
    except NoDesk as error:
        if breaker.failures == 0:  # one message until all is done again
            tell(f"{error}, waiting: {len(queue.waiting)}")
        breaker.failure()


# endregion: start
