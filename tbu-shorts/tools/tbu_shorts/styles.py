"""Script assembly: the teaching formula, the six styles and the beat builders.

Every script follows the five-part formula (hook, problem, lesson,
application, closing). The style decides who speaks each part and what is
shown on screen.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .library import Topic
from .text import count_words, lower_first, split_sentences

INSTITUTION = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA"
CTA_FULL = "For more practical knowledge, follow TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA."
CTA_SHORT = "Follow TBU-GE USA for more practical knowledge."
BRIDGE_TO_LESSON = "Here's what you need to know."
BRIDGE_TO_ACTION = "So what can you do?"
INTERVIEW_TO_LESSON = "What should people understand about this?"
INTERVIEW_TO_ACTION = "So what can people do?"

# Words each style adds around the topic's own content, so that the word
# budget covers what is actually spoken.
STYLE_INTRO_WORDS = {
    "expert": 3,  # "A parent says:"
    "simulation": 0,
    "cinematic": 0,
    "animation": 3,
    "demonstration": 3,
    "interview": 6,  # "Here's what a parent told us:"
}
STYLE_LINE_INTRO_WORDS = {
    "expert": 3,  # "You might say:"
    "simulation": 0,
    "cinematic": 0,
    "animation": 3,  # "You could say:"
    "demonstration": 1,  # "Say:"
    "interview": 2,  # "For example:"
}

SEGMENTS = ("hook", "problem", "lesson", "application", "closing")
SEGMENT_LABELS = {
    "hook": "Hook",
    "problem": "Problem",
    "lesson": "Lesson",
    "application": "Application",
    "closing": "Closing",
}

# The 45-60-second teaching formula. The 60-second windows are the ones in
# the source document; the shorter durations use the same five segments.
FORMULA = {
    60: (
        ("hook", 0, 3),
        ("problem", 4, 15),
        ("lesson", 16, 40),
        ("application", 41, 52),
        ("closing", 53, 60),
    ),
    45: (
        ("hook", 0, 3),
        ("problem", 3, 12),
        ("lesson", 12, 30),
        ("application", 30, 40),
        ("closing", 40, 45),
    ),
    30: (
        ("hook", 0, 3),
        ("problem", 3, 10),
        ("lesson", 10, 22),
        ("application", 22, 27),
        ("closing", 27, 30),
    ),
}

# Word budgets at 150 words per minute, leaving room for pauses and the end
# card. "optional" is the order in which optional content is added when the
# budget allows it.
DURATIONS = {
    60: {
        "words": 140,
        "cta": CTA_FULL,
        "optional": ("lesson", "bridges", "line"),
        "problem": 28,
        "action": 16,
    },
    45: {
        "words": 104,
        "cta": CTA_SHORT,
        "optional": ("lesson", "line", "bridges"),
        "problem": 24,
        "action": 16,
    },
    30: {
        "words": 70,
        "cta": None,
        "optional": ("lesson", "line"),
        "problem": 24,
        "action": 16,
    },
}

STYLES = {
    "expert": {
        "name": "Professional expert presentation",
        "prompt": 1,
        "best_for": "academic authority",
        "multi_speaker": False,
    },
    "simulation": {
        "name": "Real-life counseling simulation",
        "prompt": 2,
        "best_for": "practical learning",
        "multi_speaker": True,
    },
    "cinematic": {
        "name": "Cinematic storytelling",
        "prompt": 3,
        "best_for": "audience engagement",
        "multi_speaker": True,
    },
    "animation": {
        "name": "Animated educational explanation",
        "prompt": 4,
        "best_for": "complex concepts",
        "multi_speaker": False,
    },
    "demonstration": {
        "name": "Demonstration and practical exercises",
        "prompt": 5,
        "best_for": "professional training",
        "multi_speaker": False,
    },
    "interview": {
        "name": "Expert interview and podcast clip",
        "prompt": 9,
        "best_for": "university branding",
        "multi_speaker": True,
    },
}

# Suggested style per programme section; anything not listed uses "expert".
SECTION_STYLE = {
    "CAC": {"D": "demonstration", "I": "cinematic", "J": "interview"},
    "CP": {"D": "simulation", "E": "animation", "I": "cinematic", "J": "interview"},
    "MHC": {"E": "simulation", "I": "cinematic", "J": "interview"},
    "MFT": {"E": "demonstration", "F": "demonstration", "I": "cinematic", "J": "interview"},
}
DEFAULT_STYLE = "expert"

SETTING_RULES = (
    (("counsel", "therap", "session", "client"), "a counseling office"),
    (
        ("school", "classroom", "teacher", "exam", "pupil", "bully", "campus", "university", "lecture"),
        "a school or campus",
    ),
    (("work", "job", "office", "boss", "colleague", "burnout", "career", "professional"), "a workplace"),
    (("hospital", "medical", "nurse", "doctor", "health"), "a healthcare setting"),
    (("marriage", "spouse", "husband", "wife", "partner", "couple", "in-law"), "a couple's home"),
    (
        ("parent", "child", "family", "mother", "father", "sibling", "teen", "adolescent", "home", "bedroom"),
        "a family home",
    ),
)
DEFAULT_SETTING = "an everyday setting"


@dataclass
class Script:
    """The spoken content after it has been fitted to the target duration."""

    hook: str
    problem: str
    lesson: list[str]
    action: str
    line: str | None
    closing: str
    cta: str | None
    bridge_lesson: str | None
    bridge_action: str | None


@dataclass
class Beat:
    """One unit of the script: who speaks, what is said, what is shown."""

    segment: str
    speaker: str
    role: str | None
    text: str
    onscreen: str
    visual: str


def _join(*parts: str | None) -> str:
    return " ".join(part.strip() for part in parts if part and part.strip())


def _trim(text: str, limit: int) -> str:
    """Keep as many leading sentences as fit within the word limit."""
    if count_words(text) <= limit:
        return text
    result = split_sentences(text)[0]
    for sentence in split_sentences(text)[1:]:
        candidate = f"{result} {sentence}"
        if count_words(candidate) > limit:
            break
        result = candidate
    return result


def assemble(
    topic: Topic, duration: int, style_id: str, budget: int | None = None
) -> Script:
    """Fit the topic's content to the word budget for the target duration.

    ``budget`` overrides the default number of words for the duration.
    """
    config = DURATIONS[duration]
    limit = config["words"] if budget is None else budget

    hook = topic.hook
    problem = _trim(topic.problem, config["problem"])
    action = _trim(topic.action, config["action"])
    closing = topic.closing
    cta = config["cta"]

    used = count_words(hook) + count_words(problem) + count_words(action) + count_words(closing)
    used += STYLE_INTRO_WORDS[style_id]
    if cta:
        used += count_words(cta)

    lesson: list[str] = []
    line: str | None = None
    bridges = False

    def add_lesson() -> None:
        nonlocal used
        for point in topic.lesson:
            words = count_words(point)
            if used + words > limit:
                break
            lesson.append(point)
            used += words
        if not lesson:
            # The core teaching point is never dropped, even if it overruns.
            lesson.append(topic.lesson[0])
            used += count_words(topic.lesson[0])

    def add_line() -> None:
        nonlocal used, line
        if not topic.line:
            return
        words = count_words(topic.line) + STYLE_LINE_INTRO_WORDS[style_id]
        if used + words <= limit:
            line = topic.line
            used += words

    def add_bridges() -> None:
        nonlocal used, bridges
        words = count_words(BRIDGE_TO_LESSON) + count_words(BRIDGE_TO_ACTION)
        if used + words <= limit:
            bridges = True
            used += words

    steps = {"lesson": add_lesson, "line": add_line, "bridges": add_bridges}
    for name in config["optional"]:
        steps[name]()

    return Script(
        hook=hook,
        problem=problem,
        lesson=lesson,
        action=action,
        line=line,
        closing=closing,
        cta=cta,
        bridge_lesson=BRIDGE_TO_LESSON if bridges else None,
        bridge_action=BRIDGE_TO_ACTION if bridges else None,
    )


def detect_setting(topic: Topic) -> str:
    """Guess a believable location for the illustrative footage."""
    haystack = " ".join((topic.title, topic.speaker, topic.problem)).lower()
    for words, setting in SETTING_RULES:
        if any(re.search(r"\b" + re.escape(word), haystack) for word in words):
            return setting
    return DEFAULT_SETTING


def suggest_style(topic: Topic) -> str:
    """The style that usually suits this topic's section."""
    return SECTION_STYLE.get(topic.programme_id, {}).get(topic.section_code, DEFAULT_STYLE)


