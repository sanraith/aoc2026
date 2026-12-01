from aoc2026.solutions.day01 import Day01
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/1

EXAMPLE_1 = example(r"""
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""")


def test_example_1() -> None:
    check_part1(Day01, EXAMPLE_1, "186276")
    check_part2(Day01, EXAMPLE_1, "193050")


def test_puzzle_input() -> None:
    data = puzzle_input(Day01)
    check_part1(Day01, data, 329571312)
    check_part2(Day01, data, 158870400)
