import re
from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import dataclass

from z3 import Real, Reals, Solver, sat

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/7
class Day07(Solution, year=2026, day=7, title="Lava Flows"):
    def part1(self, input: str) -> Answer:
        return str(self.find("SHOVEL", input))

    def part2(self, input: str) -> Answer:
        return str(self.find("X", input))  # 18717,13967 not the right answer

    def find(self, target: str, input: str) -> Point | None:
        rules = self.parse(input)
        s = Solver()
        for rule in rules:
            match rule:
                case ConstLoc(x, p):
                    x, y = Reals(f"{x}x {x}y")
                    s.add(x == p.x)
                    s.add(y == p.y)
                case RelLoc(x, d, b):
                    ax, ay, bx, by = Reals(f"{x}x {x}y {b}x {b}y")
                    s.add(ax == bx + d.x)
                    s.add(ay == by + d.y)
                case BetweenLoc(x, a, b):
                    nx, ny, ax, ay, bx, by = Reals(f"{x}x {x}y {a}x {a}y {b}x {b}y")
                    s.add(2 * nx == ax + bx)
                    s.add(2 * ny == ay + by)
                case _:
                    pass

        if s.check() == sat:
            m = s.model()
            return Point(
                int(m[Real(f"{target}x")].as_fraction()), int(m[Real(f"{target}y")].as_fraction())
            )
        return None

    def parse(self, input: str):
        loc_types: list[type[Rule]] = [ConstLoc, RelLoc, BetweenLoc]
        loc_list = [
            next(loc for loc in (loc.parse(line) for loc in loc_types) if loc is not None)
            for line in self.get_lines(input)
        ]

        return loc_list


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __str__(self) -> str:
        return f"{self.x},{self.y}"

    def __iter__(self):
        yield self.x
        yield self.y

    def __add__(self, other: Point):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Point):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, k: int):  # Vec * number
        return Point(self.x * k, self.y * k)

    def __truediv__(self, k: int):  # Vec * number
        return Point(int(self.x / k), int(self.y / k))

    def manhattan(self, other: Point) -> int:
        return abs(other.x - self.x) + abs(other.y - self.y)


@dataclass(frozen=True)
class Rule(ABC):
    name: str

    @staticmethod
    @abstractmethod
    def parse(inst_str: str) -> Rule | None: ...


LocationDict = defaultdict[str, list[Rule]]


@dataclass(frozen=True)
class ConstLoc(Rule):
    name: str
    pos: Point

    @staticmethod
    def parse(inst_str: str) -> Rule | None:
        m = re.fullmatch(r"(\S+) is at (\d+),(\d+)", inst_str)
        return ConstLoc(m.group(1), Point(int(m.group(2)), int(m.group(3)))) if m else None


@dataclass(frozen=True)
class RelLoc(Rule):
    name: str
    delta: Point
    other: str

    @staticmethod
    def parse(inst_str: str) -> Rule | None:
        m = re.fullmatch(r"(\S+) is ([+-]\d+),([+-]\d+) from (\S+)", inst_str)
        return (
            RelLoc(m.group(1), Point(int(m.group(2)), int(m.group(3))), m.group(4)) if m else None
        )


@dataclass(frozen=True)
class BetweenLoc(Rule):
    name: str
    a: str
    b: str

    @staticmethod
    def parse(inst_str: str) -> Rule | None:
        m = re.fullmatch(r"(\S+) is between (\S+) and (\S+)", inst_str)
        return BetweenLoc(m.group(1), m.group(2), m.group(3)) if m else None
