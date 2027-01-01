# Code of "Building an AI Agent Like a Staff Engineer"

[![ci](https://github.com/JMartynov/ai-agent-book-code/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/JMartynov/ai-agent-book-code/actions/workflows/ci.yml) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE) [![Python 3.11 or newer](https://img.shields.io/badge/python-3.11%2B-blue)](docs/installation.md#what-you-need)

The runnable examples of the book: 30 chapters, and an interlude that puts the parts together in one small program.

The examples use only the standard library of Python 3.11 or newer. They need no key, no account and no network, and each one
ends after a few seconds. A script plays the model, and all tickets, customers and helpdesks are invented. These are teaching examples, not
a library and not a finished product.

## Which problem do you have?

| Problem | Chapter that shows it, and a solution |
| --- | --- |
| The agent promises something to a customer | [1](docs/cli.md#chapter-1-decide-what-it-must-never-do), [10](docs/cli.md#chapter-10-policy-is-code) |
| The model reads secrets, or orders that are hidden in a ticket | [8](docs/cli.md#chapter-8-feed-the-model), [25](docs/cli.md#chapter-25-take-the-defence-away-and-see-who-notices) |
| The answer names an article that does not exist | [9](docs/cli.md#chapter-9-do-not-trust-the-answer) |
| The same note is written twice | [12](docs/cli.md#chapter-12-a-timeout-is-not-an-error), [interlude](docs/cli.md#interlude-one-ticket-through-the-whole-system) |
| A colleague has written in the meantime | [13](docs/cli.md#chapter-13-other-people-are-writing-too) |
| One broken ticket stops everything | [14](docs/cli.md#chapter-14-degrade-on-purpose) |
| The tests are green, and it still does not work | [16](docs/cli.md#chapter-16-let-the-failure-choose-the-test), [17](docs/cli.md#chapter-17-ask-the-real-product), [22](docs/cli.md#chapter-22-a-green-build-must-say-what-it-checked) |
| The agent answers differently each time | [18](docs/cli.md#chapter-18-test-something-that-varies), [23](docs/cli.md#chapter-23-a-good-run-does-not-erase-a-bad-one) |
| A person approves, and another text is sent | [24](docs/cli.md#chapter-24-a-yes-counts-only-for-what-it-names) |
| The model costs more than planned | [27](docs/cli.md#chapter-27-stop-before-the-money-is-spent) |

## Quick start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). It downloads Python if you don't have it.

```shell
git clone https://github.com/JMartynov/ai-agent-book-code.git
cd ai-agent-book-code
uv run --directory chapters/01-limits/code python -m ch01.demo
uv run pytest chapters/01-limits
```

The commands are the same on Windows, macOS and Linux. Without uv, the examples run with plain Python:

```shell
cd chapters/01-limits/code
python -m ch01.demo
```

More: [installation](docs/installation.md).

## Chapters

`demo` shows everything about a chapter. Each chapter also has smaller programs, such as `ch01.before` and `ch01.after`:
[all programs with one sentence each](docs/cli.md).

| Chapter | Title and folder | Command |
| --- | --- | --- |
| 1 | [Decide what it must never do](chapters/01-limits) | `uv run --directory chapters/01-limits/code python -m ch01.demo` |
| 2 | [Write the decision down](chapters/02-decisions) | `uv run --directory chapters/02-decisions/code python -m ch02.demo` |
| 3 | [Plan by risk](chapters/03-plan-by-risk) | `uv run --directory chapters/03-plan-by-risk/code python -m ch03.demo` |
| 4 | [Draw the boundary](chapters/04-boundary) | `uv run --directory chapters/04-boundary/code python -m ch04.demo` |
| 5 | [Make the contract testable](chapters/05-contract) | `uv run --directory chapters/05-contract/code python -m ch05.demo` |
| 6 | [Tools for a reader who cannot ask back](chapters/06-tools) | `uv run --directory chapters/06-tools/code python -m ch06.demo` |
| 7 | [An agent is a state machine](chapters/07-state-machine) | `uv run --directory chapters/07-state-machine/code python -m ch07.demo` |
| 8 | [Feed the model](chapters/08-model-input) | `uv run --directory chapters/08-model-input/code python -m ch08.demo` |
| 9 | [Do not trust the answer](chapters/09-model-output) | `uv run --directory chapters/09-model-output/code python -m ch09.demo` |
| 10 | [Policy is code](chapters/10-policy) | `uv run --directory chapters/10-policy/code python -m ch10.demo` |
| 11 | [Knowledge without a vector database](chapters/11-knowledge) | `uv run --directory chapters/11-knowledge/code python -m ch11.demo` |
| 12 | [A timeout is not an error](chapters/12-timeouts) | `uv run --directory chapters/12-timeouts/code python -m ch12.demo` |
| 13 | [Other people are writing too](chapters/13-concurrency) | `uv run --directory chapters/13-concurrency/code python -m ch13.demo` |
| 14 | [Degrade on purpose](chapters/14-degradation) | `uv run --directory chapters/14-degradation/code python -m ch14.demo` |
| 15 | [What should an agent remember?](chapters/15-memory) | `uv run --directory chapters/15-memory/code python -m ch15.demo` |
| Interlude | [One ticket through the whole system](assembly) | `uv run --directory assembly/code python -m agent.demo` |
| 16 | [Let the failure choose the test](chapters/16-tests-by-system) | `uv run --directory chapters/16-tests-by-system/code python -m ch16.demo` |
| 17 | [Ask the real product](chapters/17-real-product) | `uv run --directory chapters/17-real-product/code python -m ch17.demo` |
| 18 | [Test something that varies](chapters/18-evaluation) | `uv run --directory chapters/18-evaluation/code python -m ch18.demo` |
| 19 | [Build with AI coding agents](chapters/19-coding-agents) | `uv run --directory chapters/19-coding-agents/code python -m ch19.demo` |
| 20 | [Review until it holds](chapters/20-review) | `uv run --directory chapters/20-review/code python -m ch20.demo` |
| 21 | [Meet the real model early](chapters/21-real-model) | `uv run --directory chapters/21-real-model/code python -m ch21.demo` |
| 22 | [A green build must say what it checked](chapters/22-pipeline) | `uv run --directory chapters/22-pipeline/code python -m ch22.demo` |
| 23 | [A good run does not erase a bad one](chapters/23-agents-in-ci) | `uv run --directory chapters/23-agents-in-ci/code python -m ch23.demo` |
| 24 | [A yes counts only for what it names](chapters/24-approval) | `uv run --directory chapters/24-approval/code python -m ch24.demo` |
| 25 | [Take the defence away, and see who notices](chapters/25-attacks) | `uv run --directory chapters/25-attacks/code python -m ch25.demo` |
| 26 | [Let the rule say that it is not sure](chapters/26-limits-of-rules) | `uv run --directory chapters/26-limits-of-rules/code python -m ch26.demo` |
| 27 | [Stop before the money is spent](chapters/27-cost) | `uv run --directory chapters/27-cost/code python -m ch27.demo` |
| 28 | [Turn a surprise into a question](chapters/28-second-integration) | `uv run --directory chapters/28-second-integration/code python -m ch28.demo` |
| 29 | [Change an agent that is already working](chapters/29-change) | `uv run --directory chapters/29-change/code python -m ch29.demo` |
| 30 | [What a Staff engineer leaves behind](chapters/30-handover) | `uv run --directory chapters/30-handover/code python -m ch30.demo` |

Each chapter stands alone: `code/chNN/` is the example, and `tests/test_chNN.py` has its tests. Many examples contain a first version
that is wrong on purpose. More: [how it works](docs/how-it-works.md).

## Work with the examples

```shell
uv run pytest chapters/01-limits    # the tests of one chapter
uv run pytest                       # everything, takes some minutes
uv run ruff check .                 # style
uv run mypy                         # types
```

Small changes to try, which the tests notice: [exercises](docs/exercises.md).

## Something does not work

| You see | What to do |
| --- | --- |
| `No module named ch01` | Start the command in the folder `code` of the chapter, or with `--directory` as above |
| `attempted relative import with no known parent package` | Use `python -m ch20.demo`, not the path of the file |
| `cannot import name 'StrEnum'` | Python is older than 3.11. Use `uv run` |
| A program shows a mistake | Programs named `before` are wrong on purpose. Look at `after` |

More: [troubleshooting](docs/troubleshooting.md).

## Documentation

| Page | Content |
| --- | --- |
| [docs/README.md](docs/README.md) | Index of all pages |
| [Installation](docs/installation.md) | What you need, install, update, remove |
| [Commands](docs/cli.md) | Every program of all chapters |
| [How it works](docs/how-it-works.md) | A chapter folder, and the interlude |
| [Exercises](docs/exercises.md) | Break something and see which test notices |
| [In practice](docs/in-practice.md) | The same ideas in an open-source project for support tickets |
| [Troubleshooting](docs/troubleshooting.md) | Messages and solutions |

## Related repositories

The Support Agent Framework uses these ideas with a helpdesk: [support-agent-core](https://github.com/JMartynov/support-agent-core),
[saf-adapter-hs](https://github.com/JMartynov/saf-adapter-hs), [adapter-osticket](https://github.com/JMartynov/adapter-osticket) and
[osticket-ai-bridge](https://github.com/JMartynov/osticket-ai-bridge). Templates, installers and what is where:
[docs/README.md](docs/README.md#other-repositories).

## Security and privacy

The examples open no connection and read none of your data. Card numbers and account numbers in them are published examples. They are not
made for real tickets.

## Licence

[MIT](LICENSE): you may use, change and share this code, also in your own products, if you keep the licence text with it.
The licence is for the code in this repository, not for the text and the figures of the book.
