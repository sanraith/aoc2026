from dataclasses import dataclass
from functools import reduce
from math import inf
from typing import Callable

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
        x = a+d
        a = x-d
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

        #         input = """acc = acc + 48 if acc < 460
        # acc = 1538 - acc
        # acc = 2109 - acc if acc > 1055
        # acc = acc + 513
        # acc = acc + -8 if acc > 1554
        # acc = 3937 - acc
        # acc = 4773 - acc if acc > 2385
        # acc = acc + 1 if acc > 2380
        # acc = 4765 - acc if acc < 2382
        # acc = acc + -1 if acc < 2384
        # acc = 4769 - acc if acc < 2385
        # acc = acc + -359"""

        sources: set[int] = {2026}
        lines_reversed = self.get_lines(input)[::-1]
        for i, line in enumerate(lines_reversed):
            self.context().progress(i, len(lines_reversed))

            p1, line_kind, p2, *rest = line.split(" = ")[1].split(" ")
            delta = int(p1) if line_kind == "-" else int(p2)
            cond_kind, cond_num = self.get_cond(rest)
            self.context().print(len(sources), p1, line_kind, p2, rest, delta, cond_kind)

            next_sources: set[int] = set()
            for current in sources:
                self.find_source(current, line_kind, delta, cond_kind, cond_num, next_sources)
            sources = next_sources

        return len(sources)

    def find_source(
        self,
        current: int,
        line_kind: str,
        delta: int,
        cond_kind: str,
        cond_num: int,
        sources: set[int],
    ):
        result_false = current
        match line_kind:
            case "+":
                result_true = current - delta
                match cond_kind:
                    case "<":
                        band_true = Band(-inf, cond_num + delta)
                        band_false = Band(cond_num, inf)
                        if current in band_true:
                            sources.add(result_true)
                        if current in band_false:
                            sources.add(result_false)
                    case ">":
                        band_false = Band(-inf, cond_num + 1)
                        band_true = Band(cond_num + delta + 1, inf)
                        if current in band_true:
                            sources.add(result_true)
                        if current in band_false:
                            sources.add(result_false)
                    case _:
                        sources.add(result_true)
            case "-":
                result_true = delta - current
                match cond_kind:
                    case "<":
                        band_true = Band(-cond_num + delta + 1, inf)
                        band_false = Band(cond_num, inf)
                        if current in band_true:
                            sources.add(result_true)
                        if current in band_false:
                            sources.add(result_false)
                    case ">":
                        band_false = Band(-inf, cond_num + 1)
                        band_true = Band(-inf, -cond_num + delta)
                        if current in band_true:
                            sources.add(result_true)
                        if current in band_false:
                            sources.add(result_false)
                    case _:
                        sources.add(result_true)
            case _:
                raise ValueError(f"Uncovered case: {line_kind}")
        return sources

    def get_cond(self, cond: list[str]) -> tuple[str, int]:
        if cond:
            kind, num_str = cond[2:]
            return kind, int(num_str)
        return "", 0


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
