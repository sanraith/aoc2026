from dataclasses import dataclass
from functools import reduce
from math import inf

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/11
class Day11(Solution, year=2026, day=11, title="Sprawling Warehouse"):
    def part1(self, input: str) -> Answer:
        lines = [f"{l} else acc" if "if" in l else l for l in self.get_lines(input)]
        return reduce(lambda acc, line: int(eval(line.split("= ")[1])), lines, 2026)

    def part2(self, input: str) -> Answer:
        """
        number line
        [......|.....]
        x=x+46
          [....|.....]

        acc = acc + 5 if acc < 100
        1=>6
        ..
        94=>99
        95=>100  #
        96=>101  #
        97=>102  #
        98=>103  #
        99=>104  #
        100=>100 #
        101=>101 #
        102=>102 #
        103=>103 #
        104=>104 #
        105=>105

        acc + d
        f[x] =  acc + d | acc in [-inf, +inf] => -inf..c+d

        acc + d if acc < c
        f[x] =  acc + d | acc in [-inf, c[  => -inf..c+d
                acc     | acc in [c, +inf]  => c..+inf

        acc + d if acc > c
        f[x] =  acc     | acc in [-inf, c]  => -inf..c+1
                acc + d | acc in ]c, +inf]  => c+1+d..+inf


        d - acc if acc < c ??
        f[x] =  -acc + d | acc in [-inf, c[  => -c+d+1..+inf
                acc      | acc in [c, +inf]  => c..+inf

        d - acc if acc > c ??
        f[x] =  acc      | acc in [-inf, c]  => -inf..c+1
                -acc + d | acc in ]c, +inf]  => -inf..-c+d

        b - acc if acc>c
        f[x] = -1*acc+b
        x = -1*a+b
        x-b=-1*a
        a=b-x

        """

        return None


type Bound = int | float  # finite bounds are ints, open ends are +-inf


@dataclass(frozen=True)
class Band:
    lo: Bound = -inf
    hi: Bound = inf

    def __and__(self, other: Band) -> Band:
        return Band(max(self.lo, other.lo), min(self.hi, other.hi))

    def __bool__(self) -> bool:
        return self.lo < self.hi

    def __contains__(self, x: Bound) -> bool:
        return self.lo <= x < self.hi
