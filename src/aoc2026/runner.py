import argparse
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc2026", description="Advent of Code 2026 runner")
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--day", type=int, help="run a single day")
    target.add_argument("--last", action="store_true", help="run the latest day")
    target.add_argument("--all", action="store_true", help="run every day")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(f"Not implemented yet: {args}")
    return 0
