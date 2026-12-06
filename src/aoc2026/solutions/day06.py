from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/6
class Day06(Solution, year=2026, day=6, title="Obscured Airfield"):
    def part1(self, input: str) -> Answer:
        conns = self.parse(input)
        corners = {a for a, b_set in conns.items() if len(b_set) == 2}

        middle_candidates: set[tuple[int, int]] = set()
        for corner in corners:
            dists = self.distances(corner, conns)
            candidates = {(b, d) for (_, b), d in dists.items() if b not in corners}
            if len(middle_candidates) == 0:
                middle_candidates = candidates
            middle_candidates &= candidates
            if len(middle_candidates) == 1:
                return middle_candidates.pop()[0]
        return -1

    def part2(self, input: str) -> Answer:
        target = 2026
        inv_grid = {1: Point(47, 30), 2: Point(29, 59), 3: Point(56, 35)}
        grid: dict[Point, int] = {p: k for k, p in inv_grid.items()}

        conns = self.parse(input)
        locked_dists: dict[tuple[int, int], int] = dict()  # id_a -> id_b: dist
        for i, id in enumerate(conns):
            self.context().progress(i * 0.9, len(conns))
            locked_dists.update(self.distances(id, conns))
        if self.backtrack(1, conns, grid, inv_grid, locked_dists):
            # self.visualize(inv_grid)
            return f"{inv_grid[target].x},{inv_grid[target].y}"
        return -1

    def distances(
        self, start: int, conns: defaultdict[int, set[int]]
    ) -> dict[tuple[int, int], int]:
        queue = deque([(start, 0)])
        dists: dict[tuple[int, int], int] = dict()
        while queue:
            item, dist = queue.popleft()
            if (start, item) in dists:
                continue
            dists[start, item] = dist
            for next_item in conns[item]:
                queue.append((next_item, dist + 1))
        return dists

    def backtrack(
        self,
        id: int,
        conns: defaultdict[int, set[int]],
        grid: dict[Point, int],
        inv_grid: dict[int, Point],
        distances: dict[tuple[int, int], int],
    ) -> bool:

        pos = inv_grid[id]

        for next_id in (nid for nid in conns[id] if nid not in inv_grid):
            for next_pos in (pos + d for d in DIRECTIONS if pos + d not in grid):
                if all(
                    inv_grid[lid].manhattan(next_pos) == distances[lid, next_id] for lid in inv_grid
                ):
                    grid[next_pos] = next_id
                    inv_grid[next_id] = next_pos
                    if self.backtrack(next_id, conns, grid, inv_grid, distances):
                        break
                    else:
                        inv_grid.pop(next_id)
                        grid.pop(next_pos)
            if next_id not in inv_grid:
                return False
        return True

    def visualize(self, g: dict[int, Point]):
        grid = {v: k for k, v in g.items()}
        for y in range(100):
            for x in range(100):
                if Point(x, y) in grid:
                    print("x", end="")
                else:
                    print(".", end="")
            print()

    def parse(self, input: str):
        conns: dict[int, set[int]] = defaultdict(set)
        for a_str, items in [x.split("-") for x in self.get_lines(input)]:
            a, b_list = int(a_str), list(map(int, items.split(",")))
            for b in b_list:
                conns[a].add(b)
                conns[b].add(a)
        return conns


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __iter__(self):
        yield self.x
        yield self.y

    def __add__(self, other: Point):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Point):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, k: int):  # Vec * number
        return Point(self.x * k, self.y * k)

    def manhattan(self, other: Point) -> int:
        return abs(other.x - self.x) + abs(other.y - self.y)


DIRECTIONS = [Point(0, 1), Point(1, 0), Point(0, -1), Point(-1, 0)]
