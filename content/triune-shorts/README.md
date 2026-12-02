# TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)
## 100 YouTube Shorts Playbook · 4 Master's Programs

A production-ready content pack: **100 Short concepts (25 per program)**, each with a
**scene-visual prompt** you can paste into an AI video generator (Veo 3, Sora, Runway,
Kling, Pika, Hailuo) or hand to a videographer, plus a **word-for-word voiceover script**
timed for a 40–55 second Short.

| File | Program | Shorts |
|---|---|---|
| [`01-children-adolescent.md`](01-children-adolescent.md) | M.A. — Children & Adolescent Psychology / Counseling | 01–25 |
| [`02-counseling-psychology.md`](02-counseling-psychology.md) | M.A. — Counseling Psychology | 26–50 |
| [`03-mental-health-counseling.md`](03-mental-health-counseling.md) | M.A. — Mental Health Counseling | 51–75 |
| [`04-marriage-family-therapy.md`](04-marriage-family-therapy.md) | M.A. — Marriage & Family Therapy | 76–100 |
| [`ALL-100-SHORTS.md`](ALL-100-SHORTS.md) | Every Short in one scrollable document (for sharing / review) | 01–100 |
| [`production-tracker.csv`](production-tracker.csv) | Flat tracker for your content calendar | 100 rows |
| [`sample-01/`](sample-01/) | **Built:** #01 — Children & Adolescent — 46.1 s MP4 | 1 of 100 |
| [`shorts/04/`](shorts/04/) | **Built:** #04 — Children & Adolescent — 42.6 s MP4 | 1 of 100 |
| [`shorts/53/`](shorts/53/) | **Built:** #53 — Mental Health Counseling — 45.1 s MP4 | 1 of 100 |
| [`shorts/93/`](shorts/93/) | **Built:** #93 — Marriage & Family Therapy — 45.4 s MP4 | 1 of 100 |
| [`shorts/33/`](shorts/33/) | **Built:** #33 — Counseling Psychology — 43.8 s MP4 | 1 of 100 |
| [`shorts/80/`](shorts/80/) | **Built:** #80 — Marriage & Family Therapy — 56.9 s MP4 — **outlier, see note** | 1 of 100 |
| [`shorts/12/`](shorts/12/) | **Built:** #12 — Children & Adolescent — 46.8 s · `CRISIS` badge | 1 of 100 |
| [`shorts/13/`](shorts/13/) | **Built:** #13 — Children & Adolescent — 48.4 s · `CRISIS` badge | 1 of 100 |
| [`shorts/29/`](shorts/29/) | **Built:** #29 — Counseling Psychology — 39.2 s MP4 | 1 of 100 |
| [`shorts/82/`](shorts/82/) | **Built:** #82 — Marriage & Family Therapy — 55.0 s MP4 | 1 of 100 |
| [`shorts/27/`](shorts/27/) | **Built:** #27 — Counseling Psychology — 46.9 s MP4 | 1 of 100 |
| [`shorts/51/`](shorts/51/) | **Built:** #51 — Mental Health Counseling — 53.7 s MP4 | 1 of 100 |
| [`shorts/79/`](shorts/79/) | **Built:** #79 — Marriage & Family Therapy — 54.7 s MP4 | 1 of 100 |
| [`shorts/02/`](shorts/02/) | **Built:** #02 — Children & Adolescent — 46.1 s MP4 | 1 of 100 |
| [`shorts/54/`](shorts/54/) | **Built:** #54 — Mental Health Counseling — 54.5 s MP4 | 1 of 100 |
| [`tools/short_builder.py`](tools/short_builder.py) | Reusable renderer + 9:16 guard; configs in `configs/` | 4 configs |

---

> **SPEC LOCK — 9:16.** Every Short in this pack is vertical: **1080 × 1920, 30 fps, 38–55 s.**
> All visual prompts are written for a 9:16 frame, all burned text sits inside the Shorts safe
> zones (≥220 px from top, ≥320 px from bottom), and `tools/short_builder.py` hard-fails if a
> render comes out at any other resolution.

## 1. Why this content mix works for enrollment

Shorts for a graduate counseling school have to do three jobs at once: **teach something
real** (credibility), **show the kind of mind the program builds** (differentiation), and
**make the next step obvious** (conversion). Every concept below is built on that 3-part
frame:

1. **HOOK (0–2s)** — a myth, a mistake, a number, or a question a viewer already feels.
2. **TEACH (3–38s)** — one usable idea with a clinical name attached. Naming the concept
   (*co-regulation*, *circular causality*, *the four horsemen*) is what signals "graduate
   faculty wrote this."
3. **BRIDGE (39–52s)** — "This is the work we train people to do" + one soft CTA.

**Balance across the 100:** 40% practitioner micro-skills (shareable, saves), 25% myth-busting
(comments), 20% case vignettes / "a day in the life" (watch-through), 15% faith-integrated
formation and calling (brand voice — and the reason a *biblical* university exists).

**Cadence:** 5 Shorts per week → 20 weeks of runway for 100 pieces. Rotate programs weekly
so the algorithm learns four distinct but related audiences, and each program gets a
"theme week" once a month (e.g., all 5 that week from Marriage & Family Therapy).

---

## 2. Universal production spec

| Item | Spec |
|---|---|
| Aspect / resolution | 9:16 · 1080 × 1920 |
| Length | 38–55 s (sweet spot 45 s) |
| Frame rate | 24 or 30 fps, consistent per series |
| Voiceover pace | 145–165 wpm; scripts below run 95–125 words |
| Captions | Burned-in, 2 lines max, mid-lower third, never over the mouth |
| Safe zones | Keep text ≥ 220 px from top, ≥ 320 px from bottom (UI overlays) |
| Music | Soft piano / lo-fi / ambient pad at −22 LUFS under VO; duck to −28 LUFS |
| Color | Brand-warm neutrals (sand, clay, deep navy) — avoid clinical blue-white |
| Loudness | VO −16 LUFS integrated, true peak −1.5 dBTP |

