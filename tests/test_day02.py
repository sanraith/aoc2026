from aoc2026.solutions.day02 import Day02
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/2

EXAMPLE_1 = example(r"""
obbvb
""")


def test_example_1_part1()-> None:
    check_part1(Day02, EXAMPLE_1, "16")


EXAMPLE_2 = example(r"""
roygbv
""")


def test_example_2_part1()-> None:
    check_part1(Day02, EXAMPLE_2, "11")


EXAMPLE_3 = example(r"""
vbgyor
""")


def test_example_3_part1()-> None:
    check_part1(Day02, EXAMPLE_3, "30")


EXAMPLE_4 = example(r"""
vvvvvv
""")


def test_example_4_part1()-> None:
    check_part1(Day02, EXAMPLE_4, "35")


EXAMPLE_5 = example(r"""
rybryb
""")


def test_example_5_part2()-> None:
    check_part2(Day02, EXAMPLE_5, "32")


EXAMPLE_6 = example(r"""
vrvbvg
""")


def test_example_6_part2()-> None:
    check_part2(Day02, EXAMPLE_6, "33")


EXAMPLE_7 = example(r"""
groovyyoyo
""")


def test_example_7_part2()-> None:
    check_part2(Day02, EXAMPLE_7, "55")


EXAMPLE_8 = example(r"""
roygbvroygbvroygbv
""")


def test_example_8_part2()-> None:
    check_part2(Day02, EXAMPLE_8, "103")


def test_puzzle_input() -> None:
    data = puzzle_input(Day02)
    check_part1(Day02, data, 3341)
    check_part2(Day02, data, 5497)
