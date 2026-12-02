"""Timing, caption chunking and SRT output.

Speech is planned at 150 words per minute. Caption timings are therefore
estimates: they should be re-synced in the editing tool after recording.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .text import count_words, split_sentences

WORDS_PER_MINUTE = 150
WORDS_PER_SECOND = WORDS_PER_MINUTE / 60
MIN_CAPTION_SECONDS = 1.0
CAPTION_GAP = 0.1
SEGMENT_GAP = 0.3
MAX_CAPTION_CHARS = 60
MAX_LINE_CHARS = 34
SHORT_PIECE_CHARS = 25

_CLAUSE_RE = re.compile(r"(?<=[,;:])\s+")


@dataclass
class Caption:
    index: int
    start: float
    end: float
    raw: str
    text: str
    speaker: str


def speech_seconds(text: str) -> float:
    """Estimated time to speak the text at the planning rate."""
    return count_words(text) / WORDS_PER_SECOND


def _split_clauses(sentence: str) -> list[str]:
    return [part.strip() for part in _CLAUSE_RE.split(sentence) if part.strip()]


def _split_balanced(text: str, max_chars: int) -> list[str]:
    """Split text into the fewest pieces that fit, with similar lengths."""
    if len(text) <= max_chars:
        return [text]

    words = text.split()
    pieces_needed = -(-len(text) // max_chars)
    target = len(text) / pieces_needed

    pieces: list[str] = []
    current: list[str] = []
    current_length = 0
    for word in words:
        addition = len(word) + (1 if current else 0)
        if current and current_length + addition > target and len(pieces) < pieces_needed - 1:
            pieces.append(" ".join(current))
            current = [word]
            current_length = len(word)
        else:
            current.append(word)
            current_length += addition
    if current:
        pieces.append(" ".join(current))
    return pieces


def _fits(text: str, max_line: int = MAX_LINE_CHARS) -> bool:
    """True if the text can be shown on two lines within the limit."""
    return all(len(line) <= max_line for line in wrap_caption(text, max_line).split("\n"))


def _split_to_fit(text: str, prefix: str = "") -> list[str]:
    """Split text until every piece, with its prefix, fits the two-line limit."""
    if _fits(prefix + text) or " " not in text:
        return [text]
    words = text.split()
    middle = len(words) // 2
    return _split_to_fit(" ".join(words[:middle]), prefix) + _split_to_fit(
        " ".join(words[middle:]), prefix
    )


def chunk_text(
    text: str, max_chars: int = MAX_CAPTION_CHARS, prefix: str = ""
) -> list[str]:
    """Split spoken text into caption-sized chunks at natural break points.

    ``prefix`` is shown before every chunk, for example a speaker label. It
    is allowed for in the length, and no chunk is returned that cannot be
    wrapped onto two lines once the prefix is added.
    """
    available = max(1, max_chars - len(prefix))
    pieces: list[str] = []
    for sentence in split_sentences(text):
        if len(sentence) <= available:
            pieces.append(sentence)
            continue
        clauses = _split_clauses(sentence)
        if len(clauses) > 1:
            for clause in clauses:
                pieces.extend(_split_balanced(clause, available))
        else:
            pieces.extend(_split_balanced(sentence, available))
    pieces = [part for piece in pieces for part in _split_to_fit(piece, prefix)]

    chunks: list[str] = []
    current = ""
    for piece in pieces:
        if not current:
            current = piece
            continue
        candidate = f"{current} {piece}"
        short = min(len(current), len(piece)) <= SHORT_PIECE_CHARS
        if short and len(candidate) <= available and _fits(prefix + candidate):
            current = candidate
        else:
            chunks.append(current)
            current = piece
    if current:
        chunks.append(current)
    return chunks


def wrap_caption(text: str, max_line: int = MAX_LINE_CHARS) -> str:
    """Wrap a caption onto at most two balanced lines."""
    if len(text) <= max_line:
        return text

    words = text.split()
    best: tuple[int, str, str] | None = None
    for index in range(1, len(words)):
        first = " ".join(words[:index])
        second = " ".join(words[index:])
        if len(first) <= max_line and len(second) <= max_line:
            difference = abs(len(first) - len(second))
            if best is None or difference < best[0]:
                best = (difference, first, second)
    if best is not None:
        return f"{best[1]}\n{best[2]}"

    # No split fits the limit (a very long word): use the most balanced split.
    middle = len(words) // 2
    return " ".join(words[:middle]) + "\n" + " ".join(words[middle:])


def build_captions(
    beats, speaker_labels: bool = False
) -> tuple[list[Caption], list[tuple[float, float]]]:
    """Time every beat and return captions plus the (start, end) of each beat.

    With ``speaker_labels`` the captions are chunked to leave room for the
    speaker label that ``caption_text`` and ``to_srt`` put in front.
    """
    captions: list[Caption] = []
    beat_times: list[tuple[float, float]] = []
    clock = 0.0
    previous_segment = None

    for beat in beats:
        if previous_segment is not None and beat.segment != previous_segment:
            clock += SEGMENT_GAP
        previous_segment = beat.segment

        start = clock
        prefix = f"{beat.speaker}: " if speaker_labels else ""
        for chunk in chunk_text(beat.text, prefix=prefix):
            duration = max(MIN_CAPTION_SECONDS, speech_seconds(chunk))
            end = clock + duration
            captions.append(
                Caption(
                    index=len(captions) + 1,
                    start=clock,
                    end=end,
                    raw=chunk,
                    text=wrap_caption(chunk),
                    speaker=beat.speaker,
                )
            )
            clock = end + CAPTION_GAP
        beat_times.append((start, clock - CAPTION_GAP))

    return captions, beat_times


def caption_text(caption: Caption, speaker_labels: bool = False) -> str:
    """The final caption text, wrapped for display."""
    text = f"{caption.speaker}: {caption.raw}" if speaker_labels else caption.raw
    return wrap_caption(text)


def format_timestamp(seconds: float) -> str:
    """Format seconds as an SRT timestamp, HH:MM:SS,mmm."""
    milliseconds = int(round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def to_srt(captions: list[Caption], speaker_labels: bool = False) -> str:
    """Render captions as an SRT file."""
    blocks: list[str] = []
    for caption in captions:
        blocks.append(
            f"{caption.index}\n"
            f"{format_timestamp(caption.start)} --> {format_timestamp(caption.end)}\n"
            f"{caption_text(caption, speaker_labels)}"
        )
    return "\n\n".join(blocks) + "\n"
