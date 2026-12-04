from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/4
class Day04(Solution, year=2026, day=4, title="Perilous Pier"):
    def part1(self, input: str) -> Answer:
        return sum(self.shortest_instruction(barcode) for barcode in self.get_lines(input))

    def part2(self, input: str) -> Answer:
        return self.shortest_instruction("".join(self.get_lines(input)))

    def shortest_instruction(self, barcode: str) -> int:
        bc_length = len(barcode)
        for inst_length in range(1, bc_length):
            instruction = list(barcode[:inst_length])
            is_valid = True
            for i, c in enumerate(instruction):
                for c_slice in (barcode[x] for x in range(i + inst_length, bc_length, inst_length)):
                    match (c, c_slice):
                        case (_, "?"):
                            pass
                        case ("?", _):
                            c = c_slice
                        case (_, _):
                            if c != c_slice:
                                is_valid = False
                                break
                if not is_valid:
                    break
            if is_valid:
                return inst_length
        return bc_length
