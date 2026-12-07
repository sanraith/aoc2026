from aoc2026.solutions.day07 import Day07
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/7

EXAMPLE_1 = example(r"""
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""")


def test_example_1() -> None:
    check_part1(Day07, EXAMPLE_1, "10185,13797")
    check_part2(Day07, EXAMPLE_1, None)


def test_puzzle_input() -> None:
    data = puzzle_input(Day07)
    check_part1(Day07, data, "10185,13797")
    check_part2(Day07, data, None)