**Series signatures (do these in every Short — they become the brand):**
- **Cold open, zero intro.** Never "Hi, I'm…". Hook lands at frame 0.
- **One name card at ~35 s:** lower-third `TRIUNE BIBLICAL UNIVERSITY · GLOBAL EXTENSION (USA)`.
- **End card, last 3 s:** wordmark on deep navy + `Apply or request information → tbuglobalextensionusa.com`.
- **Same 3-note audio sting** on the CTA so returning viewers recognise you before they look.

---

## 3. The master prompt (paste this, then swap the bracketed block)

Use this as a system/style prompt so all 100 pieces feel like one channel:

```
You are generating a 9:16 vertical video for a graduate school of counseling.
STYLE: warm documentary realism, shallow depth of field, 35mm lens look, natural window
light, muted earth palette (sand, clay, sage, deep navy), soft film grain, no on-screen text,
no logos, no garbled lettering, no exaggerated expressions.
CAMERA: slow, deliberate moves only — 5% push-in, gentle handheld drift, or a single rack
focus. Never whip-pans or zoom snaps.
CASTING: diverse, ordinary, believable people; real bodies and real rooms (lived-in homes,
community clinics, church halls, campus seminar rooms). Age-appropriate casting.
EMOTION: restrained and dignified. Distress is implied, never performed. No crying close-ups.
PACING: 3–5 shots for a 45-second piece, each 6–12 seconds, cut on the voiceover beat.
SAFETY: no identifiable patient, no medical setting that implies treatment of a real person,
no minors shown in distress without a guardian-present frame, no clinical instruments on screen.
OUTPUT: one continuous shot list, numbered, with duration, subject, action, camera, and light.
```

Then append this per-Short block:

```
SHOT LIST REQUEST
Concept: [paste the Short's HOOK + TEACH line]
Visual prompt: [paste the "Visual" line from the playbook]
Voiceover length: [N] seconds — hold each shot long enough to cover its sentence.
Deliver: shot list + 3 alternate b-roll ideas + a suggested music mood.
```

### Voice generation settings

- **Voice:** warm, mid-register, conversational — a professor talking to one student, not
  an announcer. 0.95× speed, 3–5% pitch variance, breath pauses at em dashes.
- **ElevenLabs / similar:** stability 45–55, similarity 60, style 15–25, speaker boost on.
- **Read the scripts aloud once before rendering.** Every em dash (—) is a beat; every
  period is a full stop. The scripts are written for breath, not for grammar.

---

## 4. Compliance guardrails (non-negotiable for a counseling program)

1. **Never diagnose on camera.** Say "a clinician would assess for…" — never "this child has…".
2. **Every crisis-adjacent Short carries the same 4 seconds of text:** `If you or someone you
   love is in crisis, call or text 988 (US) or your local emergency number.` Shorts 12, 13,
   20, 55, 56, 57, 58, 62, 63, 81 and 96 are flagged `CRISIS` in the tracker.
3. **Educational, not clinical advice.** Pin this comment on every upload: *"This is education,
   not therapy or supervision. For personal care, contact a licensed professional."*
4. **No client stories.** Vignettes are composites, and the VO must say "a composite
   example" or "in a case like this" — never "one of my clients."
5. **Faith language is invitational.** Formation, calling, and imago Dei are on-brand; never
   imply that faith replaces treatment, medication, or professional care.
6. **Accreditation and licensure claims:** say "prepares you toward licensure requirements in
   your state" — never "guarantees licensure." Confirm current program status with the
   Registrar before any Short states a specific credit count or accreditation body.

---

## 5. Publishing template

**Title formula:** `[Counter-intuitive claim] | [Program]`
e.g. `Your teen isn't lazy — their brain is under construction | M.A. Children & Adolescent`

**Description (first 2 lines matter most):**
```
[Bolded restatement of the hook.]
[One sentence naming the clinical concept.]

TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA) trains counselors and therapists to
integrate clinical excellence with biblical formation. Master's programs: Children &
Adolescent · Counseling Psychology · Mental Health Counseling · Marriage & Family Therapy.
→ Apply or request information: [link]

Education, not therapy. If you are in crisis, call or text 988 (US).
```

**Hashtags:** 3–5 only, mixing one broad + one niche + one brand:
`#counseling #childdevelopment #triunebiblicaluniversity`

**Pinned comment:** the disclaimer above + the question that seeds the comment section
(each Short below supplies its own).

---

## 6. First 10 to produce (fastest proof of concept)

Shorts **02, 04, 12, 27, 29, 33, 51, 54, 79, 82** — highest hook strength, lowest production
cost (single subject, one room, no child actors), and they cover all four programs so you can
test which audience responds before committing budget.

---

## Rebuilding a sample

The renderer needs three Python packages; the ffmpeg binary ships inside `imageio-ffmpeg`.
In a fresh sandbox or CI job the virtualenv must be recreated before rendering — it is
gitignored and does not survive between sessions:

```bash
python3 -m venv .venv && .venv/bin/pip install -r content/triune-shorts/requirements.txt
cd content/triune-shorts
/home/user/sma/.venv/bin/python tools/short_builder.py configs/53.json
```

Each render prints `9:16 guard OK -> 1080x1920` per segment and refuses to finish at any
other resolution.
