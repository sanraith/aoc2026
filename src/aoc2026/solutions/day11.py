from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/11
class Day11(Solution, year=2026, day=11, title="Sprawling Warehouse"):
    def part1(self, input: str) -> Answer:
        lines = [f"{l} else acc" if "if" in l else l for l in self.get_lines(input)]
        expressions = [l.split("= ")[1] for l in lines]
        acc = 2026
        for line in expressions:
            acc = int(eval(line))
        return acc

    def part2(self, input: str) -> Answer:
        return None
