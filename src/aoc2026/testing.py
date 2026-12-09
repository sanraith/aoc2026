"""Helpers that keep per-day test files down to the bare minimum."""

import pytest

from aoc2026.config import load_config
from aoc2026.registry import Answer
from aoc2026.solution import Solution


def example(text: str) -> str:
    """Strip the single leading newline of a triple-quoted example block."""
    return text.removeprefix("\n")


def check_part1(day: type[Solution], data: str, expected: Answer) -> None:
    _check(day, 1, data, expected)


def check_part2(day: type[Solution], data: str, expected: Answer) -> None:
    _check(day, 2, data, expected)


def puzzle_input(day: type[Solution]) -> str:
    """The downloaded puzzle input; skips the test when it has not been scaffolded."""
    path = load_config().input_path(day.day)
    if not path.is_file():
        pytest.skip(f"puzzle input not found: {path}")
    return path.read_text(encoding="utf-8")


def _check(day: type[Solution], part: int, data: str, expected: Answer) -> None:
    """`expected=None` (not known yet) or an unimplemented part asserts nothing."""
    solution = day()
    actual = solution.part1(data) if part == 1 else solution.part2(data)
    if expected is not None and actual is not None:
        assert str(actual) == str(expected), f"part {part}: expected {expected!r}, got {actual!r}"
