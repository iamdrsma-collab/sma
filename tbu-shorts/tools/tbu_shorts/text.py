"""Small text helpers shared by the generator modules."""

from __future__ import annotations

import re

_SENTENCE_RE = re.compile(r"[^.!?]+[.!?]+[\"'”’)]*|[^.!?]+$")


def count_words(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def split_sentences(text: str) -> list[str]:
    """Split text into sentences, keeping their punctuation."""
    return [part.strip() for part in _SENTENCE_RE.findall(text) if part.strip()]


def lower_first(text: str) -> str:
    """Lower-case the first letter unless the word looks like an acronym."""
    if not text:
        return text
    first = text[0]
    if first.isupper() and (len(text) == 1 or not text[1].isupper()):
        return first.lower() + text[1:]
    return text
