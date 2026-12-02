#!/usr/bin/env python3
"""Regenerate topics.md and topics.csv from topics.json.

topics.json is the single source of truth for the 400 Shorts topics.
Run this after editing topics.json:

    python3 tools/export_topics.py

The script refuses to write anything if the bank does not contain exactly
4 programmes x 10 sections x 10 topics (400 topics in total).
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "content-bank" / "topics.json"
MARKDOWN = ROOT / "content-bank" / "topics.md"
CSV_FILE = ROOT / "content-bank" / "topics.csv"

EXPECTED_PROGRAMMES = 4
EXPECTED_SECTIONS = 10
EXPECTED_TOPICS_PER_SECTION = 10
EXPECTED_TOPICS_PER_PROGRAMME = 100

CSV_FIELDS = [
    "topic_id",
    "programme_id",
    "programme",
    "series_identity",
    "section_code",
    "section_title",
    "topic_number",
    "topic_title",
]


def load_source() -> dict:
    with SOURCE.open(encoding="utf-8") as handle:
        return json.load(handle)


def topic_count(programme: dict) -> int:
    return sum(len(section["topics"]) for section in programme["sections"])


def build_rows(data: dict) -> list[dict]:
    """Flatten the bank into one row per topic, numbering 1-100 per programme."""
    rows: list[dict] = []
    for programme in data["programmes"]:
        number = 0
        for section in programme["sections"]:
            for title in section["topics"]:
                number += 1
                rows.append(
                    {
                        "topic_id": f"{programme['id']}-{number:03d}",
                        "programme_id": programme["id"],
                        "programme": programme["name"],
                        "series_identity": programme["seriesIdentity"],
                        "section_code": section["code"],
                        "section_title": section["title"],
                        "topic_number": number,
                        "topic_title": title,
                    }
                )
    return rows


def validate(data: dict, rows: list[dict]) -> list[str]:
    problems: list[str] = []
    programmes = data["programmes"]

    if len(programmes) != EXPECTED_PROGRAMMES:
        problems.append(
            f"Expected {EXPECTED_PROGRAMMES} programmes, found {len(programmes)}."
        )

    for programme in programmes:
        name = programme["name"]
        sections = programme["sections"]

        if len(sections) != EXPECTED_SECTIONS:
            problems.append(
                f"{name}: expected {EXPECTED_SECTIONS} sections, found {len(sections)}."
            )
        for section in sections:
            if len(section["topics"]) != EXPECTED_TOPICS_PER_SECTION:
                problems.append(
                    f"{name} section {section['code']}: expected "
                    f"{EXPECTED_TOPICS_PER_SECTION} topics, found {len(section['topics'])}."
                )
        if topic_count(programme) != EXPECTED_TOPICS_PER_PROGRAMME:
            problems.append(
                f"{name}: expected {EXPECTED_TOPICS_PER_PROGRAMME} topics, "
                f"found {topic_count(programme)}."
            )

        duplicates = Counter(
            title for section in sections for title in section["topics"]
        )
        for title, count in duplicates.items():
            if count > 1:
                problems.append(f"{name}: duplicate topic '{title}' ({count} times).")

    expected_total = EXPECTED_PROGRAMMES * EXPECTED_TOPICS_PER_PROGRAMME
    if len(rows) != expected_total:
        problems.append(f"Expected {expected_total} topics in total, found {len(rows)}.")

    ids = [row["topic_id"] for row in rows]
    if len(set(ids)) != len(ids):
        problems.append("Topic IDs are not unique.")

    return problems


def write_markdown(data: dict, rows: list[dict]) -> None:
    lines: list[str] = [
        f"# {data['document']} — Topic Bank",
        "",
        f"{data['institution']} ({data['shortName']}) · Academic year {data['academicYear']}",
        "",
        f"Website: {data['website']}",
        "",
        "> Generated from `topics.json` by `tools/export_topics.py`. "
        "Edit the JSON file, then re-run the script.",
        "",
        "## Summary",
        "",
        "| # | Programme | Series identity | Topics |",
        "|---|---|---|---|",
    ]

    for index, programme in enumerate(data["programmes"], start=1):
        lines.append(
            f"| {index} | {programme['name']} | {programme['seriesIdentity']} "
            f"| {topic_count(programme)} |"
        )
    lines.append(f"| | **Total** | | **{len(rows)}** |")
    lines.append("")

    for index, programme in enumerate(data["programmes"], start=1):
        lines.append(f"## {index}. {programme['name']}")
        lines.append("")
        lines.append(f"**Series identity:** {programme['seriesIdentity']}")
        lines.append("")
        lines.append(programme["focus"])
        lines.append("")

        for section in programme["sections"]:
            lines.append(f"### {section['code']}. {section['title']}")
            lines.append("")
            lines.append("| # | ID | Topic |")
            lines.append("|---|---|---|")
            for row in rows:
                if (
                    row["programme_id"] == programme["id"]
                    and row["section_code"] == section["code"]
                ):
                    lines.append(
                        f"| {row['topic_number']} | {row['topic_id']} | {row['topic_title']} |"
                    )
            lines.append("")

    MARKDOWN.write_text("\n".join(lines), encoding="utf-8")


def write_csv(rows: list[dict]) -> None:
    # utf-8-sig so spreadsheet apps open the file with the right encoding.
    with CSV_FILE.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    data = load_source()
    rows = build_rows(data)
    problems = validate(data, rows)

    if problems:
        print("Validation failed; nothing was written:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    write_markdown(data, rows)
    write_csv(rows)

    print(f"OK: {len(rows)} topics across {len(data['programmes'])} programmes")
    for programme in data["programmes"]:
        print(
            f"  {programme['id']:>3}  {topic_count(programme):>3} topics  "
            f"{programme['name']}"
        )
    print(f"Wrote {MARKDOWN.relative_to(ROOT)}")
    print(f"Wrote {CSV_FILE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
