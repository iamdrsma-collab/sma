"""Load the topic bank and the content library, and join them by title.

The topic bank (content-bank/topics.json) holds the 400 titles. The content
library (content-library/*.json) holds the teaching content for each title.
Joining on the exact title means content can never drift onto the wrong topic.
Entries are scoped to a programme, so a title that appears in two programmes
can carry different content in each.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .text import count_words

ROOT = Path(__file__).resolve().parents[2]
TOPICS_FILE = ROOT / "content-bank" / "topics.json"
LIBRARY_DIR = ROOT / "content-library"

REQUIRED_FIELDS = ("hook", "speaker", "problem", "lesson", "action", "closing", "keywords")

# Upper limits, in words, for each field of a content-library entry.
WORD_LIMITS = {
    "hook": 10,
    "speaker": 5,
    "problem": 28,
    "lesson": 54,
    "action": 16,
    "line": 18,
    "closing": 9,
}
MIN_LESSON_POINTS = 2
MIN_KEYWORDS = 2
MAX_KEYWORDS = 4

CRISIS_PHRASES = (
    "suicide",
    "suicidal",
    "self-harm",
    "crisis",
    "hopeless",
    "safety plan",
    "psychological first aid",
)
SAFEGUARDING_PHRASES = (
    "abuse",
    "neglect",
    "safeguarding",
    "discloses",
    "mandatory reporting",
    "child protection",
    "may not be safe",
)
CLINICAL_PHRASES = (
    "depression",
    "depressive",
    "anxiety",
    "bipolar",
    "schizophrenia",
    "obsessive-compulsive",
    "ocd",
    "ptsd",
    "post-traumatic",
    "trauma",
    "eating disorder",
    "phobia",
    "substance use",
    "dissociation",
    "personality disorder",
    "adhd",
    "attention-deficit",
    "autism",
    "panic",
    "seasonal affective",
    "grief",
    "bereavement",
    "neurodiversity",
    "developmental delay",
    "burnout",
    "distress",
    "mental status",
    "risk assessment",
    "screening",
)
CHILD_PHRASES = (
    "child",
    "teen",
    "adolescent",
    "pupil",
    "school",
    "sibling",
    "parent",
    "divorce",
)
THEORY_PHRASES = (
    "theory",
    "freud",
    "rogers",
    "maslow",
    "bandura",
    "erikson",
    "piaget",
    "behaviourism",
    "humanistic",
)


@dataclass(frozen=True)
class Topic:
    """One Shorts topic with its teaching content."""

    topic_id: str
    number: int
    title: str
    programme_id: str
    programme: str
    series_identity: str
    section_code: str
    section_title: str
    hook: str
    speaker: str
    problem: str
    lesson: tuple[str, ...]
    action: str
    line: str | None
    closing: str
    keywords: tuple[str, ...]
    flags: tuple[str, ...]

    @property
    def section(self) -> str:
        return f"{self.section_code}. {self.section_title}"


def _matches(text: str, phrases: tuple[str, ...]) -> bool:
    return any(re.search(r"\b" + re.escape(phrase), text) for phrase in phrases)


def detect_flags(row: dict, entry: dict) -> tuple[str, ...]:
    """Work out the content flags for a topic.

    Flags drive the review requirements, the checklist and the on-screen
    notes. A library entry can add flags with a "flags" list, but cannot
    remove the ones detected here.
    """
    title = row["title"].lower()
    programme_id = row["programme_id"]
    section = row["section_code"]
    flags = set(entry.get("flags", []))

    if _matches(title, CRISIS_PHRASES):
        flags.add("crisis")
    if _matches(title, SAFEGUARDING_PHRASES) or (
        programme_id == "CAC" and "trauma" in title
    ):
        flags.add("safeguarding")
    if programme_id == "MHC" or _matches(title, CLINICAL_PHRASES):
        flags.add("clinical")
    if programme_id == "CAC" or _matches(title, CHILD_PHRASES):
        flags.add("child")
    if section == "I":
        flags.add("case")
    if section == "J":
        flags.add("programme")
    if _matches(title, THEORY_PHRASES):
        flags.add("theory")
    if (
        (programme_id in ("CAC", "CP") and section == "D")
        or (programme_id in ("MHC", "MFT") and section == "E")
        or title.startswith("demonstrating")
    ):
        flags.add("skills")

    return tuple(sorted(flags))


def load_topic_rows(path: Path = TOPICS_FILE) -> list[dict]:
    """Read the topic bank and return one row per topic, numbered 1-100."""
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)

    rows: list[dict] = []
    for programme in data["programmes"]:
        number = 0
        for section in programme["sections"]:
            for title in section["topics"]:
                number += 1
                rows.append(
                    {
                        "topic_id": f"{programme['id']}-{number:03d}",
                        "number": number,
                        "title": title,
                        "programme_id": programme["id"],
                        "programme": programme["name"],
                        "series_identity": programme["seriesIdentity"],
                        "section_code": section["code"],
                        "section_title": section["title"],
                    }
                )
    return rows


def _entry_programme(entry: dict, data: dict) -> str | None:
    """Return the programme an entry belongs to, or None if it serves any."""
    programme = entry.get("programme") or data.get("programmeId")
    return str(programme).upper() if programme else None


def load_library(directory: Path = LIBRARY_DIR) -> dict[tuple[str | None, str], dict]:
    """Read every content-library file and return entries keyed by (programme, title).

    An entry belongs to the programme named by its own "programme" field or,
    failing that, by the file's "programmeId". An entry with neither serves
    any programme.
    """
    entries: dict[tuple[str | None, str], dict] = {}
    for path in sorted(directory.glob("*.json")):
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        for entry in data["topics"]:
            key = (_entry_programme(entry, data), entry["title"])
            if key in entries:
                raise ValueError(
                    f"Duplicate library entry for {key[0] or 'any programme'}: "
                    f"'{key[1]}' in {path.name}"
                )
            entries[key] = entry
    return entries


def load_all() -> list[Topic]:
    """Return every topic joined with its content-library entry."""
    rows = load_topic_rows()
    entries = load_library()
    topics: list[Topic] = []

    for row in rows:
        entry = entries.get((row["programme_id"], row["title"]))
        if entry is None:
            entry = entries.get((None, row["title"]))
        if entry is None:
            raise ValueError(
                f"No content-library entry for {row['topic_id']} '{row['title']}'"
            )
        topics.append(
            Topic(
                topic_id=row["topic_id"],
                number=row["number"],
                title=row["title"],
                programme_id=row["programme_id"],
                programme=row["programme"],
                series_identity=row["series_identity"],
                section_code=row["section_code"],
                section_title=row["section_title"],
                hook=entry["hook"],
                speaker=entry["speaker"],
                problem=entry["problem"],
                lesson=tuple(entry["lesson"]),
                action=entry["action"],
                line=entry.get("line"),
                closing=entry["closing"],
                keywords=tuple(entry["keywords"]),
                flags=detect_flags(row, entry),
            )
        )
    return topics


def unused_entries(topics: list[Topic], directory: Path = LIBRARY_DIR) -> list[str]:
    """Return a description of every library entry that no topic uses."""
    entries = load_library(directory)
    used = set()
    for topic in topics:
        used.add((topic.programme_id, topic.title))
        used.add((None, topic.title))
    return [
        f"{programme or 'any programme'}: '{title}'"
        for programme, title in sorted(entries, key=lambda key: (key[0] or "", key[1]))
        if (programme, title) not in used
    ]


def duplicate_titles() -> list[str]:
    """Return titles that appear more than once inside the same programme."""
    counts = Counter((row["programme_id"], row["title"]) for row in load_topic_rows())
    return [
        f"{programme}: '{title}'"
        for (programme, title), count in sorted(counts.items())
        if count > 1
    ]


def validate(topics: list[Topic]) -> list[str]:
    """Return a list of problems with the content library (empty if none)."""
    problems: list[str] = []

    for topic in topics:
        where = f"{topic.topic_id} '{topic.title}'"

        for field in REQUIRED_FIELDS:
            if not getattr(topic, field):
                problems.append(f"{where}: missing '{field}'")
        if len(topic.lesson) < MIN_LESSON_POINTS:
            problems.append(f"{where}: lesson needs at least {MIN_LESSON_POINTS} points")
        if not MIN_KEYWORDS <= len(topic.keywords) <= MAX_KEYWORDS:
            problems.append(
                f"{where}: keywords must have {MIN_KEYWORDS}-{MAX_KEYWORDS} items"
            )

        for field, limit in WORD_LIMITS.items():
            value = getattr(topic, field)
            if not value:
                continue
            text = " ".join(value) if isinstance(value, tuple) else value
            words = count_words(text)
            if words > limit:
                problems.append(f"{where}: {field} is {words} words (limit {limit})")

        for field in ("hook", "problem", "action", "closing", "line"):
            text = getattr(topic, field)
            if text and "[INSERT" in text.upper():
                problems.append(f"{where}: {field} still contains a placeholder")

    return problems


def find_topics(topics: list[Topic], query: str) -> list[Topic]:
    """Find topics by ID or by text in the title (case-insensitive)."""
    needle = query.strip().lower()
    exact = [topic for topic in topics if topic.topic_id.lower() == needle]
    if exact:
        return exact
    return [
        topic
        for topic in topics
        if needle in topic.title.lower() or needle in topic.topic_id.lower()
    ]