def _problem_label(topic: Topic) -> str:
    if "case" in topic.flags:
        return "FICTIONAL CASE ILLUSTRATION"
    if "programme" in topic.flags:
        return "THE QUESTION"
    return "THE SITUATION"


def _keyword_card(topic: Topic) -> str:
    return " · ".join(topic.keywords)


def _closing_card(topic: Topic, script: Script) -> str:
    parts = [script.closing, INSTITUTION]
    if "crisis" in topic.flags:
        parts.append("[Add local crisis line]")
    return " · ".join(parts)


def _beats_expert(topic: Topic, script: Script, setting: str) -> list[Beat]:
    return [
        Beat(
            "hook",
            "PRESENTER",
            None,
            script.hook,
            script.hook,
            "Presenter to camera, close shot; hook text on screen in the first second.",
        ),
        Beat(
            "problem",
            "PRESENTER",
            None,
            f"{topic.speaker} says: '{script.problem}'",
            _problem_label(topic),
            f"Cut to b-roll: {setting}.",
        ),
        Beat(
            "lesson",
            "PRESENTER",
            None,
            _join(script.bridge_lesson, *script.lesson),
            _keyword_card(topic),
            "Presenter to camera; one keyword card per point.",
        ),
        Beat(
            "application",
            "PRESENTER",
            None,
            _join(
                script.bridge_action,
                script.action,
                f"You might say: '{script.line}'" if script.line else None,
            ),
            "TRY THIS",
            "Presenter demonstrates the step; on-screen checklist.",
        ),
        Beat(
            "closing",
            "PRESENTER",
            None,
            _join(script.closing, script.cta),
            _closing_card(topic, script),
            "Presenter to camera, then the TBU-GE USA end card.",
        ),
    ]


