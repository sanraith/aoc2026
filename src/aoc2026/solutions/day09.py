from collections import defaultdict
from dataclasses import dataclass

from aoc2026.solution import Answer, Solution

type Grid = defaultdict[Point, str]
type Direction = Point


# https://adventofcode.com/2026/day/9
class Day09(Solution, year=2026, day=9, title="Peaceful Parlor"):
    def part1(self, input: str) -> Answer:
        return self.calc_print_time(self.deduce_grid(self.parse(input)))

    def part2(self, input: str) -> Answer:
        return None

    def calc_print_time(self, grid: Grid) -> int:
        return sum(TILE_PRINT_TIMES[t] * (1 + p.x * 1000 + p.y) for p, t in grid.items())

    def deduce_grid(self, grid: Grid) -> Grid:
        empty = {p for p, t in grid.items() if t == DMG}
        filled: set[Point] = set()
        prev_count = len(empty) + 1
        self.visualize(grid)

        while len(empty) < prev_count:
            prev_count = len(empty)
            for pos in list(empty):
                if self.deduce_tile(pos, grid):
                    empty.remove(pos)
                    filled.add(pos)

        self.visualize(grid)
        return grid

    def deduce_tile(self, pos: Point, grid: Grid) -> str | None:
        if grid[pos] == DMG:
            connections = frozenset(
                {d for d in DIRECTIONS if -d in TILES_TO_CONNECTIONS[grid[pos + d]]}
            )
            if len(connections) == 2:
                connector = CONNECTIONS_TO_TILE[connections]
                grid[pos] = connector
                return connector
            elif len(connections) > 2:
                connections = frozenset(
                    {
                        d
                        for d in DIRECTIONS
                        if -d in TILES_TO_CONNECTIONS[grid[pos + d]]
                        if grid[pos + d] != DMG
                    }
                )
                if len(connections) == 2:
                    connector = CONNECTIONS_TO_TILE[connections]
                    grid[pos] = connector
                    return connector
        return None

    def visualize(self, grid: Grid):
        PRETTIER_MAP = {"F": "┌", "7": "┐", "L": "└", "J": "┘", ".": "·"}
        width = max([p.x for p in grid]) + 1
        height = max([p.y for p in grid]) + 1
        for y in range(height):
            for x in range(width):
                t = grid[Point(x, y)]
                print(PRETTIER_MAP.get(t, t), end="")
            print()
        print()

    def parse(self, input: str) -> Grid:
        lines = self.get_lines(input)
        grid: defaultdict[Point, str] = defaultdict(lambda: OBS)
        for y, line in enumerate(lines):
            for x, c in enumerate(line):
                grid[Point(x, y)] = c
        return grid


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

    def __neg__(self):
        return Point(self.x * -1, self.y * -1)

    def manhattan(self, other: Point) -> int:
        return abs(other.x - self.x) + abs(other.y - self.y)


DOWN = Point(0, 1)
RIGHT = Point(1, 0)
UP = Point(0, -1)
LEFT = Point(-1, 0)
DIRECTIONS: list[Point] = [UP, RIGHT, DOWN, LEFT]
OBS = "#"
HOR = "-"
VER = "|"
DMG = "."
TILES_TO_CONNECTIONS: dict[str, frozenset[Direction]] = {
    OBS: frozenset(),
    VER: frozenset({UP, DOWN}),
    HOR: frozenset({LEFT, RIGHT}),
    DMG: frozenset(DIRECTIONS),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({UP, LEFT}),
}
CONNECTIONS_TO_TILE = {frozenset(v): k for k, v in TILES_TO_CONNECTIONS.items()}
TILE_PRINT_TIMES = defaultdict(
    lambda: 0,
    {
        VER: 2,
        HOR: 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    },
)
