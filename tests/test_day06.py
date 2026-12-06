from aoc2026.solutions.day06 import Day06
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/6

EXAMPLE_1 = example(r"""
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""")


def test_example_1_part1() -> None:
    check_part1(Day06, EXAMPLE_1, "6")


def test_puzzle_input() -> None:
    data = puzzle_input(Day06)
    check_part1(Day06, data, 1352)
    check_part2(Day06, data, "34,55")
