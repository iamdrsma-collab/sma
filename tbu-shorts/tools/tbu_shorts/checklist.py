"""Production checklist for a generated package."""

from __future__ import annotations

from .library import Topic

REVIEW_FLAGS = frozenset({"clinical", "safeguarding", "crisis", "child"})

STYLE_ITEMS = {
    "expert": "Presenter speaks to camera and gives one real-life example.",
    "simulation": (
        "The counselor demonstrates empathy, active listening and professional "
        "boundaries; the scene is not presented as a real assessment or a "
        "guaranteed treatment."
    ),
    "cinematic": "No exaggerated or sensationalised portrayal of mental health conditions.",
    "animation": "Keywords and diagrams are readable on a phone screen.",
    "demonstration": "Materials and preparation are ready, and the steps are shown in order.",
    "interview": "The expert's credentials are accurate; no fabricated qualifications.",
}


def build_checklist(topic: Topic, style_id: str) -> list[tuple[str, list[str]]]:
    """Return the checklist as (section title, items) pairs."""
    flags = set(topic.flags)

    before: list[str] = []
    if flags & REVIEW_FLAGS:
        before.append(
            "Script reviewed for accuracy by a qualified professional (required for this topic)."
        )
    else:
        before.append("Script reviewed for accuracy by the academic reviewer.")
    if "clinical" in flags:
        before.append("Clinical content checked by a qualified mental health professional.")
    if "safeguarding" in flags:
        before.append("Safeguarding lead has reviewed the scenario and the response.")
    if "crisis" in flags:
        before.append(
            "Crisis resources for the target audience confirmed (local crisis line and emergency number)."
        )
    if "child" in flags:
        before.append(
            "No identifying details of children; adult actors or consented participants only."
        )
    if "case" in flags:
        before.append("The case is fictional and is labelled as a fictional case illustration.")
    if "programme" in flags:
        before.append("Only verified programme and admission information is used.")
    before.append("Educational content is clearly distinguished from clinical advice.")
    before.append("Presenter and actors briefed on the style, tone and boundaries.")
    before.append(STYLE_ITEMS[style_id])

    production = [
        "9:16 vertical format; caption safe areas checked.",
        "Hook lands in the first three seconds.",
        "One idea only; no jargon without explanation.",
        "Captions burned in and checked against the script.",
        "On-screen keywords match the script.",
        "Voice is clear; music sits well under the voice.",
        "TBU-GE USA branding and end card included.",
    ]

    after = [
        "Final cut reviewed against the script; captions checked for accuracy.",
        "Title, description and tags prepared; related Shorts and playlist linked.",
    ]
    if "crisis" in flags:
        after.append("Crisis resources appear in the description as well as on screen.")
    after.append("Approved by the academic reviewer before publishing.")

    return [
        ("Before production", before),
        ("Production", production),
        ("After production", after),
    ]
