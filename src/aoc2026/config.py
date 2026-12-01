"""Loading of `aoc2026.config.json` (gitignored; holds the session cookie)."""

import json
from dataclasses import dataclass
from pathlib import Path

CONFIG_FILE_NAME = "aoc2026.config.json"
DEFAULT_EVENT_YEAR = 2026


class ConfigError(Exception):
    """The config file exists but cannot be used."""


@dataclass(frozen=True, slots=True)
class Config:
    base_path: Path
    event_year: int = DEFAULT_EVENT_YEAR
    session_cookie: str = ""
    copy_result_to_clipboard: bool = False

    @property
    def input_dir(self) -> Path:
        return self.base_path / "input"

    @property
    def cache_dir(self) -> Path:
        return self.base_path / ".cache"

    def input_path(self, day: int) -> Path:
        return self.input_dir / f"day{day:02}.txt"

    def __repr__(self) -> str:  # never leak the cookie into logs
        return (
            f"Config(base_path={self.base_path!r}, event_year={self.event_year}, "
            f"copy_result_to_clipboard={self.copy_result_to_clipboard})"
        )


def find_base_path(start: Path | None = None) -> Path:
    """Nearest parent holding the config file, else nearest holding `pyproject.toml`."""
    origin = (start or Path.cwd()).resolve()
    for marker in (CONFIG_FILE_NAME, "pyproject.toml"):
        for directory in (origin, *origin.parents):
            if (directory / marker).is_file():
                return directory
    return origin


def load_config(start: Path | None = None) -> Config:
    """Load the config; a missing file yields defaults (no cookie, no clipboard)."""
    base_path = find_base_path(start)
    path = base_path / CONFIG_FILE_NAME
    if not path.is_file():
        return Config(base_path)

    try:
        raw: object = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ConfigError(f"Cannot read {path}: {error}") from error
    if not isinstance(raw, dict):
        raise ConfigError(f"{path} must contain a JSON object.")

    values: dict[str, object] = {str(k): v for k, v in raw.items()}  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
    year = values.get("eventYear", DEFAULT_EVENT_YEAR)
    cookie = values.get("sessionCookie", "")
    copy = values.get("copyResultToClipboard", False)
    if not isinstance(year, int) or isinstance(year, bool):
        raise ConfigError(f"{path}: 'eventYear' must be an integer.")
    if not isinstance(cookie, str):
        raise ConfigError(f"{path}: 'sessionCookie' must be a string.")
    if not isinstance(copy, bool):
        raise ConfigError(f"{path}: 'copyResultToClipboard' must be true or false.")
    return Config(base_path, year, cookie, copy)
