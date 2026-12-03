---
name: scaffold
context: fork
agent: general-purpose
description: Scaffold a new Advent of Code day (e.g. "/scaffold 5"): run the scaffolder, then fill the example tests in tests/test_dayNN.py from the examples stated in the cached puzzle page. Tooling only; never solves or analyzes the puzzle.
---

# /scaffold [day] [year] [--refresh-page]

This skill runs in a forked subagent: nothing it reads or does enters the main conversation.
Its final message is the only thing returned, so keep it to the one-line report in step 4.

Defaults: today's day in December, `eventYear` from `aoc2026.config.json`. Follow the hard rules in
`CLAUDE.md`: this skill creates test boilerplate only. Do not read the solution file or anything
else beyond what is listed here. The cached puzzle page may be read only for the narrow purpose in
step 2 (extracting the explicitly stated examples). Never analyze or comment on the puzzle.

Stop and report the error if any step fails.

## 1. Run the scaffolder (code does all web requests, with caching)

Windows: `.\.venv\Scripts\python.exe -m aoc2026.scaffold -d <day> [-y <year>]`
macOS/Linux: `./.venv/bin/python -m aoc2026.scaffold -d <day> [-y <year>]`

It prints the created files. It never overwrites an existing solution or test file.
If `tests/test_dayNN.py` already existed ("Skipped") and `--refresh-page` was not requested, stop:
do not touch it.

`--refresh-page` (add it to the command only when the user asks) re-downloads the puzzle page so
it contains part 2. In that case, after step 2, only fill still-`None` `check_part2` expectations
in the existing example tests (and add part 2-only examples as new tests) where the answer is
stated unambiguously; change nothing else.

## 2. Read the cached puzzle page

Read `.cache/<year>dayNN_puzzle.html` solely to find the examples the puzzle explicitly states: a
complete puzzle input (in a code block, or written inline in the prose) together with the final
answer the text states for it. Do not interpret the puzzle, work out the solution, verify a value
by reasoning about the input, or evaluate approaches. Skip fragments that are only illustrative
(diagrams, walkthrough steps, intermediate values). Nothing from the page may appear in the final
report (see step 4); the fork's context is discarded so the main conversation never sees it.

## 3. Fill the examples in `tests/test_dayNN.py`

Replace the line `# EXAMPLES (filled in by the /scaffold skill)` with one block per example
that is a complete input paired with a final answer for part 1. An example stated inline in prose
(a whole input with its answer in the same paragraph) counts too; use the input verbatim plus a
trailing newline as the block text:

```python
EXAMPLE_1 = example(r"""
<code block text, verbatim>
""")


def test_example_1() -> None:
    check_part1(DayNN, EXAMPLE_1, "<value>")
    check_part2(DayNN, EXAMPLE_1, None)
```

- Use only the answer the page explicitly states for that example. Skip illustrative fragments.
  If the answer is not explicitly stated, do not guess: leave `None` as the expected value and say so in the
  report.
- Use the raw triple-quoted form shown (`r"""` + newline) so backslashes survive. Keep the
  block text byte-exact, including the trailing newline.
- Fill `check_part2` only when the page explicitly states a part 2 answer; otherwise keep `None`.
- Add `example` to the existing `from aoc2026.testing import ...` line (keep names alphabetical).
- Name tests `test_example_1`, `test_example_2`, ... (step 3b may add a `_part1`/`_part2` suffix
  after pruning). Keep the `test_puzzle_input` test as is.

## 3b. Prune `None` example expectations (only after the part 2 refresh)

Only when `--refresh-page` was requested, once the part 2 answers are filled in: in the example
tests (never `test_puzzle_input`), delete every `check_part1(...)`/`check_part2(...)` line whose
expected value is `None`. If that leaves an example test with no checks, delete the whole test and
its `EXAMPLE_N = example(...)` block. Keep the remaining numbering as is. If an example test is
left with checks for only one part, rename it to include that part: `test_example_N_part1` or
`test_example_N_part2` (the `EXAMPLE_N` constant keeps its name). A test that still checks both
parts keeps the plain `test_example_N` name. Without `--refresh-page`,
keep the `None` placeholders (part 2 answers may still appear later).

## 4. Report

One line: created files and the number of example tests, plus which tests (by name) still have a
`None` expectation (after a `--refresh-page` prune: which checks were removed, by test name). Never quote or describe puzzle content, example values, or reasoning about
the puzzle in the report. Do not run the tests, build, or suggest next steps.
