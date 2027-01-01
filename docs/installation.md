# Installation

Two ways: with uv, or with a Python that you already have. Both need no account, no key and, after the download, no network.

## What you need

| What | Version | Why | How to check | Where to get it |
| --- | --- | --- | --- | --- |
| Python | 3.11 or newer | The language of the examples. They use only its standard library | `python --version` | uv downloads it, or [python.org](https://www.python.org/downloads/) |
| uv | No minimum known. Tested with 0.13.7 | Finds the right Python, and installs the tools for the tests. Not needed to run the examples | `uv --version` | [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/) |
| Git | No minimum known | Only to get the code with `git clone`. GitHub also offers a ZIP file under *Code* | `git --version` | [git-scm.com](https://git-scm.com/) |

The tools for the tests (pytest, ruff and mypy) come with `uv run`. No other repository is needed. What the projects in
[In practice](in-practice.md) need: [overview in the core](https://github.com/JMartynov/support-agent-core/blob/main/docs/installation.md).

## Operating systems

The [automatic checks](../.github/workflows/ci.yml) run every example and every test on Linux, Windows and macOS, with Python 3.11 and 3.13.
The commands are the same everywhere, in Windows PowerShell and in bash.

## With uv

**1. Get the code.**

```shell
git clone https://github.com/JMartynov/ai-agent-book-code.git
cd ai-agent-book-code
```

Check: the folder `chapters` is there.

**2. Start the first example.**

```shell
uv run --directory chapters/01-limits/code python -m ch01.demo
```

Check: the output begins with `Tickets` and ends with

```text
  T3 internal note     Draft, check it: Yes, you will get your money back.
  closed: none
```

**3. Run the tests of one chapter.** The first time, uv downloads the tools.

```shell
uv run pytest chapters/01-limits
```

Check: all tests pass (`19 passed`).

## Without uv

```shell
cd chapters/01-limits/code
python -m ch01.demo
```

On some systems the command is `python3`. Without uv you can run every example, but not the tests, unless you
install pytest yourself.

## Update and remove

- **Update:** `git pull`. If you have changed files for an exercise, `git stash` puts your changes aside first,
  and `git stash pop` brings them back.
- **Remove:** delete the folder. What stays is the cache of uv; `uv cache dir` shows where it is.

Next: [all programs](cli.md), or [how a chapter is built](how-it-works.md).
