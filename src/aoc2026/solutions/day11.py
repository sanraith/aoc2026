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
        sources: list[Band] = [Band(2026, 2026 + 1)]
        lines_reversed = self.get_lines(input)[::-1]
        for i, line in enumerate(lines_reversed):
            self.context().progress(i, len(lines_reversed))

            p1, line_kind, p2, *rest = line.split(" = ")[1].split(" ")
            delta = int(p1) if line_kind == "-" else int(p2)
            cond_kind, cond_num = self.get_cond(rest)

            next_sources: list[Band] = []
            for current in sources:
                next_sources += self.find_source(current, line_kind, delta, cond_kind, cond_num)
            sources = self.merge_continuous_bands(next_sources)

        return int(sum(len(s) for s in sources))

    def find_source(
        self,
        current: Band,
        line_kind: str,
        delta: int,
        cond_kind: str,
        cond_num: int,
    ):
        sources: list[Band] = []
        match line_kind:
            case "+":
                match cond_kind:
                    case "<":
                        band_true = Band(-inf, cond_num + delta)
                        band_false = Band(cond_num, inf)
                        if overlap := current & band_true:
                            sources.append(Band(overlap.lo - delta, overlap.hi - delta))
                        if overlap := current & band_false:
                            sources.append(Band(overlap.lo, overlap.hi))
                    case ">":
                        band_false = Band(-inf, cond_num + 1)
                        band_true = Band(cond_num + delta + 1, inf)
                        if overlap := current & band_true:
                            sources.append(Band(overlap.lo - delta, overlap.hi - delta))
                        if overlap := current & band_false:
                            sources.append(Band(overlap.lo, overlap.hi))
                    case _:
                        sources.append(Band(current.lo - delta, current.hi - delta))
            case "-":
                match cond_kind:
                    case "<":
                        band_true = Band(-cond_num + delta + 1, inf)
                        band_false = Band(cond_num, inf)
                        if overlap := current & band_true:
                            sources.append(Band(delta - overlap.hi + 1, delta - overlap.lo + 1))
                        if overlap := current & band_false:
                            sources.append(Band(overlap.lo, overlap.hi))
                    case ">":
                        band_false = Band(-inf, cond_num + 1)
                        band_true = Band(-inf, -cond_num + delta)
                        if overlap := current & band_true:
                            sources.append(Band(delta - overlap.hi + 1, delta - overlap.lo + 1))
                        if overlap := current & band_false:
                            sources.append(Band(overlap.lo, overlap.hi))
                    case _:
                        sources.append(Band(delta - current.hi + 1, delta - current.lo + 1))
            case _:
                raise ValueError(f"Uncovered case: {line_kind}")

        return self.merge_continuous_bands(sources)

    def merge_continuous_bands(self, bands_in: list[Band]):
        bands_in = sorted(bands_in)
        if len(bands_in) == 0:
            return bands_in
        current = bands_in[0]
        result: list[Band] = []
        for band in bands_in[1:]:
            if band.lo <= current.hi:
                current = Band(current.lo, max(current.hi, band.hi))
            else:
                result.append(current)
                current = band
        result.append(current)

        return result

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

    def __lt__(self, other: Band):
        return (self.lo, -self.hi) < (other.lo, -other.hi)

    def __len__(self) -> int:
        a, b = self.lo, self.hi
        if -inf in (a, b) or inf in (a, b):
            return -1
        else:
            return int(b - a)


"""
Notes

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
