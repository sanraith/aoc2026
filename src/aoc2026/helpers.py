"""Puzzle-agnostic input helpers."""


def lines(data: str) -> list[str]:
    """Split into lines, dropping the final empty line produced by a trailing newline."""
    return data.splitlines()


def blocks(data: str) -> list[str]:
    """Split into blocks separated by blank lines."""
    return data.strip("\n").split("\n\n")
