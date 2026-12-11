from collections import defaultdict, deque
from dataclasses import dataclass

from aoc2026.solution import Answer, Solution

type Grid = defaultdict[Point, str]
type Direction = Point


# https://adventofcode.com/2026/day/9
class Day09(Solution, year=2026, day=9, title="Peaceful Parlor"):
    def part1(self, input: str) -> Answer:
        return self.calc_print_time(self.deduce_grid(self.parse(input)))

    def part2(self, input_in: str) -> Answer:
        input = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""
        input = input_in

        """
        Plan A
        find strings
        find empty islands
        fill each island by connecting strings
        - there can be only one resulting
        - can we validate locally?
        there must be only one solution possible, or only one with equivalent "value"

        OR
        there is a limited number of VALID combinations for each island. Find all(with backtrack), backtrack all solutions
        """
        grid = self.deduce_grid(self.parse(input))
        self.visualize(grid)
        self.find_strings(grid)
        self.asd(self.deduce_grid(self.parse(input)))
        return None

    def find_strings(self, grid: Grid):
        processed: set[Point] = set()
        strings: list[tuple[list[Point], list[Point]]] = []
        for pos in [p for p, t in grid.items() if t != OBS and t != DMG]:
            if pos in processed:
                continue
            conns = TILES_TO_CONNECTIONS[grid[pos]]
            if dir := next((d for d in conns if grid[pos + d] == DMG), None):
                ends, string = self.walk_string(pos, dir, grid)
                processed.update(string)
                strings.append((ends, string))
                print(ends, string)
            pass
        pass

    #  End direction is represented as point away from string end points <- ----- ->
    def walk_string(self, start: Point, dir_out: Direction, grid: Grid):
        string: list[Point] = []
        ends: list[Point] = [start + dir_out]
        dir_in = -dir_out
        next_pos: Point | None = start
        while True:
            if grid[next_pos] == DMG:
                ends.append(next_pos)
                return ends, string
            string.append(next_pos)
            dir_in = next(c for c in TILES_TO_CONNECTIONS[grid[next_pos]] if c != -dir_in)
            next_pos = next_pos + dir_in

    def asd(self, grid: Grid):
        empty = {p for p, t in grid.items() if t == DMG}
        island_start_queue = deque(empty)
        visited: set[Point] = set()
        print("Discovering islands...")
        island_count = 0
        while island_start_queue:
            island_start = island_start_queue.pop()
            if island_start in visited:
                continue
            island_count += 1

            island_visited_set: set[Point] = set()
            island_queue = deque([island_start])
            while island_queue:
                tile_pos = island_queue.pop()
                if tile_pos in island_visited_set or grid[tile_pos] != DMG:
                    continue
                visited.add(tile_pos)
                island_visited_set.add(tile_pos)
                for next_pos in (tile_pos + d for d in DIRECTIONS):
                    island_queue.append(next_pos)

            print(f"Discovered island #{island_count}, size: {len(island_visited_set)}:")
            island = sorted(
                list(island_visited_set),
                key=lambda p: sum(1 for d in DIRECTIONS if grid[p + d] != DMG),
                reverse=True,
            )
            valid_versions = self.valid_island_versions(island, [], grid)
            for v in valid_versions:
                print(v)
                # for i, t in enumerate(v):
                #     grid[island[i]] = t
                # self.visualize(grid)
            print()

            # example = valid_versions[0]
            # for i, t in enumerate(example):
            #     grid[island[i]] = t
            # self.visualize(grid)

        pass

    def valid_island_versions(
        self, island_points: list[Point], island_current: list[str], grid: Grid
    ) -> list[str]:
        if len(island_current) == len(island_points):
            return ["".join(island_current)]

        result: list[str] = []
        curr_id = len(island_current)
        pos = island_points[curr_id]
        forced_connections = frozenset(
            {
                d
                for d in DIRECTIONS
                if -d in TILES_TO_CONNECTIONS[tile := grid[pos + d]] and tile != DMG
            }
        )
        if len(forced_connections) > 2:
            return []
        else:
            total_connections = frozenset(
                {d for d in DIRECTIONS if -d in TILES_TO_CONNECTIONS[tile := grid[pos + d]]}
            )
            for tile in [
                t
                for c, t in CONNECTIONS_TO_TILE.items()
                if c.issubset(total_connections)
                and forced_connections.issubset(c)
                and t != OBS
                and t != DMG
            ]:
                island_current.append(tile)
                backup = grid[pos]
                grid[pos] = tile
                result += self.valid_island_versions(island_points, island_current, grid)
                island_current.pop()
                grid[pos] = backup

        return result

    def calc_print_time(self, grid: Grid) -> int:
        return sum(TILE_PRINT_TIMES[t] * (1 + p.x * 1000 + p.y) for p, t in grid.items())

    def deduce_grid(self, grid: Grid) -> Grid:
        empty = {p for p, t in grid.items() if t == DMG}
        prev_count = len(empty) + 1
        # self.visualize(grid)

        while len(empty) < prev_count:
            prev_count = len(empty)
            for pos in list(empty):
                if self.deduce_tile(pos, grid):
                    empty.remove(pos)

        # self.visualize(grid)
        return grid

    def deduce_tile(self, pos: Point, grid: Grid) -> str | None:
        if grid[pos] == DMG:
            connections = frozenset(
                {d for d in DIRECTIONS if -d in TILES_TO_CONNECTIONS[grid[pos + d]]}
            )
            if len(connections) == 2:  # corners
                connector = CONNECTIONS_TO_TILE[connections]
                grid[pos] = connector
                return connector
            elif len(connections) > 2:  # edges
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
DIRECTIONS: list[Direction] = [UP, RIGHT, DOWN, LEFT]
DIRECTIONSET: frozenset[Direction] = frozenset(DIRECTIONS)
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
