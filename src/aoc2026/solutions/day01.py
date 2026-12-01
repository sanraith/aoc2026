import math
from collections import Counter, defaultdict

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/1
class Day01(Solution, year=2026, day=1, title="Dusty Shed"):
    def part1(self, input: str) -> Answer:
        counts: defaultdict[int, int] = defaultdict(int)
        for x in self.parse(input):
            counts[x] += 1
        common = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:3]
        return math.prod([k for k, _ in common])

    def part2(self, input: str) -> Answer:
        counter = Counter(self.parse(input))
        return math.prod([k for k, _ in counter.most_common()[-3:]])

    def parse(self, input: str) -> list[int]:
        return [int(line) for line in self.get_lines(input)]