def _beats_simulation(topic: Topic, script: Script, setting: str) -> list[Beat]:
    beats = [
        Beat(
            "hook",
            "NARRATOR",
            None,
            script.hook,
            script.hook,
            "Establishing shot of a counseling office; title card.",
        ),
        Beat(
            "problem",
            "CLIENT",
            lower_first(topic.speaker),
            script.problem,
            _problem_label(topic),
            "Client speaks to the counselor; natural and unhurried, without dramatisation.",
        ),
    ]
    if script.line:
        beats.append(
            Beat(
                "lesson",
                "COUNSELOR",
                None,
                script.line,
                "THE RESPONSE",
                "Counselor listens, then responds with empathy and an open question.",
            )
        )
    beats.append(
        Beat(
            "lesson",
            "NARRATOR",
            None,
            _join(script.bridge_lesson, *script.lesson),
            _keyword_card(topic),
            "Narrator voice-over; one keyword card per point.",
        )
    )
    beats.append(
        Beat(
            "application",
            "NARRATOR",
            None,
            _join(script.bridge_action, script.action),
            "TRY THIS",
            "Narrator voice-over; the counselor demonstrates the step.",
        )
    )
    beats.append(
        Beat(
            "closing",
            "NARRATOR",
            None,
            _join(script.closing, script.cta),
            _closing_card(topic, script),
            "End card with the TBU-GE USA branding.",
        )
    )
    return beats


def _beats_cinematic(topic: Topic, script: Script, setting: str) -> list[Beat]:
    beats = [
        Beat(
            "hook",
            "NARRATOR",
            None,
            script.hook,
            script.hook,
            f"Opening shot in {setting}; slow push-in; natural light.",
        ),
        Beat(
            "problem",
            "CHARACTER",
            lower_first(topic.speaker),
            script.problem,
            _problem_label(topic),
            "The character in the situation; expressive but understated.",
        ),
        Beat(
            "lesson",
            "NARRATOR",
            None,
            _join(script.bridge_lesson, *script.lesson),
            _keyword_card(topic),
            "Voice-over over the character's reaction; keyword text.",
        ),
        Beat(
            "application",
            "NARRATOR",
            None,
            _join(script.bridge_action, script.action),
            "TRY THIS",
            "Voice-over; the scene shifts toward a constructive response.",
        ),
    ]
    if script.line:
        beats.append(
            Beat(
                "application",
                "SUPPORTING CHARACTER",
                "helper",
                script.line,
                "THE RESPONSE",
                "A supporting character models the response.",
            )
        )
    beats.append(
        Beat(
            "closing",
            "NARRATOR",
            None,
            _join(script.closing, script.cta),
            _closing_card(topic, script),
            "Final shot, then the TBU-GE USA end card.",
        )
    )
    return beats


