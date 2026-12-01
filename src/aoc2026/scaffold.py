"""Scaffold a new day: download (cached) input + puzzle page, then create empty files.

    python -m aoc2026.scaffold -d 5 [-y 2026]

Creates `input/dayNN.txt` (gitignored), `src/aoc2026/solutions/dayNN.py`,
`tests/test_dayNN.py` and `.cache/<year>dayNN_examples.json` (the example candidates the
`/scaffold` skill uses to fill in the test file). Existing solution/test files are never
overwritten.
"""

import argparse
import json
import sys
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path

from aoc2026.aoc_client import AocError, CachedAocClient, Fetch
from aoc2026.config import Config, ConfigError, load_config
from aoc2026.puzzle_page import parse_candidates

TEMPLATES_DIR = "templates"


def _render(template: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        template = template.replace(key, value)
    return template


def _create(path: Path, content: str) -> bool:
    if path.exists():
        print(f"Skipped (already exists): {path}")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Created: {path}")
    return True


def scaffold(
    config: Config, year: int, day: int, fetch: Fetch | None = None, refresh_page: bool = False
) -> None:
    client = CachedAocClient(config, fetch)
    data = client.puzzle_input(year, day)
    page = client.puzzle_page(year, day, refresh=refresh_page)

    input_path = config.input_path(day)
    if not input_path.exists():
        input_path.parent.mkdir(parents=True, exist_ok=True)
        input_path.write_text(data, encoding="utf-8", newline="")
        print(f"Created: {input_path}")

    candidates = parse_candidates(page)
    if not candidates.title:
        raise AocError("Could not find the puzzle title in the downloaded page.")

    values = {
        "__YEAR__": str(year),
        "__DAY__": str(day),
        "__DAY_PADDED__": f"{day:02}",
        "__TITLE__": json.dumps(candidates.title, ensure_ascii=False),
        "__PUZZLE_URL__": f"https://adventofcode.com/{year}/day/{day}",
    }
    templates = config.base_path / TEMPLATES_DIR
    solution = _render((templates / "day.py.template").read_text(encoding="utf-8"), values)
    test = _render((templates / "test_day.py.template").read_text(encoding="utf-8"), values)
    _create(config.base_path / "src" / "aoc2026" / "solutions" / f"day{day:02}.py", solution)
    _create(config.base_path / "tests" / f"test_day{day:02}.py", test)

    examples_path = client.cached_path(year, day, "examples").with_suffix(".json")
    examples_path.write_text(
        json.dumps(candidates.to_json_object(), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Wrote example candidates: {examples_path}")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aoc2026.scaffold", description="Scaffold a new Advent of Code day."
    )
    parser.add_argument("-y", "--year", type=int, help="year (default: eventYear from config)")
    parser.add_argument("-d", "--day", type=int, help="day (default: today's day, in December)")
    parser.add_argument(
        "--refresh-page",
        action="store_true",
        help="re-download the puzzle page even if cached (e.g. to get part 2 after solving part 1)",
    )
    args = parser.parse_args(argv)

    try:
        config = load_config()
        year: int = args.year if args.year is not None else config.event_year
        day: int | None = args.day
        if day is None:
            today = datetime.now(UTC)
            if today.month != 12:
                parser.error("--day is required outside of December")
            day = today.day
        if not 1 <= day <= 25:
            parser.error("--day must be between 1 and 25")
        scaffold(config, year, day, refresh_page=args.refresh_page)
    except (ConfigError, AocError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
