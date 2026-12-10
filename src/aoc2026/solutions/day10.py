from collections import defaultdict, deque
from dataclasses import dataclass, field

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/10
class Day10(Solution, year=2026, day=10, title="Icy Expanse"):
    def part1(self, input: str) -> Answer:
        maps = self.parse(input)
        product = 1
        for map in maps:
            robots = [p for p, t in map.tiles.items() if t == ROBOT]
            product *= sum([self.shortest_path(r, map) for r in robots])
        return product

    def part2(self, input: str) -> Answer:
        return None

    def shortest_path(self, start: Point, map: Map):
        visited: set[Point] = set()
        queue = deque([(start, 0)])
        while queue:
            pos, dist = queue.pop()
            visited.add(pos)
            if map.tiles[pos] == SHELTER:
                return dist

            for next_pos in (
                next_pos
                for d in DIRECTIONS
                if (next_pos := pos + d) not in visited and map.tiles[next_pos] != CRYSTAL
            ):
                queue.append((next_pos, dist + 1))
        return 0

    def parse(self, input: str) -> list[Map]:
        maps_raw = input.split("\n\n")
        maps: list[Map] = []
        for map_raw in maps_raw:
            lines = self.get_lines(map_raw)
            map = Map(width=len(lines[0]), height=len(lines))
            for y, line in enumerate(lines):
                for x, c in enumerate(line):
                    map.tiles[Point(x, y)] = c
            maps.append(map)
        return maps


@dataclass
class Map:
    width: int
    height: int
    tiles: defaultdict[Point, str] = field(default_factory=lambda: defaultdict(lambda: CRYSTAL))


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


type Direction = Point
DOWN = Point(0, 1)
RIGHT = Point(1, 0)
UP = Point(0, -1)
LEFT = Point(-1, 0)
DIRECTIONS: list[Direction] = [UP, RIGHT, DOWN, LEFT]
DIRECTIONSET: frozenset[Direction] = frozenset(DIRECTIONS)
SHELTER = "S"
PATH = "."
CRYSTAL = "#"
ROBOT = "@"
