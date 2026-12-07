import re
from abc import ABC, abstractmethod
from collections import Counter
from dataclasses import dataclass

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/7
class Day07(Solution, year=2026, day=7, title="Lava Flows"):
    def part1(self, input: str) -> Answer:
        locs = self.parse(input)
        return str(locs["SHOVEL"].find(locs, {}))

    def part2(self, input: str) -> Answer:
        locs = self.parse(input)
        return str(locs["X"].find(locs, {}))

    def parse(self, input: str):
        loc_types: list[type[Location]] = [ConstLoc, RelLoc, BetweenLoc]
        locs = [
            next(loc for loc in (loc.parse(line) for loc in loc_types) if loc is not None)
            for line in self.get_lines(input)
        ]

        counts = Counter(a.name for a in locs)
        dupes = {a: counts[a.name] for a in locs if counts[a.name] > 1}
        print(dupes)

        return {loc.name: loc for loc in locs}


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
class Location(ABC):
    name: str

    @abstractmethod
    def find(self, locs: dict[str, Location], map: dict[str, Point]) -> Point: ...

    @staticmethod
    @abstractmethod
    def parse(inst_str: str) -> Location | None: ...


@dataclass(frozen=True)
class ConstLoc(Location):
    name: str
    pos: Point

    def find(self, locs: dict[str, Location], map: dict[str, Point]) -> Point:
        if self.name not in map:
            map[self.name] = self.pos
        return self.pos

    @staticmethod
    def parse(inst_str: str) -> Location | None:
        m = re.fullmatch(r"(\S+) is at (\d+),(\d+)", inst_str)
        return ConstLoc(m.group(1), Point(int(m.group(2)), int(m.group(3)))) if m else None


@dataclass(frozen=True)
class RelLoc(Location):
    name: str
    rel_pos: Point
    other_name: str

    def find(self, locs: dict[str, Location], map: dict[str, Point]) -> Point:
        if self.name not in map:
            other = locs[self.other_name].find(locs, map)
            pos = other + self.rel_pos
            map[self.name] = pos
        return map[self.name]

    @staticmethod
    def parse(inst_str: str) -> Location | None:
        m = re.fullmatch(r"(\S+) is ([+-]\d+),([+-]\d+) from (\S+)", inst_str)
        return (
            RelLoc(m.group(1), Point(int(m.group(2)), int(m.group(3))), m.group(4)) if m else None
        )


@dataclass(frozen=True)
class BetweenLoc(Location):
    name: str
    a_name: str
    b_name: str

    def find(self, locs: dict[str, Location], map: dict[str, Point]) -> Point:
        if self.name not in map:
            a = locs[self.a_name].find(locs, map)
            b = locs[self.b_name].find(locs, map)
            map[self.name] = (a + b) / 2
        return map[self.name]

    @staticmethod
    def parse(inst_str: str) -> Location | None:
        m = re.fullmatch(r"(\S+) is between (\S+) and (\S+)", inst_str)
        return BetweenLoc(m.group(1), m.group(2), m.group(3)) if m else None
