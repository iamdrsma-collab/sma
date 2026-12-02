#!/usr/bin/env python3
"""Generate a complete production package for a TBU Shorts topic.

Examples:
    python3 tools/generate_script.py CAC-011
    python3 tools/generate_script.py "secretive" --style simulation --duration 45
    python3 tools/generate_script.py CAC-011 --format srt
    python3 tools/generate_script.py CAC-011 --out scripts
    python3 tools/generate_script.py --all --out scripts
    python3 tools/generate_script.py --list
    python3 tools/generate_script.py --check
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tbu_shorts import generator, library, render, styles  # noqa: E402
from tbu_shorts.text import count_words  # noqa: E402

STYLE_IDS = list(styles.STYLES)
DURATIONS = list(styles.DURATIONS)
PROGRAMME_IDS = ("CAC", "CP", "MHC", "MFT")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a script package for a TBU Shorts topic.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "styles:   " + ", ".join(STYLE_IDS) + "\n"
            "durations: " + ", ".join(str(d) for d in DURATIONS) + " seconds"
        ),
    )
    parser.add_argument(
        "topic",
        nargs="?",
        help="Topic ID (for example CAC-011) or words from the title.",
    )
    parser.add_argument(
        "--style",
        choices=STYLE_IDS,
        help="Production style (default: the style suggested for the topic's section).",
    )
    parser.add_argument(
        "--duration",
        type=int,
        choices=DURATIONS,
        default=60,
        help="Target duration in seconds (default: 60).",
    )
    parser.add_argument(
        "--voice",
        default=generator.DEFAULT_VOICE,
        help="Presenter voice (default: %(default)s).",
    )
    parser.add_argument(
        "--prompt",
        type=int,
        choices=range(1, 11),
        help="AI prompt number 1-10 (default: the prompt for the style).",
    )
    parser.add_argument(
        "--format",
        choices=("md", "srt", "json"),
        default="md",
        help="Output format (default: md).",
    )
    parser.add_argument(
        "--out",
        help="Directory to write files to. Prints to stdout if omitted.",
    )
    parser.add_argument(
        "--no-srt",
        action="store_true",
        help="With --out and --format md, do not write the .srt file.",
    )
    parser.add_argument(
        "--list",
        nargs="?",
        const="all",
        metavar="PROGRAMME",
        help="List topics, optionally for one programme (CAC, CP, MHC, MFT).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Generate a package for every topic. Requires --out.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the content library and exit.",
    )
    return parser.parse_args(argv)


def cmd_list(topics, programme):
    wanted = programme.upper()
    if wanted != "ALL" and wanted not in PROGRAMME_IDS:
        print(
            f"error: unknown programme '{programme}'. Use one of: {', '.join(PROGRAMME_IDS)}.",
            file=sys.stderr,
        )
        return 2

    current = None
    for topic in topics:
        if wanted != "ALL" and topic.programme_id != wanted:
            continue
        if topic.programme != current:
            current = topic.programme
            print(f"\n{current}")
            print("-" * len(current))
        print(f"{topic.topic_id}  {topic.title}")
    print()
    return 0


def cmd_check(topics):
    problems = library.validate(topics)
    problems.extend(f"unused library entry: {entry}" for entry in library.unused_entries(topics))
    problems.extend(f"duplicate title in bank: {title}" for title in library.duplicate_titles())
    print(f"Topics in bank: {len(library.load_topic_rows())}")
    print(f"Library entries: {len(library.load_library())}")

    if problems:
        print(f"Problems: {len(problems)}")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    averages = []
    for field in ("hook", "problem", "lesson", "action", "line", "closing"):
        values = []
        for topic in topics:
            value = getattr(topic, field)
            if not value:
                continue
            text = " ".join(value) if isinstance(value, tuple) else value
            values.append(count_words(text))
        if values:
            averages.append(f"{field} {sum(values) / len(values):.0f}")

    flag_counts = Counter(flag for topic in topics for flag in topic.flags)
    print("Problems: 0")
    print("Average words: " + ", ".join(averages))
    print(f"Topics with a demonstration line: {sum(1 for t in topics if t.line)}")
    print("Flags: " + ", ".join(f"{flag} {count}" for flag, count in sorted(flag_counts.items())))
    print("OK")
    return 0


def write_package(package, args):
    topic_id = package.topic.topic_id
    if args.format == "md":
        text, suffix = render.render_markdown(package), ".md"
    elif args.format == "srt":
        text, suffix = render.render_srt(package), ".srt"
    else:
        text, suffix = render.render_json(package), ".json"

    if not args.out:
        sys.stdout.write(text)
        return

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    main_path = out / f"{topic_id}{suffix}"
    main_path.write_text(text, encoding="utf-8")
    paths = [main_path]

    if args.format == "md" and not args.no_srt:
        srt_path = out / f"{topic_id}.srt"
        srt_path.write_text(render.render_srt(package), encoding="utf-8")
        paths.append(srt_path)

    for path in paths:
        print(path)


def build_index(packages):
    lines = [
        "# Generated script packages",
        "",
        f"{len(packages)} topics. Each file holds the script, captions, checklist, "
        "AI prompt and sign-off.",
        "",
        "Regenerate with: `python3 tools/generate_script.py --all --out scripts`",
        "",
    ]

    current = None
    for package in packages:
        topic = package.topic
        if topic.programme != current:
            if current is not None:
                lines.append("")
            current = topic.programme
            lines.extend(
                [
                    f"## {current}",
                    "",
                    "| ID | Topic | Style | Words | Est. time |",
                    "|---|---|---|---|---|",
                ]
            )
        lines.append(
            f"| [{topic.topic_id}]({topic.topic_id}.md) | {topic.title} | "
            f"{package.style_name} | {package.word_count} | "
            f"{package.estimated_seconds:.0f} s |"
        )

    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    args = parse_args(argv)

    try:
        topics = library.load_all()
    except (OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.check:
        return cmd_check(topics)
    if args.list:
        return cmd_list(topics, args.list)

    if args.all:
        if not args.out:
            print("error: --all requires --out", file=sys.stderr)
            return 2
        packages = [
            generator.build_package(topic, args.style, args.duration, args.voice, args.prompt)
            for topic in topics
        ]
        for package in packages:
            write_package(package, args)
        if args.format == "md":
            index_path = Path(args.out) / "index.md"
            index_path.write_text(build_index(packages), encoding="utf-8")
            print(index_path)
        return 0

    if not args.topic:
        print(
            "error: give a topic ID or words from a title, or use --list, --all or --check",
            file=sys.stderr,
        )
        return 2

    matches = library.find_topics(topics, args.topic)
    if not matches:
        print(
            f"error: no topic matches '{args.topic}'. Use --list to see all topics.",
            file=sys.stderr,
        )
        return 1
    if len(matches) > 1:
        print(f"error: '{args.topic}' matches {len(matches)} topics:", file=sys.stderr)
        for topic in matches[:15]:
            print(f"  {topic.topic_id}  {topic.title}", file=sys.stderr)
        if len(matches) > 15:
            print(f"  ... and {len(matches) - 15} more", file=sys.stderr)
        return 2

    package = generator.build_package(matches[0], args.style, args.duration, args.voice, args.prompt)
    write_package(package, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