def _beats_animation(topic: Topic, script: Script, setting: str) -> list[Beat]:
    return [
        Beat(
            "hook",
            "NARRATOR",
            None,
            script.hook,
            script.hook,
            "Animated title card; a character appears with the question.",
        ),
        Beat(
            "problem",
            "NARRATOR",
            None,
            f"{topic.speaker} says: '{script.problem}'",
            _problem_label(topic),
            f"Simple animated scene: {setting}.",
        ),
        Beat(
            "lesson",
            "NARRATOR",
            None,
            _join(script.bridge_lesson, *script.lesson),
            _keyword_card(topic),
            "Keywords and a simple diagram build one point at a time.",
        ),
        Beat(
            "application",
            "NARRATOR",
            None,
            _join(
                script.bridge_action,
                script.action,
                f"You could say: '{script.line}'" if script.line else None,
            ),
            "TRY THIS",
            "A speech bubble shows the suggested line.",
        ),
        Beat(
            "closing",
            "NARRATOR",
            None,
            _join(script.closing, script.cta),
            _closing_card(topic, script),
            "End card with the TBU-GE USA branding.",
        ),
    ]


def _beats_demonstration(topic: Topic, script: Script, setting: str) -> list[Beat]:
    return [
        Beat(
            "hook",
            "PRESENTER",
            None,
            script.hook,
            script.hook,
            "Presenter in a teaching room, close shot.",
        ),
        Beat(
            "problem",
            "PRESENTER",
            None,
            f"{topic.speaker} says: '{script.problem}'",
            _problem_label(topic),
            f"Cut to illustrative footage: {setting}.",
        ),
        Beat(
            "lesson",
            "PRESENTER",
            None,
            _join(script.bridge_lesson, *script.lesson),
            _keyword_card(topic),
            "Presenter names the technique and its purpose; step cards.",
        ),
        Beat(
            "application",
            "PRESENTER",
            None,
            _join(
                script.bridge_action,
                script.action,
                f"Say: '{script.line}'" if script.line else None,
            ),
            "TRY THIS · STEP BY STEP",
            "Close-up demonstration of each step.",
        ),
        Beat(
            "closing",
            "PRESENTER",
            None,
            _join(script.closing, script.cta),
            _closing_card(topic, script),
            "Presenter to camera, then the TBU-GE USA end card.",
        ),
    ]


def _beats_interview(topic: Topic, script: Script, setting: str) -> list[Beat]:
    beats = [
        Beat(
            "hook",
            "INTERVIEWER",
            None,
            script.hook,
            script.hook,
            "Interviewer to camera in a university studio.",
        ),
        Beat(
            "problem",
            "INTERVIEWER",
            None,
            f"Here's what {lower_first(topic.speaker)} told us: '{script.problem}'",
            _problem_label(topic),
            f"Cut to illustrative footage: {setting}.",
        ),
    ]
    if script.bridge_lesson:
        beats.append(
            Beat(
                "lesson",
                "INTERVIEWER",
                None,
                INTERVIEW_TO_LESSON,
                "",
                "Interviewer turns to the expert.",
            )
        )
    beats.append(
        Beat(
            "lesson",
            "EXPERT",
            None,
            _join(*script.lesson),
            _keyword_card(topic),
            "Expert answers; one keyword card per point.",
        )
    )
    if script.bridge_action:
        beats.append(
            Beat(
                "application",
                "INTERVIEWER",
                None,
                INTERVIEW_TO_ACTION,
                "",
                "Interviewer asks the practical question.",
            )
        )
    beats.append(
        Beat(
            "application",
            "EXPERT",
            None,
            _join(
                script.action,
                f"For example: '{script.line}'" if script.line else None,
            ),
            "TRY THIS",
            "Expert gives a concrete step.",
        )
    )
    beats.append(
        Beat(
            "closing",
            "EXPERT",
            None,
            script.closing,
            _closing_card(topic, script),
            "Expert delivers the takeaway.",
        )
    )
    if script.cta:
        beats.append(
            Beat(
                "closing",
                "NARRATOR",
                None,
                script.cta,
                INSTITUTION,
                "End card with the TBU-GE USA branding.",
            )
        )
    return beats


_BUILDERS = {
    "expert": _beats_expert,
    "simulation": _beats_simulation,
    "cinematic": _beats_cinematic,
    "animation": _beats_animation,
    "demonstration": _beats_demonstration,
    "interview": _beats_interview,
}


def build_beats(topic: Topic, script: Script, style_id: str) -> list[Beat]:
    """Turn the assembled script into beats for the chosen style."""
    return _BUILDERS[style_id](topic, script, detect_setting(topic))
