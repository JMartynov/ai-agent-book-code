# How it works

Each chapter is a small program of its own. The interlude in `assembly/` puts the parts of chapters 1 to 15 into one program.

## How a chapter folder is built

```text
chapters/12-timeouts/
  code/ch12/           the example
    before.py          shows the problem
    late.py            a step between: it has a name of its own
    after.py           shows the solution
    demo.py            all runs one after the other
    naive.py           the first version, wrong on purpose
    look_then_send.py  the second version
    careful.py         the finished version
    helpdesk.py ...    what the example needs around it: a fake helpdesk, a clock, tickets
  tests/test_ch12.py   tests of the example
```

- **Programs and parts.** A file that ends with `if __name__ == "__main__":` is a program, and [cli.md](cli.md) lists it. The
  other files are imported by the programs or the tests.
- **Each chapter stands alone.** No example imports the code of another chapter. If two chapters need the same idea, each has a
  small version.
- **Wrong on purpose.** Many examples contain a first version that fails. The first line of the file says what it is.
- **No real model and no real helpdesk.** A script plays the model, and the helpdesk is a class in memory. So an example shows what the
  *program* does with an answer. It does not prove how often a real model gives such an answer.
- **Time is a value.** Where an example needs to wait, a clock object moves on, so the program ends at once.
- **Region comments.** `# region: write` and `# endregion: write` mark lines for the book. They have no effect.

## The interlude: one ticket through all parts

```mermaid
flowchart LR
    Q["work.py<br/>queue"] --> W["wire.py<br/>the path of one ticket"]
    W --> D1["desk.py<br/>read the ticket"]
    D1 --> C1["change.py<br/>only our own note?"]
    C1 --> K["knowledge.py<br/>search articles"]
    K --> P1["policy.py<br/>needs a person?"]
    P1 --> PR["prompt.py<br/>mask, cut, mark"]
    PR --> M["model.py<br/>a script"]
    M --> A["answer.py<br/>check the answer"]
    A --> C2["change.py<br/>still the same ticket?"]
    C2 --> L["ledger.py<br/>write once"]
    L --> D2["desk.py<br/>internal note"]
```

Only [`wire.py`](../assembly/code/agent/wire.py) knows all parts. The others know only what they need.

| File | Idea from | What it does here |
| --- | --- | --- |
| [`desk.py`](../assembly/code/agent/desk.py) | Chapters 4, 5 | The connector to a fake helpdesk that can fail in nine ways |
| [`run.py`](../assembly/code/agent/run.py) | Chapter 7 | The states of a run and the allowed steps between them |
| [`change.py`](../assembly/code/agent/change.py) | Chapter 13 | Is there something new, and is the ticket still the one that was read? |
| [`knowledge.py`](../assembly/code/agent/knowledge.py) | Chapter 11 | Searches only articles that are allowed |
| [`policy.py`](../assembly/code/agent/policy.py) | Chapters 1, 10 | Which subjects belong to a person |
| [`memory.py`](../assembly/code/agent/memory.py) | Chapter 15 | Sentences with a source and an end. Off by default |
| [`prompt.py`](../assembly/code/agent/prompt.py) | Chapter 8 | What the model may read |
| [`answer.py`](../assembly/code/agent/answer.py) | Chapter 9 | Accepts only the agreed form and known articles |
| [`ledger.py`](../assembly/code/agent/ledger.py) | Chapter 12 | Writes the intention down, sends once, then only searches |
| [`work.py`](../assembly/code/agent/work.py) | Chapter 14 | The queue: sets a broken ticket aside, waits when the helpdesk is gone |
| [`model.py`](../assembly/code/agent/model.py), [`scene.py`](../assembly/code/agent/scene.py) | | The scripted model, and the ticket of the night |

The first lines of each file say what is simpler than in its chapter.

**The way of a ticket:** `Read > Investigate > Decide > Write > Record > Done`. A run may leave the way early, and then goes
to `Record` too: every run has an outcome. A run without one was stopped by a crash, and the next start of the
program goes on with the same ticket.

**The interesting part** is how the parts meet. Each of them is right on its own, and `agent.before` still writes the same note
twice after a crash. The reason is the name of the write: `named_by_run` gives it a new name after each start, so the ledger
does not recognise it. `named_by_question` makes the name from the content of the ticket. [Try it](exercises.md).

Where "a table on a disk" is meant, such as the ledger, the example uses a dictionary in memory that a simulated crash does not empty.

## Tests

| File | What it tests |
| --- | --- |
| `chapters/*/tests/test_chNN.py` | The example of one chapter |
| [`assembly/tests/test_agent.py`](../assembly/tests/test_agent.py) | The interlude with all faults |
| [`tests/test_demos.py`](../tests/test_demos.py) | Starts each program as a reader does, with plain Python and the text encoding of Windows |
| [`tests/test_docs.py`](../tests/test_docs.py) | [cli.md](cli.md) names each program, and nothing that does not exist |

[`conftest.py`](../conftest.py) makes the code of each chapter importable for its tests.
