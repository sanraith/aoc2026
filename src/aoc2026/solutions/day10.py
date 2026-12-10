import heapq
from collections import defaultdict, deque
from dataclasses import dataclass, field

from aoc2026.solution import Answer, Solution

PATH, CRYSTAL, ROBOT, SHELTER = ".#@S"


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
        maps = self.parse(input)
        product = 1
        for i, map in enumerate(maps):
            self.context().progress(i, len(maps))
            robots = [p for p, t in map.tiles.items() if t == ROBOT]
            product *= self.shortest_broadcast_path(robots, map)
        return product

    def shortest_broadcast_path(self, robots: list[Point], map: Map) -> int:
        shelters = [p for p, t in map.tiles.items() if t == SHELTER]
        dist_from_shelter: defaultdict[Point, int] = defaultdict(int)
        for d in (self.distances(s, map) for s in shelters):
            dist_from_shelter.update(d)

        visited: dict[tuple[Point, ...], int] = {}
        queue: list[tuple[int, int, int, tuple[Point, ...]]] = []
        item = (0, 0, self.max_distance(tuple(robots), dist_from_shelter), tuple(robots))
        heapq.heappush(queue, item)

        while queue:
            _, steps, dist, pos_list = heapq.heappop(queue)
            visited[pos_list] = steps
            if dist == 0:
                return steps

            for d in DIRECTIONS:
                next_pos_list = tuple(p + d if map.tiles[p + d] != CRYSTAL else p for p in pos_list)
                visited_steps = visited.get(next_pos_list)
                next_steps = steps + 1
                if visited_steps is None or visited_steps > next_steps:
                    visited[next_pos_list] = next_steps
                    next_dist = self.max_distance(next_pos_list, dist_from_shelter)
                    next_score = next_steps + next_dist
                    item = (next_score, next_steps, next_dist, next_pos_list)
                    heapq.heappush(queue, item)
        return 0

    def max_distance(
        self, robots: tuple[Point, ...], dist_from_shelter: defaultdict[Point, int]
    ) -> int:
        return max(dist_from_shelter[p] for p in robots)

    def distances(self, start: Point, map: Map):
        visited: dict[Point, int] = dict()
        queue = deque([(start, 0)])
        while queue:
            pos, dist = queue.pop()
            visited[pos] = dist
            for next_pos in (
                next_pos
                for d in DIRECTIONS
                if (next_pos := pos + d) not in visited and map.tiles[next_pos] != CRYSTAL
            ):
                queue.append((next_pos, dist + 1))
        return visited

    def shortest_path(self, start: Point, map: Map, target: str = SHELTER) -> int:
        visited: set[Point] = set()
        queue = deque([(start, 0)])
        while queue:
            pos, dist = queue.pop()
            visited.add(pos)
            if map.tiles[pos] == target:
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

    def __lt__(self, other: Point) -> bool:
        vec = other - self
        return vec.x <= 0 and vec.y <= 0

    def manhattan(self, other: Point) -> int:
        return abs(other.x - self.x) + abs(other.y - self.y)


type Direction = Point
DOWN = Point(0, 1)
RIGHT = Point(1, 0)
UP = Point(0, -1)
LEFT = Point(-1, 0)
DIRECTIONS: list[Direction] = [UP, RIGHT, DOWN, LEFT]
