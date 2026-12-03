from aoc2026.solutions.day03 import Day03
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/3

EXAMPLE_1 = example(r"""
#...#
.....
.....
.....
#...#
""")


def test_example_1() -> None:
    check_part1(Day03, EXAMPLE_1, "1")
    check_part2(Day03, EXAMPLE_1, "1")


EXAMPLE_2 = example(r"""
.#..#
.....
.....
.#..#
.....
""")


def test_example_2_part1()-> None:
    check_part1(Day03, EXAMPLE_2, "1")


EXAMPLE_3 = example(r"""
.....
.....
.##..
.##..
.....
""")


def test_example_3_part1()-> None:
    check_part1(Day03, EXAMPLE_3, "1")


EXAMPLE_4 = example(r"""
#.###
.##.#
##.##
.#.#.
.##.#
""")


def test_example_4() -> None:
    check_part1(Day03, EXAMPLE_4, "1")
    check_part2(Day03, EXAMPLE_4, "5")


EXAMPLE_5 = example(r"""
#..#
.##.
.##.
#..#
""")


def test_example_5_part1()-> None:
    check_part1(Day03, EXAMPLE_5, "2")


EXAMPLE_6 = example(r"""
#...#
.....
..#.#
.....
#.#.#
""")


def test_example_6_part1()-> None:
    check_part1(Day03, EXAMPLE_6, "2")


EXAMPLE_7 = example(r"""
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""")


def test_example_7_part1()-> None:
    check_part1(Day03, EXAMPLE_7, "2")


EXAMPLE_8 = example(r"""
.##..
.##.#
.....
#.##.
..##.
""")


def test_example_8_part1()-> None:
    check_part1(Day03, EXAMPLE_8, "2")


EXAMPLE_9 = example(r"""
#.#.#
.....
#.#.#
.....
#.#.#
""")


def test_example_9_part1()-> None:
    check_part1(Day03, EXAMPLE_9, "5")


EXAMPLE_10 = example(r"""
#####
#####
#####
#####
#####
""")


def test_example_10_part1()-> None:
    check_part1(Day03, EXAMPLE_10, "30")


EXAMPLE_11 = example(r"""
.#...
....#
.....
#....
...#.
""")


def test_example_11_part2()-> None:
    check_part2(Day03, EXAMPLE_11, "1")


EXAMPLE_12 = example(r"""
..#..
.....
#...#
.....
..#..
""")


def test_example_12_part2()-> None:
    check_part2(Day03, EXAMPLE_12, "1")


EXAMPLE_13 = example(r"""
....#..
.......
#......
.......
......#
.......
..#....
""")


def test_example_13_part2()-> None:
    check_part2(Day03, EXAMPLE_13, "1")


EXAMPLE_14 = example(r"""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""")


def test_example_14_part2()-> None:
    check_part2(Day03, EXAMPLE_14, "6")


EXAMPLE_15 = example(r"""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""")


def test_example_15_part2()-> None:
    check_part2(Day03, EXAMPLE_15, "6")


EXAMPLE_16 = example(r"""
#######
#######
#######
#######
#######
#######
#######
""")


def test_example_16_part2()-> None:
    check_part2(Day03, EXAMPLE_16, "196")


def test_puzzle_input() -> None:
    data = puzzle_input(Day03)
    check_part1(Day03, data, 306)
    check_part2(Day03, data, 1254)
