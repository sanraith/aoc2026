from collections import Counter

from aoc2026.solution import Answer, Solution

WAYPOINTS = "roygbv"
POSITIONS = {c: i for i, c in enumerate(WAYPOINTS)}


# https://adventofcode.com/2026/day/2
class Day02(Solution, year=2026, day=2, title="Fulminating Farmland"):
    def part1(self, input: str) -> Answer:
        pos = dist = 0
        for p in input.strip():
            next_pos = POSITIONS[p]
            dist += (next_pos if next_pos > pos else next_pos + len(WAYPOINTS)) - pos
            pos = next_pos

        return dist

    def part2(self, input: str) -> Answer:
        counts = Counter(input.strip())
        pos = dist = 0
        for _ in input.strip():
            next_pos = pos
            while counts[WAYPOINTS[next_pos]] == 0:
                next_pos = next_pos - 1 if next_pos > 0 else len(WAYPOINTS) - 1

            counts[WAYPOINTS[next_pos]] -= 1
            dist += (next_pos if next_pos > pos else next_pos + len(POSITIONS)) - pos
            pos = next_pos

        return dist

    # positions = [(x, i) for i, x in enumerate(self.get_line(input))]
    # groups = groupby(sorted(positions, key=lambda f: f[0]), key=lambda f: f[0])
    # grouped_positions = {c: [pos for _, pos in g] for c, g in groups}
    # print(grouped_positions)
