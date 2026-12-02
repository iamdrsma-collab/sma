# TBU Shorts — YouTube Shorts Production Project

Short-form educational video series for **TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA (TBU-GE USA)**, academic year 2026/2027.

This folder holds the 400-topic content bank, the teaching content written for every topic, the production reference material from the "400 YouTube Shorts Ideas" document, and a script generator that turns any topic into a complete production package.

## What is in this folder

| Path | What it is |
|---|---|
| `content-bank/topics.json` | The source of truth for the 400 topics (4 programmes × 10 sections × 10 topics) with series identities. |
| `content-bank/topics.md` | The same 400 topics in a readable format, grouped by programme and section. |
| `content-bank/topics.csv` | The same 400 topics as a spreadsheet (opens in Excel or Google Sheets). |
| `content-library/*.json` | The teaching content for each topic: hook, situation, lesson points, practical action, demonstration line, closing and keywords. Eight files of 50 entries. |
| `production/video-formula.md` | The five purposes of a Short, the 45–60-second teaching formula and the format specs. |
| `production/production-styles.md` | The six production styles and when to use each. |
| `production/ai-prompts.md` | The ten copy-and-use AI video prompts. |
| `production/production-standards.md` | Safeguarding, ethics and accuracy standards. |
| `production/publishing-strategy.md` | The 12-month publishing strategy and weekly schedule. |
| `production/channels-and-branding.md` | Channel and playlist identities and official branding. |
| `tools/export_topics.py` | Regenerates `topics.md` and `topics.csv` from `topics.json`. |
| `tools/generate_script.py` | Generates a production package for one topic or for all 400. |
| `tools/tbu_shorts/` | The generator's Python package: content library loader, formula and styles, timing and captions, checklist, AI prompts and output. |
| `scripts/` | Generated packages: one Markdown file and one `.srt` per topic, plus `index.md`. Not tracked in Git; regenerate at any time. |

## How to use it

Run the commands from inside this folder. Tested with Python 3.11; no other software is needed.

### Generate a production package

```bash
python3 tools/generate_script.py CAC-011
python3 tools/generate_script.py "secretive" --style simulation --duration 45
python3 tools/generate_script.py MHC-071 --out scripts
python3 tools/generate_script.py --all --out scripts
```

Give a topic ID (`CAC-011`) or words from its title. Without `--out` the package is printed to the screen.

| Option | What it does |
|---|---|
| `--style` | `expert`, `simulation`, `cinematic`, `animation`, `demonstration` or `interview`. The default is the style suggested for the topic's section. |
| `--duration` | `60` (default), `45` or `30` seconds. |
| `--voice` | Presenter voice written into the AI prompt. Default: `Professional lecturer`. |
| `--prompt` | AI prompt number 1–10. The default is the prompt that matches the style. |
| `--format` | `md` (default), `srt` (captions only) or `json`. |
| `--out DIR` | Write files to `DIR`. With `md` this also writes the `.srt` file unless you add `--no-srt`. |
| `--list [PROGRAMME]` | List topics, optionally for one programme (`CAC`, `CP`, `MHC`, `MFT`). |
| `--all --out DIR` | Generate a package for every topic and write `index.md`. |
| `--check` | Validate the content bank and content library and report any problems. |

### What a package contains

1. **Production brief**: programme, section, series, content flags, audience, style, word count and estimated running time.
2. **On-screen requirements** and **notes**, including anything that was left out to fit the duration.
3. **Script**: one row per beat, with estimated time, segment, speaker, spoken words, on-screen text and visual direction.
4. **Timing check** against the formula windows.
5. **Captions** as a table and as an `.srt` file, with speaker labels for the multi-speaker styles.
6. **Production checklist** for before, during and after production.
7. **AI video prompt**, filled in for the topic.
8. **Review and sign-off** block.

Every package is marked as a draft. Topics flagged as clinical, safeguarding, crisis or child content also state that a qualified professional must review the script, and their checklist adds the relevant checks.

### Styles and durations

| Style | Name | AI prompt | Best for |
|---|---|---|---|
| `expert` | Professional expert presentation | 1 | Academic authority |
| `simulation` | Real-life counseling simulation | 2 | Practical learning |
| `cinematic` | Cinematic storytelling | 3 | Audience engagement |
| `animation` | Animated educational explanation | 4 | Complex concepts |
| `demonstration` | Demonstration and practical exercises | 5 | Professional training |
| `interview` | Expert interview and podcast clip | 9 | University branding |

| Duration | Words | Running time (estimate) | What is dropped to fit |
|---|---|---|---|
| 60 s (default) | 105–140 | 45–60 s | Nothing; every topic keeps all its lesson points. |
| 45 s | 94–105 | 40–46 s | Later lesson points, then the demonstration line, then the linking sentences. |
| 30 s | 54–71 | 24–31 s | Later lesson points, then the demonstration line. |

The first lesson point is never dropped, and every package says in its notes what was left out and when a segment runs more than four seconds past its formula window. Speech is estimated at 150 words per minute, so re-sync the captions after recording.

### Change or add topics

Edit `content-bank/topics.json`, then run:

```bash
python3 tools/export_topics.py
```

The script checks that the bank still has 4 programmes × 10 sections × 10 topics and rewrites the Markdown and CSV files. It writes nothing if the check fails.

### Change the teaching content

Each entry in `content-library/*.json` belongs to one topic and must use the topic's exact title.

| Field | Purpose | Limit |
|---|---|---|
| `title` | The topic title, exactly as in the bank. | — |
| `hook` | The opening question or statement. | 10 words |
| `speaker` | Who describes the situation, for example `A parent`. | 5 words |
| `problem` | The situation, in the speaker's words. | 28 words |
| `lesson` | The teaching points, in order. | 54 words in total, at least 2 points |
| `action` | The practical step. | 16 words |
| `line` | An optional demonstration line. | 18 words |
| `closing` | The takeaway. | 9 words |
| `keywords` | On-screen keyword card. | 2–4 words |
| `flags` | Optional extra flags, for example `crisis`. | — |

After editing, run `python3 tools/generate_script.py --check`. It reports missing or unused entries, duplicate titles, placeholders and any field over its limit.

### Plan production

Open `content-bank/topics.csv` in a spreadsheet and add your own tracking columns (style, status, presenter, publish date, link).

## Topic ID scheme

Each topic has a stable ID: programme code + number, for example `CAC-001` to `CAC-100`.

| Code | Programme |
|---|---|
| CAC | Master's in Children and Adolescent Counseling |
| CP | Master's in Counseling Psychology |
| MHC | Master's in Mental Health Counseling |
| MFT | Master's in Marriage and Family Therapy |

## Status

The content bank, content library, production reference material and script generator are in place. A Prompt Builder app and a content calendar were offered and not chosen, so they are not built.

## Open points

- The third-party image links in the source document were left out; the reference files describe the visuals instead.
- The publishing figures need checking before use: 4 programmes × 52 weeks is 208 Shorts a year, but the strategy document states 192, and the Friday–Sunday slots are not counted.
- The generated packages in `scripts/` are working drafts. Scripts on clinical, safeguarding, crisis or child topics must be reviewed by a qualified professional before production.
