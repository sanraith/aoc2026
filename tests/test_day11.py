from aoc2026.solutions.day11 import Day11
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/11

EXAMPLE_1 = example(r"""
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
""")


def test_example_1() -> None:
    check_part1(Day11, EXAMPLE_1, "3545")
    check_part2(Day11, EXAMPLE_1, "40")


def test_puzzle_input() -> None:
    data = puzzle_input(Day11)
    check_part1(Day11, data, 9104620)
    check_part2(Day11, data, 165945186121400)
