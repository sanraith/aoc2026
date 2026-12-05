import re
from abc import ABC, abstractmethod
from dataclasses import dataclass

from aoc2026.solution import Answer, Solution


# https://adventofcode.com/2026/day/5
class Day05(Solution, year=2026, day=5, title="Rhythmic Factory"):
    def part1(self, input: str) -> Answer:
        buttons = self.parse(input)
        numbers = self.reachable_numbers(0, 3, set(), set(), buttons)
        return sum(numbers)

    def part2(self, input: str) -> Answer:
        buttons = self.parse(input)
        numbers: set[int] = set()
        visited: set[tuple[int, int]] = set()
        num_count = -1
        press_count = 3
        while len(numbers) > num_count:
            num_count = len(numbers)
            press_count += 1
            numbers = self.reachable_numbers(0, press_count, numbers, visited, buttons)
        return sum(numbers)

    def reachable_numbers(
        self,
        display: int,
        presses: int,
        numbers: set[int],
        visited: set[tuple[int, int]],
        buttons: tuple["Button", ...],
    ) -> set[int]:
        visited.add((display, presses))
        if presses == 0:
            numbers.add(display)
        else:
            for button in buttons:
                n_screen = button.press(display)
                n_presses = presses - 1
                if n_screen < 10000 and (n_screen, n_presses) not in visited:
                    numbers = self.reachable_numbers(n_screen, n_presses, numbers, visited, buttons)
        return numbers

    def parse(self, input: str):
        button_types: list[type[Button]] = [
            NumButton,
            MulButton,
            DivButton,
            ReplaceButton,
            OctButton,
            BkspButton,
        ]
        instructions = input.strip().split(" ")
        buttons = [
            next(b for b in (bt.parse(inst_str) for bt in button_types) if b is not None)
            for inst_str in instructions
        ]
        return tuple(buttons)


class Button(ABC):
    @abstractmethod
    def press(self, display: int) -> int: ...

    @staticmethod
    @abstractmethod
    def parse(inst_str: str) -> "Button | None": ...


@dataclass(frozen=True)
class NumButton(Button):
    a: int

    @staticmethod
    def parse(inst_str: str) -> Button | None:
        m = re.fullmatch(r"\[(\d+)\]", inst_str)
        return NumButton(int(m.group(1))) if m else None

    def press(self, display: int) -> int:
        return self.a if display == 0 else display * 10 + self.a


@dataclass(frozen=True)
class MulButton(Button):
    a: int

    @staticmethod
    def parse(inst_str: str) -> Button | None:
        m = re.fullmatch(r"\[\*(\d+)\]", inst_str)
        return MulButton(int(m.group(1))) if m else None

    def press(self, display: int) -> int:
        return display * self.a


@dataclass(frozen=True)
class DivButton(Button):
    a: int

    @staticmethod
    def parse(inst_str: str) -> Button | None:
        m = re.fullmatch(r"\[/(\d+)\]", inst_str)
        return DivButton(int(m.group(1))) if m else None

    def press(self, display: int) -> int:
        return int(display / self.a)


@dataclass(frozen=True)
class ReplaceButton(Button):
    a: str
    b: str

    @staticmethod
    def parse(inst_str: str) -> Button | None:
        m = re.fullmatch(r"\[(\d+)->(\d+)\]", inst_str)
        return ReplaceButton(m.group(1), m.group(2)) if m else None

    def press(self, display: int) -> int:
        return int(str(display).replace(self.a, self.b))


@dataclass(frozen=True)
class OctButton(Button):
    @staticmethod
    def parse(inst_str: str) -> Button | None:
        return OctButton() if inst_str == "[oct]" else None

    def press(self, display: int) -> int:
        return int(format(display, "o"))


@dataclass(frozen=True)
class BkspButton(Button):
    @staticmethod
    def parse(inst_str: str) -> Button | None:
        return BkspButton() if inst_str == "[bksp]" else None

    def press(self, display: int) -> int:
        return int(display / 10)
