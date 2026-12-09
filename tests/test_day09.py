from aoc2026.solutions.day09 import Day09
from aoc2026.testing import check_part1, check_part2, example, puzzle_input

# https://adventofcode.com/2026/day/9

EXAMPLE_1 = example(r"""
...#..
......
F...F.
L..7..
......
...#..
""")


def test_example_1() -> None:
    check_part1(Day09, EXAMPLE_1, "290521")
    check_part2(Day09, EXAMPLE_1, None)


EXAMPLE_2 = example(r"""
F-7
|#|
L-J
""")


def test_example_2() -> None:
    check_part1(Day09, EXAMPLE_2, "50104")
    check_part2(Day09, EXAMPLE_2, None)


EXAMPLE_3 = example(r"""
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""")


def test_example_3() -> None:
    check_part1(Day09, EXAMPLE_3, "1853455")
    check_part2(Day09, EXAMPLE_3, None)


def test_puzzle_input() -> None:
    data = puzzle_input(Day09)
    check_part1(Day09, data, 8048844179)
    check_part2(Day09, data, None)
