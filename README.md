# Code of "Building an AI Agent Like a Staff Engineer"

The runnable examples of the book: 30 chapters, and an interlude that puts the parts together in one small program.

The examples use only the standard library of Python 3.11 or newer. They need no key, no account and no network, and each one
ends after a few seconds. A script plays the model, and all tickets, customers and helpdesks are invented.

## Start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). It downloads Python if you don't have it.

```shell
git clone https://github.com/JMartynov/ai-agent-book-code.git
cd ai-agent-book-code
uv run --directory chapters/01-limits/code python -m ch01.demo
uv run pytest
```

The commands are the same on Windows, macOS and Linux.

Without uv, the examples run with plain Python:

```shell
cd chapters/01-limits/code
python -m ch01.demo
```

## Chapters

| Chapter | Title and folder | Command |
| --- | --- | --- |
| 1 | [Decide what it must never do](chapters/01-limits) | `uv run --directory chapters/01-limits/code python -m ch01.before`<br>`uv run --directory chapters/01-limits/code python -m ch01.after`<br>`uv run --directory chapters/01-limits/code python -m ch01.demo` |
| 2 | [Write the decision down](chapters/02-decisions) | `uv run --directory chapters/02-decisions/code python -m ch02.before`<br>`uv run --directory chapters/02-decisions/code python -m ch02.after`<br>`uv run --directory chapters/02-decisions/code python -m ch02.demo` |
| 3 | [Plan by risk](chapters/03-plan-by-risk) | `uv run --directory chapters/03-plan-by-risk/code python -m ch03.before`<br>`uv run --directory chapters/03-plan-by-risk/code python -m ch03.after`<br>`uv run --directory chapters/03-plan-by-risk/code python -m ch03.demo`<br>`uv run --directory chapters/03-plan-by-risk/code python -m ch03.gate_demo` |
| 4 | [Draw the boundary](chapters/04-boundary) | `uv run --directory chapters/04-boundary/code python -m ch04.before`<br>`uv run --directory chapters/04-boundary/code python -m ch04.after`<br>`uv run --directory chapters/04-boundary/code python -m ch04.demo` |
| 5 | [Make the contract testable](chapters/05-contract) | `uv run --directory chapters/05-contract/code python -m ch05.before`<br>`uv run --directory chapters/05-contract/code python -m ch05.first_run`<br>`uv run --directory chapters/05-contract/code python -m ch05.after`<br>`uv run --directory chapters/05-contract/code python -m ch05.demo` |
| 6 | [Tools for a reader who cannot ask back](chapters/06-tools) | `uv run --directory chapters/06-tools/code python -m ch06.before`<br>`uv run --directory chapters/06-tools/code python -m ch06.errors`<br>`uv run --directory chapters/06-tools/code python -m ch06.after`<br>`uv run --directory chapters/06-tools/code python -m ch06.demo` |
| 7 | [An agent is a state machine](chapters/07-state-machine) | `uv run --directory chapters/07-state-machine/code python -m ch07.before`<br>`uv run --directory chapters/07-state-machine/code python -m ch07.stuck`<br>`uv run --directory chapters/07-state-machine/code python -m ch07.after`<br>`uv run --directory chapters/07-state-machine/code python -m ch07.demo` |
| 8 | [Feed the model](chapters/08-model-input) | `uv run --directory chapters/08-model-input/code python -m ch08.before`<br>`uv run --directory chapters/08-model-input/code python -m ch08.order`<br>`uv run --directory chapters/08-model-input/code python -m ch08.thread_demo`<br>`uv run --directory chapters/08-model-input/code python -m ch08.after`<br>`uv run --directory chapters/08-model-input/code python -m ch08.demo` |
| 9 | [Do not trust the answer](chapters/09-model-output) | `uv run --directory chapters/09-model-output/code python -m ch09.before`<br>`uv run --directory chapters/09-model-output/code python -m ch09.values`<br>`uv run --directory chapters/09-model-output/code python -m ch09.after`<br>`uv run --directory chapters/09-model-output/code python -m ch09.demo` |
| 10 | [Policy is code](chapters/10-policy) | `uv run --directory chapters/10-policy/code python -m ch10.before`<br>`uv run --directory chapters/10-policy/code python -m ch10.speakers`<br>`uv run --directory chapters/10-policy/code python -m ch10.after`<br>`uv run --directory chapters/10-policy/code python -m ch10.demo` |
| 11 | [Knowledge without a vector database](chapters/11-knowledge) | `uv run --directory chapters/11-knowledge/code python -m ch11.before`<br>`uv run --directory chapters/11-knowledge/code python -m ch11.form`<br>`uv run --directory chapters/11-knowledge/code python -m ch11.after`<br>`uv run --directory chapters/11-knowledge/code python -m ch11.baseline`<br>`uv run --directory chapters/11-knowledge/code python -m ch11.demo` |
| 12 | [A timeout is not an error](chapters/12-timeouts) | `uv run --directory chapters/12-timeouts/code python -m ch12.before`<br>`uv run --directory chapters/12-timeouts/code python -m ch12.late`<br>`uv run --directory chapters/12-timeouts/code python -m ch12.after`<br>`uv run --directory chapters/12-timeouts/code python -m ch12.demo` |
| 13 | [Other people are writing too](chapters/13-concurrency) | `uv run --directory chapters/13-concurrency/code python -m ch13.before`<br>`uv run --directory chapters/13-concurrency/code python -m ch13.stale`<br>`uv run --directory chapters/13-concurrency/code python -m ch13.gap`<br>`uv run --directory chapters/13-concurrency/code python -m ch13.loop`<br>`uv run --directory chapters/13-concurrency/code python -m ch13.after`<br>`uv run --directory chapters/13-concurrency/code python -m ch13.demo` |
| 14 | [Degrade on purpose](chapters/14-degradation) | `uv run --directory chapters/14-degradation/code python -m ch14.demo` |
| 15 | [What should an agent remember?](chapters/15-memory) | `uv run --directory chapters/15-memory/code python -m ch15.before`<br>`uv run --directory chapters/15-memory/code python -m ch15.after`<br>`uv run --directory chapters/15-memory/code python -m ch15.demo` |
| Interlude | [One ticket through the whole system](assembly) | `uv run --directory assembly/code python -m agent.before`<br>`uv run --directory assembly/code python -m agent.names`<br>`uv run --directory assembly/code python -m agent.after`<br>`uv run --directory assembly/code python -m agent.demo` |
| 16 | [Let the failure choose the test](chapters/16-tests-by-system) | `uv run --directory chapters/16-tests-by-system/code python -m ch16.before`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.compare`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.always`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.others`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.break_it`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.after`<br>`uv run --directory chapters/16-tests-by-system/code python -m ch16.demo` |
| 17 | [Ask the real product](chapters/17-real-product) | `uv run --directory chapters/17-real-product/code python -m ch17.before`<br>`uv run --directory chapters/17-real-product/code python -m ch17.ask_both`<br>`uv run --directory chapters/17-real-product/code python -m ch17.next_version`<br>`uv run --directory chapters/17-real-product/code python -m ch17.clean_up`<br>`uv run --directory chapters/17-real-product/code python -m ch17.after`<br>`uv run --directory chapters/17-real-product/code python -m ch17.demo` |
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

## How a folder is built

| Path in a chapter | Content |
| --- | --- |
| `code/chNN/` | The example. `demo.py` shows what the chapter talks about |
| `tests/test_chNN.py` | Tests of what the chapter says about the example |

- Each chapter stands alone. No example imports the code of another chapter.
- Many examples contain a first version that is wrong on purpose. The first line of the file says so, or the chapter does.
- Comments such as `# region: handle` mark the lines that the book prints. They have no effect.

## Work with the exercises

The exercises of the book ask you to change these files. Run the tests of one chapter, or all checks:

```shell
uv run pytest chapters/01-limits
uv run ruff check .
uv run mypy
```

These are teaching examples, not a library and not a finished product.

## Licence

[MIT](LICENSE): you may use, change and share this code, also in your own products, if you keep the licence text with it.
The licence is for the code in this repository, not for the text and the figures of the book.
