"""The only code that talks to adventofcode.com.

Every successful response is cached under `.cache/`, and a cached response is never
requested again. Failed responses are never cached. Delete a cache file by hand to force a
fresh download.
"""

import os
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

from aoc2026.config import Config

BASE_URL = "https://adventofcode.com"
REQUEST_TIMEOUT_SECONDS = 30
USER_AGENT = "https://github.com/sanraith/aoc2026 by sanraith@users.noreply.github.com"

type Fetch = Callable[[str], str]
"""Fetches a URL and returns the body; raises `AocError` on any failure."""


class AocError(Exception):
    """A request could not be made or did not succeed."""


def unlock_time(year: int, day: int) -> datetime:
    """Puzzles unlock at midnight EST (05:00 UTC)."""
    return datetime(year, 12, day, 5, tzinfo=UTC)


def make_fetch(config: Config) -> Fetch:
    def fetch(url: str) -> str:
        request = urllib.request.Request(  # noqa: S310 - fixed https host
            url,
            headers={"Cookie": f"session={config.session_cookie}", "User-Agent": USER_AGENT},
        )
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:  # noqa: S310
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            hint = " (is the session cookie valid?)" if error.code in (400, 401, 403) else ""
            raise AocError(f"GET {url} failed: HTTP {error.code}{hint}") from error
        except (urllib.error.URLError, TimeoutError) as error:
            raise AocError(f"GET {url} failed: {error}") from error

    return fetch


def _write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".part")
    temporary.write_text(text, encoding="utf-8", newline="")
    os.replace(temporary, path)


class CachedAocClient:
    def __init__(self, config: Config, fetch: Fetch | None = None) -> None:
        self._config = config
        self._fetch = fetch

    def cached_path(self, year: int, day: int, kind: str) -> Path:
        extension = "html" if kind == "puzzle" else "txt"
        return self._config.cache_dir / f"{year}day{day:02}_{kind}.{extension}"

    def puzzle_input(self, year: int, day: int) -> str:
        return self._cached(year, day, "input", f"{BASE_URL}/{year}/day/{day}/input")

    def puzzle_page(self, year: int, day: int, *, refresh: bool = False) -> str:
        """`refresh=True` re-requests the page even if cached (explicit, manual use only)."""
        return self._cached(year, day, "puzzle", f"{BASE_URL}/{year}/day/{day}", refresh)

    def _cached(self, year: int, day: int, kind: str, url: str, refresh: bool = False) -> str:
        path = self.cached_path(year, day, kind)
        if path.is_file() and not refresh:
            return path.read_text(encoding="utf-8")

        if datetime.now(UTC) < unlock_time(year, day):
            raise AocError(f"Puzzle {year}-12-{day:02} is not unlocked yet.")
        if not self._config.session_cookie:
            raise AocError("No sessionCookie set in aoc2026.config.json.")

        print(f"Downloading {url}")
        body = (self._fetch or make_fetch(self._config))(url)
        if not body.strip():
            raise AocError(f"GET {url} returned an empty body; not caching it.")
        _write_atomic(path, body)
        return body
