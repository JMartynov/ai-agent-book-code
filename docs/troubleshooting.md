# Troubleshooting

| You see | Why | What to do | It works when |
| --- | --- | --- | --- |
| `uv` is not found | uv is not installed, or the terminal was open before | [Install it](installation.md#what-you-need) and open a new terminal, or use plain Python | `uv --version` shows a number |
| `python` is not found, or Windows opens its store | Python is not installed under this name | Use the commands with `uv run`, or try `python3` or `py` | The demo starts |
| `No module named ch01` (or another chapter) | The command runs in the wrong folder | With uv: add `--directory chapters/01-limits/code`. With plain Python: go into the folder `code` of the chapter | The demo starts |
| `No module named agent` | The same for the interlude | The folder is `assembly/code` | The demo starts |
| `attempted relative import with no known parent package` | The file was started by its path | Start it as a module: `python -m ch20.demo` | The demo starts |
| `cannot import name 'StrEnum'` or `'UTC'`, or `SyntaxError` in a file that you have not changed | Python is older than 3.11 | `uv run` takes the right version. Else install a newer Python | `python --version` shows 3.11 or newer |
| The command with `uv run` stops at a download | uv gets Python or the test tools the first time, and there is no network | Connect once, or use plain Python: the examples need no packages | The demo starts |
| A program shows a failure, such as a double note or `SENT TO CUSTOMER` | That is what it wants to show. `before` programs are wrong on purpose | Compare with `after` of the same chapter | |
| A test fails after you changed a file | The change breaks what the test describes | Read the name of the test: it is a sentence. `git restore chapters assembly` takes all your changes back | `uv run pytest` passes |
| Tests fail although you changed nothing | Not expected | Run `git status`. If it is clean, [report it](#report-a-problem) | |
| `test_docs.py` fails | A program was added, renamed or removed, and [cli.md](cli.md) does not know it | Change the table of the chapter | The test passes |
| `uv run pytest` takes minutes | It also starts each of the 144 programs in a process of its own | Name one folder: `uv run pytest chapters/12-timeouts` | |

## Report a problem

Open an [issue](https://github.com/JMartynov/ai-agent-book-code/issues) with the command, the whole message, your operating system and the
version of Python.
