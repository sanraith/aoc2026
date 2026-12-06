"""Progress / status reporting that a solution can call without any setup.

Inside a solution, `progress(done, total)` and `status("text")` update the runner's live
line. Outside the runner (e.g. in tests) they do nothing.
"""

from collections.abc import Callable, Generator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Context:
    on_progress: Callable[[float], None]
    on_status: Callable[[str], None]


_current: ContextVar[Context | None] = ContextVar("aoc_context", default=None)


@contextmanager
def use_context(context: Context) -> Generator[None]:
    token = _current.set(context)
    try:
        yield
    finally:
        _current.reset(token)


def progress(current: float, total: float = 1.0) -> None:
    """Report progress as a fraction `current / total`, clamped to 0..1."""
    if (context := _current.get()) is not None:
        fraction = 1.0 if total == 0 else current / total
        context.on_progress(min(1.0, max(0.0, fraction)))


def status(message: str) -> None:
    """Show a short status message next to the running part."""
    if (context := _current.get()) is not None:
        context.on_status(message)


class Reporter:
    """What `Solution.context()` returns: `progress(...)` and `status(...)` as methods."""

    @staticmethod
    def progress(current: float, total: float = 1.0) -> None:
        progress(current, total)

    @staticmethod
    def status(message: str) -> None:
        status(message)


REPORTER = Reporter()
