from collections import defaultdict

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/3
class Day03(Solution, year=2026, day=3, title="Foggy Forest"):
    def part1(self, input: str) -> Answer:
        trees, rows, cols = self.parse(input)
        square_count = 0
        for x, y in trees:
            valid_horizontal_endpoints = {
                tx
                for tx in rows[y]
                if tx > x and y + tx - x in cols[x] and y + tx - x in cols[tx]
            }
            square_count += len(valid_horizontal_endpoints)
        return square_count

    def part2(self, input: str) -> Answer:
        tree_list, *_ = self.parse(input)
        trees = defaultdict(bool, {(x, y): True for x, y in tree_list})
        square_count = 0
        for tree_idx, (ax, ay) in enumerate(tree_list):
            candidates = [(bx, by) for bx, by in tree_list[tree_idx + 1 :] if bx > ax and by >= ay]
            for bx, by in candidates:
                dx = bx - ax
                dy = by - ay
                if trees[ax - dy, ay + dx] and trees[bx - dy, by + dx]:
                    square_count += 1
        return square_count

    def parse(self, input: str):
        trees: list[tuple[int, int]] = []
        rows: defaultdict[int, set[int]] = defaultdict(set)
        cols: defaultdict[int, set[int]] = defaultdict(set)
        for y, line in enumerate(self.get_lines(input)):
            for x, c in enumerate(line):
                if c == "#":
                    trees.append((x, y))
                    rows[y].add(x)
                    cols[x].add(y)
        return trees, rows, cols
