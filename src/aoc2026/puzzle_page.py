"""Extract the title and example candidates from a puzzle page's HTML.

The candidates (code blocks and emphasized values, with their paragraph) are written to a
file so the `/scaffold` skill can pair examples with answers without reading the whole page.
"""

import html
import re
from dataclasses import asdict, dataclass

_TITLE = re.compile(r"<h2>--- Day \d+: (.*?) ---</h2>", re.DOTALL)
_ARTICLE = re.compile(r"<article class=\"day-desc\">(.*?)</article>", re.DOTALL)
_PRE = re.compile(r"<pre><code>(.*?)</code></pre>", re.DOTALL)
_PARAGRAPH = re.compile(r"<p>(.*?)</p>", re.DOTALL)
_EM_CODE = re.compile(r"<code><em>(.*?)</em></code>", re.DOTALL)
_TAG = re.compile(r"<[^>]+>")


def _text(fragment: str) -> str:
    return html.unescape(_TAG.sub("", fragment))


@dataclass(frozen=True, slots=True)
class CodeBlock:
    part: int
    text: str
    preceding_paragraph: str


@dataclass(frozen=True, slots=True)
class Emphasized:
    part: int
    value: str
    paragraph: str


@dataclass(frozen=True, slots=True)
class ExampleCandidates:
    title: str
    code_blocks: list[CodeBlock]
    emphasized: list[Emphasized]

    def to_json_object(self) -> dict[str, object]:
        return asdict(self)


def parse_title(page: str) -> str | None:
    match = _TITLE.search(page)
    return html.unescape(match.group(1)).strip() if match else None


def parse_candidates(page: str) -> ExampleCandidates:
    code_blocks: list[CodeBlock] = []
    emphasized: list[Emphasized] = []
    for part, article in enumerate(_ARTICLE.findall(page), start=1):
        last_paragraph = ""
        for tag in re.finditer(r"<p>.*?</p>|<pre><code>.*?</code></pre>", article, re.DOTALL):
            fragment = tag.group(0)
            if pre := _PRE.fullmatch(fragment):
                code_blocks.append(CodeBlock(part, _text(pre.group(1)), last_paragraph))
            elif paragraph := _PARAGRAPH.fullmatch(fragment):
                last_paragraph = _text(paragraph.group(1)).strip()
                emphasized.extend(
                    Emphasized(part, _text(value), last_paragraph)
                    for value in _EM_CODE.findall(paragraph.group(1))
                )
    return ExampleCandidates(parse_title(page) or "", code_blocks, emphasized)
