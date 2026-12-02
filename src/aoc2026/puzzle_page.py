"""Extract the title from a puzzle page's HTML."""

import html
import re

_TITLE = re.compile(r"<h2>--- Day \d+: (.*?) ---</h2>", re.DOTALL)


def parse_title(page: str) -> str | None:
    match = _TITLE.search(page)
    return html.unescape(match.group(1)).strip() if match else None
