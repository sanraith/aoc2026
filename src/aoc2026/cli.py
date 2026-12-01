"""Command line entry point: select which day(s) to run."""

import argparse
import sys
from collections.abc import Sequence

from aoc2026 import registry
from aoc2026.config import Config, ConfigError, load_config
from aoc2026.runner import run_entry


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc2026", description="Advent of Code 2026 runner")
    parser.add_argument(
        "-y", "--year", type=int, help="year to run (default: eventYear from config)"
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("-d", "--day", type=int, help="run a single day")
    selection.add_argument("-l", "--last", action="store_true", help="run the last implemented day")
    selection.add_argument("-a", "--all", action="store_true", help="run all implemented days")
    return parser


def _run_day(year: int, day: int, config: Config) -> None:
    registry.discover([day])
    if (entry := registry.find(year, day)) is None:
        print(f"Selected day ({year}-12-{day:02}) is not implemented yet!")
        return
    run_entry(entry, config)


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        config = load_config()
    except ConfigError as error:
        print(error, file=sys.stderr)
        return 1

    year: int = args.year if args.year is not None else config.event_year
    print(f"--- Advent of Code {year} ---")

    if args.day is not None:
        _run_day(year, args.day, config)
        return 0

    registry.discover()
    entries = [e for e in registry.entries() if e.puzzle.year == year]
    if not entries:
        print("No solutions are implemented yet!")
    elif args.last:
        print("Running last day...")
        run_entry(entries[-1], config)
    else:
        print("Running all days...")
        for entry in entries:
            run_entry(entry, config)
    return 0
