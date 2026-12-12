"""Runs the parts of a solution with timing, a live progress line and clipboard copy."""

import sys
import time
import traceback
from concurrent.futures import Future, ThreadPoolExecutor, wait
from dataclasses import dataclass
from enum import Enum, auto
from queue import Empty, Queue
from typing import Literal, TextIO

from aoc2026.clipboard import copy_to_clipboard
from aoc2026.config import Config
from aoc2026.context import Context, use_context
from aoc2026.registry import Answer, Entry, Solver

PROGRESS_UPDATE_SECONDS = 0.05


class State(Enum):
    SUCCESS = auto()
    FAILURE = auto()
    NOT_IMPLEMENTED = auto()


@dataclass(frozen=True, slots=True)
class PartResult:
    state: State
    value: str
    elapsed_ns: int


# (scale in ns, suffix, max decimals), largest first
_DURATION_SCALES: tuple[tuple[int, str, int], ...] = (
    (60_000_000_000, "m", 2),
    (1_000_000_000, "s", 2),
    (1_000_000, "ms", 0),
    (1_000, "us", 0),
    (1, "ns", 0),
)


def format_duration(nanos: int) -> str:
    for scale, suffix, max_decimals in _DURATION_SCALES:
        scaled = nanos / scale
        if scaled >= 1.0 or scale == 1:
            integer_digits = len(str(int(scaled))) if scaled >= 1 else 1
            decimals = max(0, max_decimals - (integer_digits - 1))
            return f"{scaled:.{decimals}f} {suffix}"
    raise AssertionError("unreachable")


class _LineRewriter:
    """Rewrites one console line in place (only when attached to a terminal)."""

    def __init__(self, out: TextIO) -> None:
        self._out = out
        self._live = out.isatty()
        self._previous_length = 0

    def update(self, text: str) -> None:
        if self._live:
            self._out.write(f"\r{text.ljust(self._previous_length)}")
            self._out.flush()
            self._previous_length = len(text)

    def print_above(self, text: str) -> None:
        """Write a full line, then let the next `update` redraw the live line below it."""
        pad = " " * self._previous_length if self._live else ""
        self._out.write(f"\r{pad}\r{text}\n" if self._live else f"{text}\n")
        self._out.flush()
        self._previous_length = 0

    def finish(self, text: str) -> None:
        if self._live:
            self._out.write(f"\r{text.ljust(self._previous_length)}\n")
        else:
            self._out.write(f"{text}\n")
        self._out.flush()
        self._previous_length = 0


class _Live:
    """State shared between the worker thread and the progress line."""

    def __init__(self) -> None:
        self.progress: float | None = None
        self.status = ""
        self.printed: Queue[str] = Queue()

    def print_line(self, text: str) -> None:
        self.printed.put(text)

    def set_progress(self, value: float) -> None:
        self.progress = value

    def set_status(self, message: str) -> None:
        self.status = message


def _execute(solver: Solver, part: Literal[1, 2], data: str, live: _Live) -> PartResult:
    context = Context(
        on_progress=live.set_progress, on_status=live.set_status, on_print=live.print_line
    )
    start = time.perf_counter_ns()
    state, value = State.SUCCESS, ""
    try:
        with use_context(context):
            answer: Answer = solver.part1(data) if part == 1 else solver.part2(data)
        if answer is None:
            state = State.NOT_IMPLEMENTED
        else:
            value = str(answer)
    except Exception:  # noqa: BLE001 - a crashing part must not stop the run
        state, value = State.FAILURE, f"Unhandled Exception:\n{traceback.format_exc().rstrip()}"
    return PartResult(state, value, time.perf_counter_ns() - start)


def _flush_printed(live: _Live, line: _LineRewriter) -> None:
    while True:
        try:
            line.print_above(live.printed.get_nowait())
        except Empty:
            return


def run_part(
    solver: Solver, part: Literal[1, 2], data: str, stream: TextIO | None = None
) -> PartResult:
    out = stream or sys.stdout
    live = _Live()
    line = _LineRewriter(out)
    start = time.perf_counter_ns()

    with ThreadPoolExecutor(max_workers=1) as pool:
        future: Future[PartResult] = pool.submit(_execute, solver, part, data, live)
        while not wait([future], timeout=PROGRESS_UPDATE_SECONDS).done:
            _flush_printed(live, line)
            elapsed = f"({format_duration(time.perf_counter_ns() - start)})"
            percent = "" if live.progress is None else f" {live.progress * 100:5.2f}%"
            message = f" {live.status}" if live.status else ""
            line.update(f"Part {part}... {elapsed:>8}{percent}{message}")
        result = future.result()
    _flush_printed(live, line)

    header = f"Part {part} {f'({format_duration(result.elapsed_ns)})':>8}"
    match result.state:
        case State.SUCCESS if "\n" in result.value:
            line.finish(f"{header}:")
            out.write(f"{result.value}\n")
        case State.SUCCESS:
            line.finish(f"{header}: {result.value}")
        case State.NOT_IMPLEMENTED:
            line.finish(f"{header}: Not Implemented.")
        case State.FAILURE:
            line.finish(f"{header}: Failure")
            out.write(f"{result.value}\n")
    return result


def run_entry(entry: Entry, config: Config, stream: TextIO | None = None) -> None:
    out = stream or sys.stdout
    puzzle = entry.puzzle
    out.write(f"\n--- Day {puzzle.day}: {puzzle.title} ---\n")

    input_path = config.input_path(puzzle.day)
    try:
        data = input_path.read_text(encoding="utf-8")
    except OSError:
        out.write(f"Unable to load puzzle input from {input_path}\n")
        return

    solver = entry.create()
    last_success: PartResult | None = None
    for part in (1, 2):
        result = run_part(solver, part, data, out)
        if result.state is State.SUCCESS:
            last_success = result

    if (
        last_success is not None
        and config.copy_result_to_clipboard
        and not copy_to_clipboard(last_success.value)
    ):
        out.write("(Could not copy the result to the clipboard)\n")
