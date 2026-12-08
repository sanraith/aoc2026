from aoc2026.solutions.day08 import Day08
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/8

EXAMPLE_1 = example(r"""
Seed: abcde
Password start: 60
Password length: 8
""")


def test_example_1() -> None:
    check_part1(Day08, EXAMPLE_1, "dceacbed")
    check_part2(Day08, EXAMPLE_1, "edebcaac")


def test_puzzle_input() -> None:
    data = puzzle_input(Day08)
    check_part1(Day08, data, "qvbdtwnjwqjdtwqv")
    check_part2(Day08, data, "vbwtwnjvbdtqwnjv")
