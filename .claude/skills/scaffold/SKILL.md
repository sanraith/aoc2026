---
name: scaffold
context: fork
agent: general-purpose
description: Scaffold a new Advent of Code day (e.g. "/scaffold 5"): run the scaffolder, then fill the example tests in tests/test_dayNN.py from the extracted example candidates. Tooling only; never solves or analyzes the puzzle.
---

# /scaffold [day] [year] [--refresh-page]

This skill runs in a forked subagent: nothing it reads or does enters the main conversation.
Its final message is the only thing returned, so keep it to the one-line report in step 4.

Defaults: today's day in December, `eventYear` from `aoc2026.config.json`. Follow the hard rules in
`CLAUDE.md`: this skill creates test boilerplate only. Do not read the puzzle page, the solution
file, or anything else beyond what is listed here. Never comment on the puzzle.

Stop and report the error if any step fails.

## 1. Run the scaffolder (code does all web requests, with caching)

Windows: `.\.venv\Scripts\python.exe -m aoc2026.scaffold -d <day> [-y <year>]`
macOS/Linux: `./.venv/bin/python -m aoc2026.scaffold -d <day> [-y <year>]`

It prints the created files. It never overwrites an existing solution or test file.
If `tests/test_dayNN.py` already existed ("Skipped") and `--refresh-page` was not requested, stop:
do not touch it.

`--refresh-page` (add it to the command only when the user asks) re-downloads the puzzle page so
it contains part 2. In that case, after step 2, only fill still-`None` `check_part2` expectations
in the existing example tests (and add part 2-only examples as new tests) where the pairing is
unambiguous; change nothing else.

## 2. Read only the candidates file

Read `.cache/<year>dayNN_examples.json` (never the `*_puzzle.html`). It holds `code_blocks`
(text + the paragraph before it) and `emphasized` values (+ their paragraph), each with a
`part` (1 or 2).

## 3. Fill the examples in `tests/test_dayNN.py`

Replace the line `# EXAMPLES (filled in by the /scaffold skill)` with one block per example
that is a complete input paired with a final answer for part 1:

```python
EXAMPLE_1 = example(r"""
<code block text, verbatim>
""")


def test_example_1() -> None:
    check_part1(DayNN, EXAMPLE_1, "<value>")
    check_part2(DayNN, EXAMPLE_1, None)
```

- Pair a block with the emphasized value its paragraphs state as the example's answer. Use a
  block only if it is clearly an input with an answer; skip illustrative fragments. If a pairing
  is uncertain, do not guess: leave `None` as the expected value and say so in the report.
- Use the raw triple-quoted form shown (`r"""` + newline) so backslashes survive. Keep the
  block text byte-exact, including the trailing newline.
- Fill `check_part2` only when a part 2 candidate pairs unambiguously; otherwise keep `None`.
- Add `example` to the existing `from aoc2026.testing import ...` line (keep names alphabetical).
- Name tests `test_example_1`, `test_example_2`, ... Keep the `test_puzzle_input` test as is.

## 4. Report

One line: created files and the number of example tests, plus any uncertain pairings. Do not
run the tests, build, or suggest next steps.
