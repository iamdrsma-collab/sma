"""Render a production package as Markdown, SRT or JSON."""

from __future__ import annotations

import json

from .generator import Package
from .styles import FORMULA, SEGMENT_LABELS, STYLES
from .timing import caption_text, format_timestamp, to_srt

# A segment within this many seconds of its window is treated as on target.
TIMING_STATUS_TOLERANCE = 0.5


def _cell(text: str) -> str:
    """Make text safe to put in a Markdown table cell."""
    return (text or "—").replace("|", "\\|").replace("\n", " ")


def _clock(seconds: float) -> str:
    total = int(round(seconds))
    minutes, secs = divmod(total, 60)
    return f"{minutes}:{secs:02d}"


def _formula_text(duration: int) -> str:
    return " · ".join(
        f"{SEGMENT_LABELS[segment]} {start}–{end} s"
        for segment, start, end in FORMULA[duration]
    )


def render_markdown(package: Package) -> str:
    """Render the full production package as Markdown."""
    topic = package.topic
    lines: list[str] = []

    lines.append(f"# {topic.topic_id} — {topic.title}")
    lines.append("")
    lines.append("| | |")
    lines.append("|---|---|")
    lines.append(f"| Programme | {topic.programme} |")
    lines.append(f"| Section | {topic.section} |")
    lines.append(f"| Series | {topic.series_identity} |")
    lines.append(f"| Topic ID | {topic.topic_id} |")
    lines.append(f"| Content flags | {', '.join(topic.flags) if topic.flags else 'none'} |")
    lines.append("")
    review = (
        " A qualified professional must review this script before production."
        if package.review_required
        else " Review it before production."
    )
    lines.append(f"> **Draft for review.** Generated from the TBU Shorts content library.{review}")
    lines.append("")

    lines.append("## Production brief")
    lines.append("")
    lines.append("| | |")
    lines.append("|---|---|")
    lines.append("| Format | 9:16 vertical |")
    lines.append(f"| Target duration | {package.duration} seconds |")
    lines.append(
        f"| Style | {package.style_name} (Prompt {package.prompt_number}: {package.prompt_title}) |"
    )
    lines.append(f"| Best for | {package.style_best_for} |")
    lines.append(f"| Presenter voice | {package.voice} |")
    lines.append(f"| Audience | {package.audience} |")
    lines.append(f"| Spoken words | {package.word_count} |")
    lines.append(
        f"| Estimated running time | about {package.estimated_seconds:.0f} seconds, "
        "including pauses, at 150 words per minute |"
    )
    lines.append(f"| Formula windows | {_formula_text(package.duration)} |")
    lines.append("")

    lines.append("### On-screen requirements")
    lines.append("")
    for item in package.onscreen:
        lines.append(f"- {item}")
    lines.append("")

    if package.notes:
        lines.append("### Notes")
        lines.append("")
        for note in package.notes:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("## Script")
    lines.append("")
    lines.append("| Time (est.) | Segment | Speaker | Script | On-screen text | Visual |")
    lines.append("|---|---|---|---|---|---|")
    for beat, (start, end) in zip(package.beats, package.beat_times):
        speaker = beat.speaker if not beat.role else f"{beat.speaker} ({beat.role})"
        lines.append(
            f"| {_clock(start)}–{_clock(end)} | {SEGMENT_LABELS[beat.segment]} | {speaker} "
            f"| {_cell(beat.text)} | {_cell(beat.onscreen)} | {_cell(beat.visual)} |"
        )
    lines.append("")

    lines.append("## Timing check")
    lines.append("")
    lines.append(
        "Speech is estimated at 150 words per minute. The formula windows are targets."
    )
    lines.append("")
    lines.append("| Segment | Formula window | Words | Est. speech | Over window |")
    lines.append("|---|---|---|---|---|")
    for row in package.timing:
        if row["over_by"] > TIMING_STATUS_TOLERANCE:
            status = f"+{row['over_by']:.1f} s"
        else:
            status = "—"
        lines.append(
            f"| {row['label']} | {row['window']} | {row['words']} | {row['seconds']:.1f} s | {status} |"
        )
    lines.append("")

    lines.append("## Captions")
    lines.append("")
    lines.append(
        f"Also saved as `{topic.topic_id}.srt`. Timings are estimates; re-sync them in "
        "your editor after recording."
    )
    lines.append("")
    lines.append("| # | Start | End | Text |")
    lines.append("|---|---|---|---|")
    speaker_labels = STYLES[package.style_id]["multi_speaker"]
    for caption in package.captions:
        lines.append(
            f"| {caption.index} | {format_timestamp(caption.start)} | "
            f"{format_timestamp(caption.end)} | "
            f"{_cell(caption_text(caption, speaker_labels))} |"
        )
    lines.append("")

    lines.append("## Production checklist")
    for title, items in package.checklist:
        lines.append("")
        lines.append(f"### {title}")
        lines.append("")
        for item in items:
            lines.append(f"- [ ] {item}")
    lines.append("")

    lines.append(f"## AI video prompt (Prompt {package.prompt_number}: {package.prompt_title})")
    lines.append("")
    lines.append(
        "Copy this into your AI video tool. The script above is the source for the spoken content."
    )
    lines.append("")
    lines.append("```text")
    lines.append(package.prompt_text)
    lines.append("```")
    lines.append("")

    lines.append("## Review and sign-off")
    lines.append("")
    lines.append("- [ ] Content accuracy reviewed by (name and qualification):")
    lines.append("- [ ] Safeguarding or crisis content checked by (if applicable):")
    lines.append("- [ ] Approved for production by:")
    lines.append("- Date:")
    lines.append("")

    return "\n".join(lines)


