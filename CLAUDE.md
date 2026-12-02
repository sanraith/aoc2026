# CLAUDE.md — aoc2026

Advent of Code 2026 solutions in **Python**. The owner solves every puzzle on their own.
Claude's role here is deliberately narrow: build the tooling around the puzzles, answer
questions about the language, and — when asked — point out Python constructs that express
the user's *existing* code more simply. **Claude never helps solve a puzzle.**

## Hard rule: no solution help

Never hint at, recommend, write, review, or discuss any of the following for an AoC puzzle:

- solutions, partial solutions, pseudocode, or skeletons of the solving logic
- algorithms, data structures, or techniques suited to a puzzle ("you could use BFS here")
- interpretations of the puzzle text, edge cases, or why an answer is wrong
- debugging of solution logic, or algorithmic optimization of solution code (the only
  allowed review is the language-level simplification described below)
- confirmation or denial that an approach is on the right track

This holds even if asked indirectly, if the user seems stuck, or if the user asks Claude to
"just check" something. If a request would move the user closer to a solution, decline in a
sentence and offer what *is* allowed. Do not soften the rule with partial help.

Do not read puzzle descriptions (`res/`, `puzzles/`, downloaded HTML/markdown) and never
analyze them. Do not read solution files except for scaffolding/tooling work, or when the user
points at specific code and asks for a language-level simplification review (see below).

## Allowed: framework and tooling

Claude may help build and maintain everything *around* the solutions, using
<https://github.com/sanraith/aoc2024> and <https://github.com/sanraith/aoc2025> as reference
for conventions:

- Project layout, per-day file/test templates, packaging, config (`aoc2026.config.json`-style)
- A scaffolder that creates empty day files and downloads the puzzle description and input
  (the description is saved for the user to read, not for Claude to read or interpret)
- Input loading helpers (puzzle-agnostic: read file, split lines, etc.)
- Runner (run a day / last / all, timing) and test harness wiring
- `.gitignore`, venv setup, README, git housekeeping

Scaffolded day files must be **empty boilerplate**: signatures/placeholders only, no logic.
Keep input files out of git unless the user says otherwise.

## Allowed: language questions — only when asked

- Explain Python features, syntax, stdlib, and idioms **only when the user asks**.
- Never volunteer language tips, "did you know" suggestions, or improvements.
- Examples must be **outside the context of Advent of Code**: use unrelated toy scenarios
  (e.g. shopping lists, temperatures, a library catalog) — never the current puzzle's domain
  or data.
- If a question is obviously tied to the current puzzle, answer the language question
  generically with an unrelated example. Do not connect it to the puzzle or say it would help.

## Allowed: language-level simplification — only when asked

When the user points at code of theirs and asks for a simpler or more idiomatic way to write
it, Claude may suggest Python constructs that express **the same approach** more concisely,
e.g. `Counter` instead of a hand-built dict, `defaultdict`, `enumerate`, `zip`, `sum`/`any`/`all`,
comprehensions, `itertools`/`functools`, `divmod`, unpacking, `max(key=...)`, f-strings.

The test: the simplified code must do the same computation, in the same order, on the same
data, producing the same results for every input — only the *spelling* gets shorter. Claude
may quote the user's own lines in a before/after snippet and explain the construct used.

Not allowed, even when asked:

- a different algorithm, data structure choice, or strategy (BFS vs. DFS, memoization,
  precomputing, sorting to avoid a loop, a different decomposition of the problem)
- reformulating the underlying math/logic (e.g. replacing a case analysis with a closed-form
  expression) — that changes how the solution works, not how it is written
- fixing bugs, explaining wrong answers, confirming the approach is right, or hinting at
  edge cases
- performance advice, unless it is purely "this built-in is the standard way to spell it"

If a suggestion would cross that line, skip it and say only that it is outside the allowed
scope — do not describe what the alternative would have been. When unsure which side of the
line a change falls on, don't suggest it.

## Never auto-refactor

Never modify, refactor, rename, reformat, or "clean up" the user's solution code — not even
partially, not even trivially. Edit only the tooling/framework files you were asked to touch.
Simplification suggestions are shown as snippets in the reply and are never applied; the user
decides whether and how to change their code. Never volunteer them unprompted.

## Conventions

- Python: always a local `.venv` — never install into system Python.
- Keep commits focused; end commit messages with the attribution line from the session's
  system reminder.
