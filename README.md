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

## AI usage

AI assistance is used strictly for the framework (scaffolding, runner, tooling) and language related questions.
All puzzle solutions are written entirely by hand, without AI help.
