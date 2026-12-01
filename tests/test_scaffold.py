from datetime import UTC, datetime
from pathlib import Path

import pytest

from aoc2026 import registry
from aoc2026.aoc_client import AocError, CachedAocClient
from aoc2026.config import Config
from aoc2026.puzzle_page import parse_candidates
from aoc2026.scaffold import scaffold
from aoc2026.solution import Answer, Solution

PAGE = """<html><body><main>
<article class="day-desc"><h2>--- Day 1: Toy &amp; Example ---</h2>
<p>For example:</p>
<pre><code>a
b &lt; c
</code></pre>
<p>The total is <code><em>42</em></code>.</p>
</article></main></body></html>
"""


class FakeFetch:
    def __init__(self, fail: bool = False) -> None:
        self.calls: list[str] = []
        self.fail = fail

    def __call__(self, url: str) -> str:
        self.calls.append(url)
        if self.fail:
            raise AocError("boom")
        return PAGE if url.endswith("/day/1") else "1 2 3\n"


@pytest.fixture
def config(tmp_path: Path) -> Config:
    templates = tmp_path / "templates"
    templates.mkdir()
    source = Path(__file__).resolve().parent.parent / "templates"
    for name in ("day.py.template", "test_day.py.template"):
        (templates / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
    return Config(tmp_path, session_cookie="cookie")


def test_successful_responses_are_cached(config: Config) -> None:
    fetch = FakeFetch()
    client = CachedAocClient(config, fetch)
    assert client.puzzle_input(2020, 1) == "1 2 3\n"
    assert client.puzzle_input(2020, 1) == "1 2 3\n"
    assert CachedAocClient(config, FakeFetch(fail=True)).puzzle_input(2020, 1) == "1 2 3\n"
    assert len(fetch.calls) == 1


def test_failures_are_not_cached(config: Config) -> None:
    with pytest.raises(AocError):
        CachedAocClient(config, FakeFetch(fail=True)).puzzle_input(2020, 1)
    assert not list(config.cache_dir.glob("*")) if config.cache_dir.exists() else True


def test_locked_puzzle_makes_no_request(config: Config) -> None:
    fetch = FakeFetch()
    year = datetime.now(UTC).year + 1
    with pytest.raises(AocError, match="not unlocked"):
        CachedAocClient(config, fetch).puzzle_input(year, 1)
    assert fetch.calls == []


def test_missing_cookie_makes_no_request(tmp_path: Path) -> None:
    fetch = FakeFetch()
    with pytest.raises(AocError, match="sessionCookie"):
        CachedAocClient(Config(tmp_path), fetch).puzzle_input(2020, 1)
    assert fetch.calls == []


def test_parse_candidates() -> None:
    result = parse_candidates(PAGE)
    assert result.title == "Toy & Example"
    assert [b.text for b in result.code_blocks] == ["a\nb < c\n"]
    assert result.code_blocks[0].preceding_paragraph == "For example:"
    assert [e.value for e in result.emphasized] == ["42"]


def test_scaffold_creates_files_and_never_overwrites(
    config: Config, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(registry, "_entries", {})
    scaffold(config, 2020, 1, FakeFetch())
    day = config.base_path / "src/aoc2026/solutions/day01.py"
    assert 'title="Toy & Example"' in day.read_text(encoding="utf-8")
    assert "class Day01(Solution, year=2020, day=1" in day.read_text(encoding="utf-8")
    assert (config.base_path / "tests/test_day01.py").is_file()
    assert config.input_path(1).read_text(encoding="utf-8") == "1 2 3\n"
    assert (config.cache_dir / "2020day01_examples.json").is_file()

    day.write_text("mine", encoding="utf-8")
    scaffold(config, 2020, 1, FakeFetch(fail=True))  # all cached: no requests, no overwrite
    assert day.read_text(encoding="utf-8") == "mine"


def test_solution_subclass_registers(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(registry, "_entries", {})

    class Day09(Solution, year=2099, day=9, title="Toy"):
        def part1(self, input: str) -> Answer:
            return len(input)

    entry = registry.find(2099, 9)
    assert entry is not None and entry.puzzle.title == "Toy"
    assert entry.create().part1("abc") == 3
    assert entry.create().part2("abc") is None
    assert Day09.day == 9


def test_refresh_page_requests_page_again_but_not_input(config: Config) -> None:
    fetch = FakeFetch()
    client = CachedAocClient(config, fetch)
    client.puzzle_input(2020, 1)
    client.puzzle_page(2020, 1)
    client.puzzle_page(2020, 1)
    assert len(fetch.calls) == 2
    client.puzzle_page(2020, 1, refresh=True)
    client.puzzle_input(2020, 1)
    assert [c.endswith("/input") for c in fetch.calls] == [True, False, False]
