from aoc2026.solutions.day05 import Day05
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/5

EXAMPLE_1 = example(r"""
[9] [*9] [/2] [1->9] [oct] [bksp]
""")


def test_example_1() -> None:
    check_part1(Day05, EXAMPLE_1, "4268")
    check_part2(Day05, EXAMPLE_1, "35332647")


def test_puzzle_input() -> None:
    data = puzzle_input(Day05)
    check_part1(Day05, data, 28566)
    check_part2(Day05, data, 40567454)
