import math

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/8
class Day08(Solution, year=2026, day=8, title="Word Pass"):
    def part1(self, input: str) -> Answer:
        seed, start, length = self.parse(input)
        return self.solve(seed, start, length)

    def part2(self, input: str) -> Answer:
        seed, start, length = self.parse(input)
        return self.solve(seed, start + 100_000_000_000_000, length)

    def solve(self, seed: str, start: int, length: int) -> str:
        chars = [self.resolve_char(seed, i) for i in range(start - 1, start + length - 1)]
        return "".join(chars)

    def resolve_char(self, seed: str, pos: int) -> str:
        if pos < len(seed):
            return seed[pos]
        _, delta, tri_root = self.preceding_triangle_num(pos - len(seed))
        section_start = tri_root
        section_length = section_start + 1
        section_end_inclusive = section_start + section_length - 1
        source_pos = section_end_inclusive - delta
        return self.resolve_char(seed, source_pos)

    def preceding_triangle_num(self, num: int) -> tuple[int, int, int]:
        root = self.triangle_number_root(num)
        tri_num = int(root * (root + 1) / 2)
        delta = num - tri_num
        return tri_num, delta, root

    def triangle_number_root(self, tri_num: int) -> int:
        return int((math.sqrt(8 * float(tri_num) + 1) - 1) / 2)

    def parse(self, input: str) -> tuple[str, int, int]:
        lines = self.get_lines(input)
        seed = lines[0].split(": ")[1]
        start = int(lines[1].split(": ")[1])
        length = int(lines[2].split(": ")[1])
        return seed, start, length
