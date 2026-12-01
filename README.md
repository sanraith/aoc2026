# aoc2026

Solutions for Advent of Code 2026.

## Setup

Requires Python 3.12 or newer. All commands run from the repository root.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

If activation is blocked, allow local scripts once with
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. In `cmd.exe`, use `.venv\Scripts\activate.bat`.

### macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

### Daily use

- Dev tools: `pyright` (type check), `ruff check` / `ruff format` (lint / format), `pytest` (tests).
- Configuration lives in `pyproject.toml`.

### Configuration

Save your session cookie in `aoc2026.config.json`:

```json
{
  "eventYear": 2026,
  "sessionCookie": "your_session_cookie_here",
  "copyResultToClipboard": true
}
```

### Scaffolding a new day

- Scaffold a day: `python -m aoc2026.scaffold -d 5` (or `/scaffold 5` in Claude Code to also fill in the example tests cases using the examples from the puzzle description)
- Re-download the puzzle page to get part 2 after solving part 1: `python -m aoc2026.scaffold -d 5 --refresh-page`

Scaffolding creates the empty solution, test, and the gitignored puzzle input files.
Existing files are never overwritten.

### Running solutions

- Run a specific day: `python -m aoc2026 -d 1`
- Run the last implemented day: `python -m aoc2026 -l`
- Run all implemented days: `python -m aoc2026 -a`
- Show help: `python -m aoc2026 -h`

### Testing

Tests live in `tests/` and run with pytest (configured in `pyproject.toml`).

- Run all tests: `python -m -v pytest`
- Run one day: `python -m pytest -v tests/test_day01.py`
- Run a single test: `python -m pytest -v tests/test_day01.py::test_example_1`
- Filter by name: `python -m pytest -v -k example`

## Advent of Code Automation

This repository follows the automation guidelines on the
/r/adventofcode [community wiki](https://www.reddit.com/r/adventofcode/wiki/faqs/automation). Specifically:

- Outbound calls are only triggered manually, by `aoc2026.scaffold` (`src/aoc2026/scaffold.py`).
- All successful web requests are cached locally in `.cache/` by `CachedAocClient` and never requested again.
  The only exception is the explicit `--refresh-page` flag, which re-downloads the puzzle page (e.g. to get part 2).
- If you suspect your input is corrupted, you can manually request a fresh copy by deleting the corresponding file
  first from `input/`, then `.cache/` if the problem persists.
- The User-Agent header in `src/aoc2026/aoc_client.py` is set to me (
  `https://github.com/sanraith/aoc2026 by sanraith@users.noreply.github.com`) since I maintain this repository.

## AI usage

AI assistance is used strictly for the framework (scaffolding, runner, tooling) and language related questions.
All puzzle solutions are written entirely by hand, without AI help.
