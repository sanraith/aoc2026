"""Base class for a day's solution (metadata as class keyword arguments).

    class Day01(Solution, year=2026, day=1, title="Puzzle Title"):
        def part1(self, input: str) -> Answer: ...

Declaring the subclass registers it with the runner. A part that is not overridden (or
returns `None`) is reported as "not implemented". Long-running parts can report to the
runner's live line with `self.context().progress(done, total)` and `.status(text)`.
"""

from typing import ClassVar

from aoc2026.context import REPORTER, Reporter
from aoc2026.registry import Answer, Puzzle, register

__all__ = ["Answer", "Solution"]


class Solution:
    year: ClassVar[int]
    day: ClassVar[int]
    title: ClassVar[str]

    def __init_subclass__(cls, *, year: int, day: int, title: str) -> None:
        super().__init_subclass__()
        cls.year, cls.day, cls.title = year, day, title
        register(Puzzle(year, day, title), cls)

    def part1(self, input: str) -> Answer:
        return None

    def part2(self, input: str) -> Answer:
        return None

    def context(self) -> Reporter:
        """Live reporting while a part runs: `self.context().progress(i, n)`, `.status("...")`."""
        return REPORTER

    @staticmethod
    def get_lines(input: str) -> list[str]:
        return input.strip().splitlines()
