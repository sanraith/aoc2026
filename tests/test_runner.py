import io
from collections.abc import Iterable
from pathlib import Path

import pytest

from aoc2026 import registry
from aoc2026.cli import main
from aoc2026.config import Config, ConfigError, load_config
from aoc2026.context import progress, status
from aoc2026.registry import Answer, Entry, Puzzle
from aoc2026.runner import State, format_duration, run_entry, run_part


class Fake:
    def part1(self, input: str) -> Answer:
        progress(1, 2)
        status("halfway")
        return len(input)

    def part2(self, input: str) -> Answer:
        return None


class Broken:
    def part1(self, input: str) -> Answer:
        raise ValueError("boom")

    def part2(self, input: str) -> Answer:
        return "line1\nline2"


def _no_discover(days: Iterable[int] | None = None) -> None:
    return None


@pytest.fixture(autouse=True)
def clean_registry(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "_entries", {})
    monkeypatch.setattr(registry, "discover", _no_discover)


def test_format_duration() -> None:
    assert format_duration(5) == "5 ns"
    assert format_duration(1_500) == "2 us"
    assert format_duration(12_000_000) == "12 ms"
    assert format_duration(1_234_000_000) == "1.23 s"
    assert format_duration(90_000_000_000) == "1.50 m"


def test_run_part_success_and_not_implemented() -> None:
    out = io.StringIO()
    assert run_part(Fake(), 1, "abc", out).value == "3"
    assert run_part(Fake(), 2, "abc", out).state is State.NOT_IMPLEMENTED
    assert "Part 1" in out.getvalue()
    assert "Not Implemented." in out.getvalue()


def test_run_part_failure_and_multiline() -> None:
    out = io.StringIO()
    assert run_part(Broken(), 1, "", out).state is State.FAILURE
    assert "ValueError: boom" in out.getvalue()
    assert run_part(Broken(), 2, "", out).value == "line1\nline2"


def test_run_entry_missing_input(tmp_path: Path) -> None:
    out = io.StringIO()
    entry = Entry(Puzzle(2026, 1, "Fake"), Fake)
    run_entry(entry, Config(tmp_path), out)
    assert "Day 1: Fake" in out.getvalue()
    assert "Unable to load puzzle input" in out.getvalue()


def test_run_entry_copies_last_success(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "input").mkdir()
    (tmp_path / "input" / "day01.txt").write_text("abcd", encoding="utf-8")
    copied: list[str] = []

    def fake_copy(text: str) -> bool:
        copied.append(text)
        return True

    monkeypatch.setattr("aoc2026.runner.copy_to_clipboard", fake_copy)
    run_entry(
        Entry(Puzzle(2026, 1, "Fake"), Fake),
        Config(tmp_path, copy_result_to_clipboard=True),
        io.StringIO(),
    )
    assert copied == ["4"]


def test_cli_day_not_implemented(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["-y", "2026", "-d", "7"]) == 0
    assert "not implemented yet" in capsys.readouterr().out


def test_cli_last_runs_highest_day(
    capsys: pytest.CaptureFixture[str], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "input").mkdir()
    for day in (1, 2):
        (tmp_path / "input" / f"day{day:02}.txt").write_text("x", encoding="utf-8")
        registry.register(Puzzle(2026, day, f"Puzzle {day}"), Fake)
    monkeypatch.chdir(tmp_path)
    assert main(["-l"]) == 0
    out = capsys.readouterr().out
    assert "Day 2: Puzzle 2" in out
    assert "Day 1" not in out


def test_config_defaults_and_cookie_not_in_repr(tmp_path: Path) -> None:
    assert load_config(tmp_path).session_cookie == ""
    (tmp_path / "aoc2026.config.json").write_text(
        '{"eventYear": 2026, "sessionCookie": "secret", "copyResultToClipboard": true}',
        encoding="utf-8",
    )
    config = load_config(tmp_path)
    assert config.copy_result_to_clipboard
    assert "secret" not in repr(config)


def test_config_rejects_bad_types(tmp_path: Path) -> None:
    (tmp_path / "aoc2026.config.json").write_text('{"eventYear": "2026"}', encoding="utf-8")
    with pytest.raises(ConfigError):
        load_config(tmp_path)


def test_solution_context_reports_to_runner() -> None:
    from aoc2026.solution import Solution

    class Reporting(Solution, year=2026, day=99, title="Reporting"):
        def part1(self, input: str) -> Answer:
            self.context().progress(1, 2)
            self.context().status("halfway")
            return 1

    live: list[float] = []
    from aoc2026.context import Context, use_context

    with use_context(Context(on_progress=live.append, on_status=lambda _: None)):
        assert Reporting().part1("") == 1
    assert live == [0.5]
    Reporting().part1("")  # no runner: silently does nothing
