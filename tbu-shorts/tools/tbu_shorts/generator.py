"""Build a complete production package for one topic."""

from __future__ import annotations

from dataclasses import dataclass

from . import checklist as checklist_builder
from . import prompts as prompt_loader
from . import styles as style_module
from .library import Topic
from .text import count_words
from .timing import Caption, build_captions, speech_seconds

DEFAULT_VOICE = "Professional lecturer"
# A segment this far over its formula window, or a script this far over the
# target duration, is worth a note.
SEGMENT_TOLERANCE = 4.0
DURATION_TOLERANCE = 1.0

AUDIENCE = {
    "CAC": "Parents, caregivers, teachers, counselors and students",
    "CP": "Students, counselors, educators and the general public",
    "MHC": (
        "People affected by mental health difficulties, their families, students "
        "and the general public"
    ),
    "MFT": "Couples, parents, families, counselors and students",
}
PROGRAMME_AUDIENCE = "Prospective students, counselors and the general public"


@dataclass
class Package:
    """Everything needed to brief, review and produce one Short."""

    topic: Topic
    style_id: str
    style_name: str
    style_best_for: str
    prompt_number: int
    prompt_title: str
    prompt_text: str
    duration: int
    voice: str
    audience: str
    script: style_module.Script
    beats: list[style_module.Beat]
    beat_times: list[tuple[float, float]]
    captions: list[Caption]
    timing: list[dict]
    checklist: list[tuple[str, list[str]]]
    onscreen: list[str]
    notes: list[str]
    word_count: int
    estimated_seconds: float
    review_required: bool


def _timing_rows(beats: list[style_module.Beat], duration: int) -> list[dict]:
    rows: list[dict] = []
    for segment, start, end in style_module.FORMULA[duration]:
        text = " ".join(beat.text for beat in beats if beat.segment == segment)
        seconds = speech_seconds(text)
        window = end - start
        rows.append(
            {
                "segment": segment,
                "label": style_module.SEGMENT_LABELS[segment],
                "window": f"{start}–{end} s",
                "window_seconds": window,
                "words": count_words(text),
                "seconds": round(seconds, 1),
                "over_by": round(max(0.0, seconds - window), 1),
            }
        )
    return rows


def _onscreen_requirements(topic: Topic) -> list[str]:
    items = ["Footer on every segment: Educational content — not clinical advice."]
    if "case" in topic.flags:
        items.append("Problem segment: label the story as a fictional case illustration.")
    if "child" in topic.flags:
        items.append(
            "No identifying details of children; adult actors or consented participants only."
        )
    if "crisis" in topic.flags:
        items.append("End card and description: local crisis line and emergency number.")
    items.append(f"End card: {style_module.INSTITUTION}.")
    return items


def _assemble(topic, duration, style_id, budget):
    """Fit the script to a word budget and time it."""
    script = style_module.assemble(topic, duration, style_id, budget)
    beats = style_module.build_beats(topic, script, style_id)
    captions, beat_times = build_captions(
        beats, speaker_labels=style_module.STYLES[style_id]["multi_speaker"]
    )
    return script, beats, captions, beat_times


def build_package(
    topic: Topic,
    style_id: str | None = None,
    duration: int = 60,
    voice: str = DEFAULT_VOICE,
    prompt_number: int | None = None,
) -> Package:
    """Assemble the script, captions, checklist and prompt for one topic."""
    notes: list[str] = []

    if style_id is None:
        style_id = style_module.suggest_style(topic)
        notes.append(
            f"Style auto-selected for section {topic.section_code}: "
            f"{style_module.STYLES[style_id]['name']}. Use --style to override."
        )
    style = style_module.STYLES[style_id]

    budget = style_module.DURATIONS[duration]["words"]
    script, beats, captions, beat_times = _assemble(topic, duration, style_id, budget)
    # If the estimated running time is over the target, tighten the word
    # budget and rebuild. Extra lesson points, the demonstration line and the
    # linking sentences are left out first; the core teaching point is kept.
    for _ in range(3):
        if not captions or captions[-1].end <= duration + DURATION_TOLERANCE:
            break
        tighter = _assemble(topic, duration, style_id, budget - 4)
        if tighter[0] == script:
            break
        budget -= 4
        script, beats, captions, beat_times = tighter

    number = prompt_number or style["prompt"]
    prompt = prompt_loader.load_prompts()[number]
    prompt_text, leftovers = prompt_loader.fill_prompt(prompt.text, topic, duration, voice)
    if leftovers:
        notes.append(
            "The AI prompt still has placeholders to complete during review: "
            + ", ".join(leftovers)
            + "."
        )

    if style_id == "simulation" and not topic.line:
        notes.append(
            "This topic has no demonstration line, so the counselor's response is not "
            "scripted. Add a 'line' to its content-library entry or choose another style."
        )
    if style_id == "simulation" and {"programme", "theory"} & set(topic.flags):
        notes.append(
            "This topic is conceptual or about the programme, so a presentation, "
            "animation or interview style may fit better than a simulation."
        )
    if topic.line and not script.line:
        notes.append(f"The demonstration line was left out to fit {duration} seconds.")
    if style_id != "interview" and not script.bridge_lesson:
        notes.append("The linking sentences between segments were left out to fit the duration.")

    timing = _timing_rows(beats, duration)
    estimated_seconds = captions[-1].end if captions else 0.0
    if estimated_seconds > duration + DURATION_TOLERANCE:
        notes.append(
            f"Estimated running time is about {estimated_seconds:.0f} seconds, over the "
            f"{duration}-second target. Trim the script before recording."
        )
    over = [row for row in timing if row["over_by"] > SEGMENT_TOLERANCE]
    if over:
        names = ", ".join(row["label"].lower() for row in over)
        notes.append(
            f"Estimated speech runs more than {SEGMENT_TOLERANCE:.0f} seconds over the "
            f"formula window for: {names}. Trim those segments or let them run."
        )

    flags = set(topic.flags)
    audience = PROGRAMME_AUDIENCE if "programme" in flags else AUDIENCE[topic.programme_id]

    return Package(
        topic=topic,
        style_id=style_id,
        style_name=style["name"],
        style_best_for=style["best_for"],
        prompt_number=number,
        prompt_title=prompt.title,
        prompt_text=prompt_text,
        duration=duration,
        voice=voice,
        audience=audience,
        script=script,
        beats=beats,
        beat_times=beat_times,
        captions=captions,
        timing=timing,
        checklist=checklist_builder.build_checklist(topic, style_id),
        onscreen=_onscreen_requirements(topic),
        notes=notes,
        word_count=sum(count_words(beat.text) for beat in beats),
        estimated_seconds=estimated_seconds,
        review_required=bool(flags & checklist_builder.REVIEW_FLAGS),
    )
