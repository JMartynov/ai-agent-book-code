"""A test account that we share with others."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Account:
    tickets: dict[int, str] = field(default_factory=dict)
    lose_answer: bool = False
    last: int = 0

    def create(self, title: str) -> int:
        self.last += 1
        self.tickets[self.last] = title
        if self.lose_answer:
            raise TimeoutError
        return self.last


def clean_by_title(account: Account, word: str) -> None:
    for number, title in list(account.tickets.items()):
        if word in title:
            del account.tickets[number]


# region: run
@dataclass
class Run:
    account: Account
    name: str  # nobody else may use it
    marks: dict[str, int | None] = field(default_factory=dict)

    def create(self, title: str) -> None:
        mark = f"[{self.name}-{len(self.marks) + 1}]"
        self.marks[mark] = None  # written down before the call
        self.marks[mark] = self.account.create(f"{title} {mark}")

    def clean(self) -> list[str]:
        """Deletes what carries our marks. Returns what a person must look at."""
        tickets = self.account.tickets
        problems = []
        for mark, number in self.marks.items():
            found = [n for n, title in tickets.items() if title.endswith(mark)]
            if len(found) == 1 and number in (None, found[0]):
                del tickets[found[0]]
            else:
                problems.append(f"{mark}: created {number}, found {found}")
        return problems


# endregion: run
