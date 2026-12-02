"""Read the ten copy-and-use AI prompts and fill in the placeholders."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .library import ROOT, Topic

PROMPTS_FILE = ROOT / "production" / "ai-prompts.md"

_HEADING = re.compile(r"^## Prompt (\d+):\s*(.+?)\s*$")
_FENCE = re.compile(r"^```")
_LEFTOVER = re.compile(r"\[INSERT [^\]]+\]")

# Longest first: "[INSERT TOPIC]" is a prefix of a longer placeholder.
PLACEHOLDERS = (
    ("[INSERT TOPIC OR CAREER OPPORTUNITY]", "topic"),
    ("[INSERT COUNSELING TECHNIQUE]", "topic"),
    ("[INSERT PROGRAMME NAME]", "programme"),
    ("[INSERT QUESTION]", "question"),
    ("[INSERT TOPIC]", "topic"),
)


@dataclass(frozen=True)
class Prompt:
    number: int
    title: str
    text: str


def load_prompts(path: Path = PROMPTS_FILE) -> dict[int, Prompt]:
    """Return the prompts in ai-prompts.md, keyed by number."""
    prompts: dict[int, Prompt] = {}
    number: int | None = None
    title = ""
    lines: list[str] = []
    in_block = False

    for line in path.read_text(encoding="utf-8").splitlines():
        heading = _HEADING.match(line)
        if heading and not in_block:
            number, title = int(heading.group(1)), heading.group(2)
            continue
        if _FENCE.match(line):
            if in_block and number is not None:
                prompts[number] = Prompt(number, title, "\n".join(lines).strip())
                lines = []
                in_block = False
                number = None
            elif number is not None:
                in_block = True
            continue
        if in_block:
            lines.append(line)

    return prompts


def fill_prompt(text: str, topic: Topic, duration: int, voice: str) -> tuple[str, list[str]]:
    """Fill the placeholders for a topic and append the production details.

    Returns the filled prompt and any placeholders that still need a human.
    """
    question = topic.title if topic.title.endswith("?") else topic.title.rstrip(".") + "?"
    values = {
        "topic": topic.title,
        "programme": topic.programme,
        "question": question,
    }

    filled = text
    for placeholder, key in PLACEHOLDERS:
        filled = filled.replace(placeholder, values[key])

    leftovers = sorted(set(_LEFTOVER.findall(filled)))
    details = (
        "PRODUCTION DETAILS FOR THIS VIDEO:\n"
        f"- Duration: {duration} seconds (use this duration).\n"
        f"- Presenter voice: {voice}.\n"
        f"- Programme: {topic.programme}.\n"
        f"- Series: {topic.series_identity}"
    )
    return f"{filled}\n\n{details}", leftovers