def render_srt(package: Package) -> str:
    """Render the captions as an SRT file."""
    return to_srt(package.captions, speaker_labels=STYLES[package.style_id]["multi_speaker"])


def package_to_dict(package: Package) -> dict:
    """Return the package as plain data, ready for json.dumps."""
    topic = package.topic
    return {
        "topic": {
            "id": topic.topic_id,
            "title": topic.title,
            "programme_id": topic.programme_id,
            "programme": topic.programme,
            "series_identity": topic.series_identity,
            "section_code": topic.section_code,
            "section_title": topic.section_title,
            "flags": list(topic.flags),
        },
        "brief": {
            "format": "9:16 vertical",
            "duration": package.duration,
            "style": package.style_id,
            "style_name": package.style_name,
            "best_for": package.style_best_for,
            "voice": package.voice,
            "audience": package.audience,
            "word_count": package.word_count,
            "estimated_seconds": round(package.estimated_seconds, 1),
            "formula": [
                {"segment": segment, "start": start, "end": end}
                for segment, start, end in FORMULA[package.duration]
            ],
        },
        "review_required": package.review_required,
        "script": [
            {
                "segment": beat.segment,
                "speaker": beat.speaker,
                "role": beat.role,
                "text": beat.text,
                "onscreen": beat.onscreen,
                "visual": beat.visual,
                "start": round(start, 2),
                "end": round(end, 2),
            }
            for beat, (start, end) in zip(package.beats, package.beat_times)
        ],
        "captions": [
            {
                "index": caption.index,
                "start": format_timestamp(caption.start),
                "end": format_timestamp(caption.end),
                "speaker": caption.speaker,
                "text": caption.text,
            }
            for caption in package.captions
        ],
        "timing": package.timing,
        "checklist": {title: items for title, items in package.checklist},
        "onscreen_requirements": package.onscreen,
        "ai_prompt": {
            "number": package.prompt_number,
            "title": package.prompt_title,
            "text": package.prompt_text,
        },
        "notes": package.notes,
    }


def render_json(package: Package) -> str:
    """Render the package as JSON."""
    return json.dumps(package_to_dict(package), indent=2, ensure_ascii=False) + "\n"
