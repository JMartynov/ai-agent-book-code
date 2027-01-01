# Exercises

The best way to understand an example is to break it. Each change below is small, and at least one test fails after it.
All of them were tried.

1. Run the tests of the chapter. They pass.
2. Make the change, and say which test will fail and why.
3. Run the tests again, and compare.
4. Take the change back: `git restore chapters assembly` (this removes all your changes in the two folders).

```shell
uv run pytest chapters/12-timeouts
uv run pytest assembly
```

The files are in the folder `code` of the chapter.

| Chapter and file | Change | Before you run the tests: which one will fail? |
| --- | --- | --- |
| 1, `ch01/policy.py` | Let `stop_topics` be empty: `frozenset()` | What happens with the refund now? |
| 8, `ch08/safe_prompt.py` | In `build`, cut first and mask afterwards | What is left of a card number at the cut? |
| 11, `ch11/search_v2.py` | Remove the line `AND a.team = :team` | Only the rights are wrong. Is the quality of the answers wrong, too? |
| 12, `ch12/careful.py` | In `settle`, always end with `State.FAILED` | Nothing was found. Does that mean that nothing was written? |
| 13, `ch13/run_v2.py` | Replace the comparison of the version by `if False:` | Who is surprised by the note? |
| 14, `ch14/switch.py` | Return `True` for a file that cannot be read | What does a damaged file mean now? |
| 23, `ch23/repeat.py` | In `collect`, keep only answers that are `"good"` | What is the difference between no answer and a bad one? |
| 24, `ch24/bound.py` | Remove the line that starts with `self.used.add` | How often does one approval work? |
| Interlude, `agent/wire.py` | In `Parts`, use `named_by_run` instead of `named_by_question` | What happens after a crash in the middle of a write? |

## Questions without a prepared answer

- Take a defence away in your own project, as `ch25.without` does here. Does a test notice?
- Which of your tests would be green if the product behaved differently from your imitation of it? Compare with `ch17.ask_both`.
- Give `ch18.repeats` a look, then look at your own evaluation: how many runs stand behind each number?
- In the interlude, add a tenth fault to `Fault` in `agent/desk.py`. Which file has to know about it?

The exercises in the book are separate from these. Where a fact is used in a larger project: [In practice](in-practice.md).
