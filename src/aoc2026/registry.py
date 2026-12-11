"""Registry of implemented days.

The runner only depends on this module: whatever form a day's solution takes, it ends up
here as a `Puzzle` plus a factory producing something with `part1` / `part2`.
"""

import importlib
import pkgutil
import sys
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Protocol

import aoc2026.solutions as solutions_package

type Answer = int | str | None
"""Whole number or string result for a puzzle part. `None` means "not implemented yet"."""


class Solver(Protocol):
    def part1(self, input: str) -> Answer: ...
    def part2(self, input: str) -> Answer: ...


@dataclass(frozen=True, slots=True)
class Puzzle:
    year: int
    day: int
    title: str

    @property
    def url(self) -> str:
        return f"https://adventofcode.com/{self.year}/day/{self.day}"


@dataclass(frozen=True, slots=True)
class Entry:
    puzzle: Puzzle
    create: Callable[[], Solver]


_entries: dict[tuple[int, int], Entry] = {}


def register(puzzle: Puzzle, create: Callable[[], Solver]) -> None:
    _entries[(puzzle.year, puzzle.day)] = Entry(puzzle, create)


def entries() -> list[Entry]:
    return [_entries[key] for key in sorted(_entries)]


def find(year: int, day: int) -> Entry | None:
    return _entries.get((year, day))


def discover(days: Iterable[int] | None = None) -> None:
    """Import the `aoc2026.solutions.dayNN` modules so they register themselves.

    A module that fails to import is reported and skipped, so one broken day does not
    prevent running the others.
    """
    wanted = None if days is None else {f"day{day:02}" for day in days}
    for module in pkgutil.iter_modules(solutions_package.__path__):
        if wanted is not None and module.name not in wanted:
            continue
        try:
            importlib.import_module(f"{solutions_package.__name__}.{module.name}")
        except Exception as error:  # noqa: BLE001 - report any failure, keep going
            print(
                f"Failed to import {module.name}: {type(error).__name__}: {error}", file=sys.stderr
            )
