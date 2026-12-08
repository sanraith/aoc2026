from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/8
class Day08(Solution, year=2026, day=8, title="Word Pass"):
    def part1(self, input: str) -> Answer:
        seed, start, length = self.parse(input)
        pwd = seed
        step = 0
        while len(pwd) < start + length + 1:
            start_ex = None if step == 0 else step - 1
            end_in = step * 2
            pwd += pwd[end_in:start_ex:-1]
            step += 1
            print(pwd)
        return pwd[start - 1 : start + length - 1]

    def part2(self, input: str) -> Answer:
        return None

    def parse(self, input: str):
        lines = self.get_lines(input)
        seed = lines[0].split(": ")[1]
        start = int(lines[1].split(": ")[1])
        length = int(lines[2].split(": ")[1])
        return seed, start, length
