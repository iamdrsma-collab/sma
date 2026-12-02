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

---

# 25 SHORTS · M.A. IN CHILDREN & ADOLESCENT PSYCHOLOGY / COUNSELING
### TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)

> **SPEC LOCK — 9:16.** Every Short in this program is vertical: **1080 × 1920, 30 fps, 38–55 s.** Visual prompts are written for a 9:16 frame, and `tools/short_builder.py` refuses to render anything that isn't 1080×1920.

Shorts 01–25 · rotate one program per week · full spec and master prompt in [`README.md`](README.md)

---

### 01 · The First 1,000 Days Are Not a Countdown
**Hook:** "You have more influence in the first five years than you think — and less time than you think."
**Visual:** Slow push-in on a toddler's hand gripping an adult finger across a kitchen table; morning window light; then cut to the same pair, years later, on a porch swing, same framing.
**VO:** "Neuroscience calls it 'serve and return.' A baby babbles, you answer. A baby points, you look. Every time an adult responds to a child's bid for attention, connections in the brain get stronger. Not flashcards. Not apps. Attention. You don't need to be a perfect parent — research on 'good enough' caregiving is clear. You need to be a responsive one, most of the time. That's the skill our students learn to teach families: small, repeated, ordinary moments. That's where a person is built."
**Caption:** `#childdevelopment #parenting #triunebiblicaluniversity` · **Pinned Q:** "What's one small ritual your family still repeats?"

### 02 · Shy or Anxious? Three Tell-That-Apart Signs
**Hook:** "There's a difference between shy and anxious. Most adults miss it."
**Visual:** Child at the edge of a birthday party, half in shadow; rack focus from the crowded room to the child's hands; no crying, expression held and quiet.
**VO:** "Shyness is temperament. Anxiety is distress that costs a child something. Three markers. One: avoidance that grows — the child isn't just quiet, they're arranging life to escape. Two: physical symptoms — stomach aches on Sunday night, headaches before school. Three: the aftermath — a meltdown after the event, not during it. Shy children warm up. Anxious children pay a price. If you're seeing all three for more than a few weeks, that's a conversation worth having with a professional. Naming it early is not overreacting."
**Caption:** `#childanxiety #parenting #triunebiblicaluniversity` · **Pinned Q:** "Which of the three did you recognise?"

### 03 · Play Therapy Is Not Just Playing
**Hook:** "Play therapy looks like play. It isn't."
**Visual:** A small room, low shelf of toys, sand tray; child's back to camera; therapist seated at the child's level, hands still, notebook out of sight.
**VO:** "Children don't have the vocabulary adults do, so they use the language they have: play. In a play therapy room, the toys are chosen on purpose — sand, puppets, dollhouse families, art. The therapist tracks the child's themes and reflects feeling back in real time: 'You're letting the dog be alone.' That's not a game. That's assessment and intervention at once. It takes training to read — and to stay quiet while a child works. Our students spend semesters learning that discipline. It's one of the most powerful tools in child counseling, and one of the easiest to do badly."
**Caption:** `#playtherapy #childcounseling #triunebiblicaluniversity` · **Pinned Q:** "Did you know play therapy is a trained modality?"

### 04 · The Teenage Brain Is Under Construction
**Hook:** "Your teen isn't reckless. Their brain is literally unfinished."
**Visual:** Time-lapse of a bridge being built at dusk, then match-cut to a teenager in a car at night, streetlights sweeping across the windscreen.
**VO:** "The prefrontal cortex — the part that weighs consequences — is the last region to fully mature. It's still developing into the mid-twenties. Meanwhile the limbic system, which drives reward and thrill, is running at full power. So you have a race car with the brakes still being installed. That's not an excuse; it's a design specification. It tells you why lectures fail and why structure works: sleep, supervision, and a relationship the teen doesn't want to lose. Our students study adolescent development not as a list of problems, but as a map of what a young person actually needs."
**Caption:** `#adolescentdevelopment #teenbrain #triunebiblicaluniversity` · **Pinned Q:** "What would you have wanted adults to know at 15?"

### 05 · How to Tell a Child About Divorce
**Hook:** "There's a right way to tell a child you're divorcing. Most parents do the opposite."
**Visual:** Two adults seated side by side on a sofa, child's empty chair opposite; camera low and steady; warm lamp light; no arguing.
**VO:** "Three rules. One: tell them together, in one conversation, in a place they feel safe. Two: say the decision is final before you explain anything else — ambiguity is what children can't tolerate. Three: repeat the sentence they most need to hear: 'This is between us. It is not your fault, and nothing is required of you.' Then let them ask the same question eleven times. That's normal. What predicts a child's outcome isn't the divorce itself — it's the level of conflict they're exposed to before and after. A skilled family therapist works on that, not on the paperwork."
**Caption:** `#divorce #coparenting #triunebiblicaluniversity` · **Pinned Q:** "What helped — or hurt — when you were told?"

### 06 · ADHD or Just Boyhood?
**Hook:** "Every lively child is not ADHD. But ADHD is not a discipline problem either."
**Visual:** Classroom, boy standing at his desk mid-task, teacher's shadow entering frame; then a quiet girl staring out of a window, unnoticed.
**VO:** "ADHD isn't about energy. It's about regulation — attention that won't stay where the child aims it, and impulses that arrive before thought. The diagnostic line isn't 'does the child move?' It's impairment: across more than one setting, for more than six months, at a level that costs them learning or friendship. And here's what gets missed — the quiet, inattentive girl who never disrupts a class and is called 'a pleasure to have.' She isn't diagnosed until she's struggling in her twenties. Proper assessment looks past the loudest child in the room. That's a trained eye, and it's a skill we teach."
**Caption:** `#adhd #childassessment #triunebiblicaluniversity` · **Pinned Q:** "Were you the loud kid or the quiet one?"

### 07 · Screen Rules That Survive Contact With Reality
**Hook:** "Your screen-time rule is failing for one reason: it's a rule, not a structure."
**Visual:** Tablet face-down on a table, a timer, then a family handing devices into a basket at the door; evening light, no faces in focus.
**VO:** "Rules require enforcement. Structures don't. Four that work: devices live in a shared room overnight — the single highest-impact change. Screens don't come to the table. The first thirty minutes after school are connection, not screens — that's when a child most needs to download their day. And agree on the plan together, when nobody is mid-conflict. Then the rule holds itself, because it's the house, not the parent, saying no. Our family counseling students learn to design these with families rather than hand them down, because a plan a family helps build is a plan they'll actually keep."
**Caption:** `#screentime #parenting #triunebiblicaluniversity` · **Pinned Q:** "Which of the four would your house resist most?"

### 08 · Three Signs a Child Is Being Bullied
**Hook:** "Bullied children rarely say 'I'm being bullied.' They show you these three things."
**Visual:** Backpack on a hallway floor, a phone face-down vibrating, a child's silhouette in a doorway at night; unresolved, atmospheric.
**VO:** "One: the pattern of avoidance — sudden reluctance about a specific bus, route, or lunch period, not school in general. Two: possessions or money going missing, or unexplained injuries they can't account for. Three: the shift in self-talk — 'I'm annoying,' 'nobody likes me,' said casually. And the one adults most often misread: a child who stops telling you things. Shame silences. Your response matters more than your questions — stay calm, don't promise to fix it before they finish, and don't take over. The first job is to make telling you safe. The second is to act. Those are two different conversations."
**Caption:** `#bullying #childmentalhealth #triunebiblicaluniversity` · **Pinned Q:** "What would have made you feel safe enough to tell?"

### 09 · Children Grieve in Shifts
**Hook:** "A grieving child will play at the funeral. That doesn't mean they're fine — or that they're not."
**Visual:** Child drawing at a table with balloons nearby; a chair with a folded blanket; garden light; empty seat kept in frame.
**VO:** "Children grieve in doses. They can be sobbing at nine and building Lego at ten. Adults panic at that, and correct it — 'don't you care?' They care enormously. Their nervous system simply can't hold it continuously yet. So they oscillate. What helps: short, honest, repeated conversations. Use the real words — 'died,' not 'went to sleep.' Answer the same question as many times as it's asked. Keep routines. And let them see you grieve, with a ceiling on it — children read silence as something forbidden. Grief is not a stage to graduate from. It's a relationship that has to be rebuilt."
**Caption:** `#childgrief #griefsupport #triunebiblicaluniversity` · **Pinned Q:** "What do you wish someone had said to you as a child?"

### 10 · Tantrums: Connect Before You Correct
**Hook:** "A tantrum isn't manipulation. It's a nervous system with no exit."
**Visual:** Small child on a supermarket floor, parent crouching to eye level, wide aisles, fluorescent-to-warm grade shift.
**VO:** "In a tantrum, the thinking brain is offline. Reasoning with a child mid-meltdown is like giving directions to someone underwater. So the sequence matters. First: regulate yourself — your calm is the intervention, and it's called co-regulation. Lower your voice, get low, say less. Second: name it — 'you wanted it and I said no, and that's awful.' Naming isn't agreeing. Third: only after the storm, teach. That's when the story gets told and the repair happens. Correction without connection produces compliance with a cost. Connection before correction is the whole method — and it takes more skill than it sounds."
**Caption:** `#tantrums #coregulation #triunebiblicaluniversity` · **Pinned Q:** "What actually calms your child fastest?"

### 11 · School Refusal Is a Message, Not a Mood
**Hook:** "When a child refuses school, the refusal is the symptom. Find the sentence underneath."
**Visual:** Child sitting on the floor by a front door, shoes still by the mat; school bus passing outside the window, unfocused.
**VO:** "School refusal is rarely about laziness, and rarely about the school building itself. Underneath it usually sits one of four things: anxiety about separating from a parent, a social threat — bullying, exclusion, a humiliating moment, a learning difficulty that makes each day feel like exposure, or something that happened at home that the child won't leave. Notice it's usually the body that refuses first — nausea, headaches, all real. The clinical task is to ask what the absence protects the child from. Answer that, and you can build a graded return. Push without the answer, and you deepen the fear. That's the assessment we train for."
**Caption:** `#schoolrefusal #childanxiety #triunebiblicaluniversity` · **Pinned Q:** "Did you ever dread a specific classroom?"

### 12 · Trauma-Informed in 45 Seconds (CRISIS)
**Hook:** "Four words change how you treat a traumatised child."
**Visual:** Quiet school corridor, a chair placed slightly outside a doorway, soft daylight, one adult kneeling, hands visible and open.
**VO:** "Safety. Choice. Trust. Collaboration. A traumatised child's nervous system is asking one question continuously: am I safe right now? So you answer it with the environment before you answer it with words. Sit at their level. Keep your hands visible. Offer two options instead of one instruction — control is medicine for someone who lost it. Announce changes before they happen. Never use surprise as a motivator, and never touch without asking. None of this is soft. It's the difference between a child who can learn and one who is scanning the room. Our students learn to build these environments in schools, churches, and clinics."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#traumainformed #childwelfare #triunebiblicaluniversity` · **Pinned Q:** "Which of the four do adults most often skip?"

### 13 · The Self-Harm Signs Adults Talk Past (CRISIS)
**Hook:** "Self-harm often starts with a question a child is too ashamed to ask out loud."
**Visual:** Bathroom door slightly ajar with light on; a long-sleeved shirt folded on a bed in summer heat; nothing graphic, nothing shown.
**VO:** "Warning signs, stated plainly, without detail: long sleeves or wristbands in hot weather, unexplained cuts or burns, frequent 'accidents,' a sudden need for privacy that wasn't there before, and written or posted content about disappearing. If you see these, don't lead with anger and don't promise secrecy you can't keep. Say the direct sentence: 'I've noticed, and I'm not going anywhere. Have you been hurting yourself?' Asking does not plant the idea — the evidence on that is unambiguous. Then get a professional assessment. This is not a phase to wait out. If there is immediate danger, treat it as immediate. Call 988 in the US or your local emergency number."
**Caption:** `#selfharmawareness #youthmentalhealth #triunebiblicaluniversity` · **Pinned Q:** "What would have helped you ask?"

### 14 · Attachment Plays Out on the Playground
**Hook:** "You can watch attachment style happen at a school gate in thirty seconds."
**Visual:** Playground at morning drop-off: one child sprinting to a parent, one not looking up, one clinging; single wide shot, natural sound design.
**VO:** "Watch the reunion, not the goodbye. A child who is securely attached tends to greet a parent, get comfort, and then go back to playing — the base works. A child who avoids may not look up at all, and that's not independence; it's a strategy that learned comfort wasn't available. A child who is ambivalent may cling and simultaneously push away — the push-pull of not trusting the base to hold. None of this is a life sentence. Attachment patterns are learned, and learned things can be relearned in relationship. That's the hopeful core of the work, and it's why our students study it for a whole semester, not a slide."
**Caption:** `#attachmenttheory #childdevelopment #triunebiblicaluniversity` · **Pinned Q:** "Which reunion pattern do you recognise in yourself?"

### 15 · Co-Regulation: You Are the Regulator
**Hook:** "You cannot teach a dysregulated child to calm down by telling them to calm down."
**Visual:** Adult and child seated on the floor, backs against a sofa, breathing together; slow match-cut between chests rising; warm low light.
**VO:** "Co-regulation comes before self-regulation — developmentally and in the moment. A child borrows an adult's nervous system until they can run their own. So the tool isn't a sentence, it's a state. Slow your breathing below theirs. Drop your voice. Reduce your words to three. Get lower than they are. Stay longer than feels necessary. Then, once the body has settled, you can talk — and what you say then is what they'll remember. Most adults try to reason first and regulate second. Reverse it and the same conversation takes ninety seconds instead of forty minutes. Our students practise this on camera before they ever practise it in a room."
**Caption:** `#coregulation #parenting #triunebiblicaluniversity` · **Pinned Q:** "What's your fastest way to calm yourself down?"

### 16 · Social Media and the Adolescent Self
**Hook:** "Teens aren't addicted to their phones. They're addicted to the audience."
**Visual:** Teen's face lit by screen glow in a dark room, seen through a doorway; reflection of the screen in a window; no phone content visible.
**VO:** "Adolescence has one central developmental task: working out who I am. For most of history that happened in front of maybe two hundred people. Now it happens in front of an audience that never sleeps and never forgets, with a public scoreboard attached. That changes the task. Two things help more than confiscation: help the teen name what the platform is doing to them — the comparison, the slot-machine of the feed — and protect one identity space that isn't scored. A sport, a choir, a job, a friendship that doesn't post. Our students learn to work with the adolescent's world rather than against it, because a ban ends and a skill doesn't."
**Caption:** `#teenmentalhealth #socialmedia #triunebiblicaluniversity` · **Pinned Q:** "What's your teen's un-scored space?"

### 17 · When to Refer a Child — and Why It's Not Failure
**Hook:** "The most skilled thing a counselor does is sometimes say: 'not me.'"
**Visual:** Two professionals in conversation across a low table, folder passing between them; a window with a tree; steady, unhurried.
**VO:** "Referral is a clinical skill, not a confession of incompetence. Refer when the child's needs exceed your training — a suspected eating disorder, active psychosis, a forensic question, medication assessment. Refer when the therapeutic relationship has genuinely stalled and a fresh start would serve the child. Refer when the family's needs — safety, housing, addiction — are the real clinical problem. And refer when you're the wrong person for a cultural or language reason a family can feel but won't say. The ethics codes are clear: practise within your competence, and get consultation rather than improvising. Saying 'not me' protects the child. That's the whole point of the profession."
**Caption:** `#counselingethics #clinicaltraining #triunebiblicaluniversity` · **Pinned Q:** "Have you ever been the wrong fit for a helper?"

### 18 · How to Interview a Child Without Leading Them
**Hook:** "Ask a child 'did he hit you?' and you may have just created the memory."
**Visual:** Small table, two chairs at an angle — not face to face; crayons; a recorder placed openly; neutral daylight.
**VO:** "Suggestibility is real, especially in younger children. So forensic interviewers follow rules. Open prompts before closed ones: 'tell me everything that happened,' not 'was it at night?' One question at a time — never two in one sentence. No 'why' questions early — children hear accusation. Don't offer vocabulary they didn't use. Don't repeat a question just because the first answer was vague; repetition teaches a child that the first answer was wrong. And document the exact words, not your paraphrase. This is the difference between testimony that protects a child and testimony a defence attorney can dismantle. Our assessment courses treat it as a core competency."
**Caption:** `#forensicinterview #childprotection #triunebiblicaluniversity` · **Pinned Q:** "Did you know question order changes a child's answer?"

### 19 · Ten Minutes That Change a Child's Week
**Hook:** "Ten minutes a day. No teaching, no correcting, no questions. Try it for two weeks."
**Visual:** Parent and child on the floor with a dollhouse, timer on a shelf, parent's phone in another room; evening warmth.
**VO:** "It's called special time, and the rules are strict. Ten minutes. Child chooses the activity. You narrate rather than direct — 'you're putting the blue one on top.' You don't teach, correct, or ask questions. You don't win the game. You describe what you see and name what you notice. That's it. What this does is give the child an experience of undivided adult attention with no agenda — which, for a child who has decided they're only noticed when they're a problem, is corrective. Parents report the change in about two weeks. It's one of the simplest interventions in child work, and one of the most reliably effective."
**Caption:** `#specialtime #parentingtools #triunebiblicaluniversity` · **Pinned Q:** "Would you try 14 days of this?"

### 20 · Teen Depression vs. Teen Moodiness (CRISIS)
**Hook:** "Irritability is the depression sign in teenagers that nobody screens for."
**Visual:** Teen asleep on a sofa in daylight, curtains drawn; a plate of untouched food; then an empty football pitch in the rain.
**VO:** "In adolescents, depression often doesn't look sad. It looks irritable, bored, and flat. The line to watch is change and duration: two weeks or more of a shift in mood, sleep, appetite, or interests, plus a drop in function — grades, friendships, the thing they used to love. Withdrawal from everything, not just from you. And the sentence that should always prompt action: 'I don't see the point.' Take that seriously the first time. Asking directly about suicide does not increase risk; it opens a door. This is core training in our program, because adolescents rarely refer themselves."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#adolescentdepression #youthmentalhealth #triunebiblicaluniversity` · **Pinned Q:** "What would you have said if someone had asked you directly at 16?"

### 21 · Sleep Is a Mental Health Intervention
**Hook:** "Before you medicate the mood, look at the sleep."
**Visual:** Teen's room at 1 a.m., phone glowing under a pillow; dawn light on the same bed six hours later; alarm silenced.
**VO:** "Sleep and adolescent mental health are not two subjects. They're one. Short sleep predicts worse mood, worse emotion regulation, and worse academic performance — and it runs in a loop, because low mood wrecks sleep too. In adolescence the body clock shifts later, which is biology, not defiance. So a 7 a.m. start is a clinical issue, not a scheduling one. What helps: a fixed wake time, light in the morning, no screens in the last hour, and caffeine cut off before noon. Ask about sleep in the first session, every time. Our students are trained to treat sleep as the foundation, not an afterthought."
**Caption:** `#teensleep #mentalhealth #triunebiblicaluniversity` · **Pinned Q:** "What time does your teen actually fall asleep?"

### 22 · Parents Are Co-Therapists, Not Bystanders
**Hook:** "If you're only working with the child, you're working with half the system."
**Visual:** Parent and therapist in a session room; a child's drawing left on the table between them; single lamp, deep shadows.
**VO:** "Children don't live in a clinic. They live in a home. So the strongest predictor of whether gains hold is what changes at home. That means parents aren't an audience for the work — they're part of it. Practically: a parent session at intake, psychoeducation in plain language, and one behavioural change the parent owns between sessions. Not ten. One. And treat the parent's own history with respect — many are carrying exactly what their child is being assessed for. Working with the child and ignoring the parent is like treating the fever and leaving the infection. That systems instinct is built into every course we teach."
**Caption:** `#familytherapy #childcounseling #triunebiblicaluniversity` · **Pinned Q:** "What one change would help your household most?"

### 23 · Faith, Culture, and the Child's World
**Hook:** "A child's spirituality isn't a garnish on development. It's part of it."
**Visual:** Child's drawing of a family under a rainbow taped to a fridge; a small hand placing a stone on a windowsill; soft morning light through a church window.
**VO:** "Children make meaning early. They ask where people go when they die, whether God hears them, and why bad things happen — usually at bedtime, usually when you're tired. Those questions are developmental, not decorative. Research on religious and spiritual development shows children forming God-images and moral frameworks well before adolescence, largely from the adults around them. So a clinician who ignores that dimension is missing data. And a clinician who imposes their own is committing a different error. Our students learn to ask, to listen, and to hold a family's faith with respect — integration, not imposition. That distinction is the whole discipline."
**Caption:** `#faithintegration #childdevelopment #triunebiblicaluniversity` · **Pinned Q:** "What did you believe about God at seven?"

### 24 · Case Vignette: The Silent Nine-Year-Old
**Hook:** "A nine-year-old who won't speak at school — but talks at home. What's happening?"
**Visual:** Empty classroom chair, coat still on the back; then a child chatting animatedly at a kitchen table; art supplies untouched at school.
**VO:** "Composite case. Selective mutism: a child who speaks freely in one setting and is silent in another, consistently, for over a month — and it isn't defiance or trauma in most cases. It's an anxiety disorder, and the child is not choosing it. The mistake adults make is pressure — 'say hello' — which raises the anxiety and deepens the silence. The approach is graded: reduce the demand, build one relationship, then shape speech in tiny steps, often through a keyworker, with the family involved. Early intervention matters; untreated, it can persist for years. This is what assessment training looks like in practice — reading what a child can't say."
**Caption:** `#selectivemutism #childanxiety #triunebiblicaluniversity` · **Pinned Q:** "Have you ever seen a child go silent in one setting only?"

### 25 · A Day in the Life of a Child & Adolescent Counselor
**Hook:** "Three sessions, one school, and a phone call that changes the plan. This is the job."
**Visual:** Montage: sand tray being set up, school corridor, a notebook of genogram sketches, a supervisor's doorway, keys on a desk at dusk.
**VO:** "Morning: a play session with a six-year-old, then fifteen minutes writing the note while it's still fresh. Midday: a school consultation — a teacher, a behaviour plan, and the reminder that the child isn't the problem in every room. Afternoon: a parent session where the real intervention happens. Then a call from a colleague about a safeguarding concern, which reorganises the rest of the day. And at four o'clock, supervision: the place where you bring what you can't carry alone. It's slow work with fast moments. If that rhythm sounds like yours, this is the field. We train people to do it with skill and with integrity."
**Caption:** `#counselingcareers #dayinthelife #triunebiblicaluniversity` · **Pinned Q:** "Could you do this rhythm five days a week?"

---

# 25 SHORTS · M.A. IN COUNSELING PSYCHOLOGY
### TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)

> **SPEC LOCK — 9:16.** Every Short in this program is vertical: **1080 × 1920, 30 fps, 38–55 s.** Visual prompts are written for a 9:16 frame, and `tools/short_builder.py` refuses to render anything that isn't 1080×1920.

Shorts 26–50 · full spec and master prompt in [`README.md`](README.md)

---

### 26 · Counseling Psychologist vs. Clinical Psychologist
**Hook:** "Two titles, two hundred miles apart in focus. Here's the difference."
**Visual:** Split-screen: a campus lab with assessment kits, then a community counseling room with two armchairs; slow cross-dissolve.
**VO:** "Both are psychologists. Both assess and treat. Historically, clinical psychology grew out of hospital settings and severe pathology; counseling psychology grew out of vocational guidance, education, and human strengths. In practice that means counseling psychology tends to lean toward wellbeing and development rather than disorder alone, toward shorter-term and strengths-based work, and toward the person in their context — culture, work, family, community. There's enormous overlap, and both do rigorous research. What matters most is the training, the supervision, and the scientist-practitioner stance: you don't practise from intuition. You practise from evidence, applied to one person."
**Caption:** `#counselingpsychology #psychologycareers #triunebiblicaluniversity` · **Pinned Q:** "Which focus fits how you think?"

### 27 · Empathy Is Not Sympathy
**Hook:** "Sympathy says 'I feel sorry for you.' Empathy says 'I'm with you down here.'"
**Visual:** Two chairs — one at floor level, one raised — camera slides from the high chair down to the floor; soft single window light.
**VO:** "Sympathy is a position. Empathy is a movement. Brené Brown's short film put it best: empathy is feeling with someone, and it requires four things — perspective-taking, staying out of judgment, recognising emotion, and communicating that recognition back. In session it sounds like: 'That sounds lonely.' Not 'at least you have your health.' That second sentence is a wall dressed up as comfort. Here's the hard part: empathy is a skill, not a personality trait. It can be trained, measured, and improved. Our students practise it on recording and get feedback on it, sentence by sentence, which is uncomfortable and effective in equal parts."
**Caption:** `#empathy #counselingskills #triunebiblicaluniversity` · **Pinned Q:** "What's the worst 'at least…' you've ever heard?"

### 28 · The Four Listening Skills Nobody Teaches
**Hook:** "You can be a better listener by Thursday. Four moves."
**Visual:** Close on a therapist's posture: knees level, open hands, a slight forward lean; microphone and notebook set aside; no eye-contact close-up.
**VO:** "One: square up — turn your body toward the person. It's embarrassingly simple and it changes the conversation. Two: open posture — arms uncrossed, shoulders unhurried. Three: lean in, slightly, and let it mean something. Four: eye contact that's steady, not continuous — too much reads as pressure. Therapists use a mnemonic for this, and the point isn't the mnemonic. The point is that attention is physical before it's verbal. Most people think listening is what you do while waiting to speak. It's what you do with your body while someone works out what they actually mean. Practise one of these four this week."
**Caption:** `#activelistening #communicationskills #triunebiblicaluniversity` · **Pinned Q:** "Which of the four did you notice you already do?"

### 29 · Stop Asking "Why"
**Hook:** "The question that shuts down more sessions than any other: 'Why did you do that?'"
**Visual:** Two faces partially in shadow; a pause held one beat too long; a hand lifting then settling back down.
**VO:** "'Why' sounds like an accusation, even when it isn't meant to. It implies a defence is required. Clients respond with a justification, and justifications are rehearsed — you learn nothing. Swap it. 'What was happening for you right before that?' 'What did you need in that moment?' 'What would you have wanted to say?' Open questions with a what or a how invite material. Questions with a why invite a case. Same content, different door. This is a microskill, and microskills are where training lives — one word changed can move ten minutes of a session. Our students record practice sessions and count these. Literally, count them."
**Caption:** `#openquestions #counselingskills #triunebiblicaluniversity` · **Pinned Q:** "What's a question that always makes you close up?"

### 30 · Reflect the Feeling, Not the Story
**Hook:** "Your client told you a forty-minute story. They're waiting for you to name one thing."
**Visual:** Long exposure of a person mid-speech, motion-blurred; cut to a therapist's single nod; clock on the wall behind.
**VO:** "Paraphrasing content keeps you organised. Reflecting feeling is what makes a client feel known. Content sounds like: 'so you moved twice that year.' Feeling sounds like: 'and underneath all of it, you were trying not to be a burden.' That second sentence is a hypothesis, offered tentatively, and the client will correct you if it's wrong — the correction is the work. Aim slightly deeper than the words, never further than one step. Too shallow and you're a mirror. Too deep and you're an authority. The art is the calibration, and it takes supervised hours to find. It's the single most trainable skill in our program."
**Caption:** `#reflectivestatement #counselingtraining #triunebiblicaluniversity` · **Pinned Q:** "Whose reflection of you was most accurate?"

### 31 · Unconditional Positive Regard Is Not Approval
**Hook:** "You don't have to approve of someone's choices to hold them in high regard."
**Visual:** Two chairs in a plain room, sun patch moving across the floor; a chair facing away from us, the other lit.
**VO:** "Rogers' term gets flattened into 'being nice.' It isn't. Unconditional positive regard means prizing the person while being entirely honest about the behaviour — including the behaviour that harms. So a therapist can say, without flinching: 'what you did to your partner was coercive, and I'm still here, and I still think you're worth the work.' That's the whole tension. Most people can do warmth or honesty. The clinical skill is doing both in the same sentence, and holding it when the client tests whether the warmth is conditional. Conditional warmth is what most of our clients grew up on. Offering something else is the intervention."
**Caption:** `#rogers #positivepsychology #triunebiblicaluniversity` · **Pinned Q:** "Who held you in high regard when you were at your worst?"

### 32 · The Therapeutic Alliance Is the Treatment
**Hook:** "The strongest predictor of therapy outcome isn't the technique. It's the relationship."
**Visual:** Two people mid-conversation, matched posture, subtle mirroring; camera at a respectful distance; warm, plain room.
**VO:** "Decades of meta-analytic evidence point the same way: the alliance — agreement on goals, agreement on tasks, and an emotional bond — predicts outcome more consistently than the model you use. That doesn't make technique irrelevant. It makes the alliance the vehicle the technique travels in. Practically: spend the first sessions on goals in the client's own words, negotiate the method openly, and repair ruptures fast. A rupture you survive together strengthens the alliance more than a session that never tested it. And it's measurable — there are short alliance scales, and clients are often more honest on paper than in the room. Ask. Then change something."
**Caption:** `#therapeuticalliance #therapyworks #triunebiblicaluniversity` · **Pinned Q:** "What made you trust — or not trust — a therapist?"

### 33 · The CBT Triangle in 60 Seconds
**Hook:** "Your feelings aren't facts. They're the output of two things you can actually change."
**Visual:** Animated-look over live footage: three chalk marks on a board — thought, feeling, behaviour — arrows drawn between them; hand and chalk in frame.
**VO:** "The cognitive triangle: thoughts, feelings, and behaviour all influence each other. Change one, the others move. So when a client says 'I feel like a failure,' the therapeutic question isn't whether it's true — it's what thought and what action are producing it. Then you test. Not argue. Test. 'What's the evidence for that? What's the evidence against? What would you tell a friend who said it?' CBT's power is that it's collaborative and structured, and its risk is that it becomes a debate you win against your own client. Done well, it's curious. Done badly, it's a lecture with a worksheet. Our students learn the difference in role-play, repeatedly."
**Caption:** `#cbt #cognitivetherapy #triunebiblicaluniversity` · **Pinned Q:** "What thought runs on repeat in your head?"

### 34 · Nine Cognitive Distortions in One Take
**Hook:** "Name the distortion, loosen its grip. Nine in one minute."
**Visual:** Fast, elegant text-on-footage: nine short live shots of ordinary life moments, each pairing with one label, chalk-written and erased.
**VO:** "All-or-nothing: 'if it's not perfect it's a failure.' Catastrophising: 'this will ruin everything.' Mind-reading: 'they think I'm an idiot.' Fortune-telling: 'it's going to go badly.' Overgeneralising: 'this always happens.' Filtering: ten good things, one bad, and you keep the bad. Personalising: 'it's my fault' as a reflex. Should-statements: 'I should be further along.' And labelling: turning one behaviour into an identity. Everyone does all nine. The clinical skill isn't eliminating them — it's noticing them in real time, in session, in yourself. That's why we teach it to students and to their future clients."
**Caption:** `#cognitivedistortions #mentalhealthliteracy #triunebiblicaluniversity` · **Pinned Q:** "Which one is yours? Be honest."

### 35 · Motivational Interviewing: Meet Resistance With a Question
**Hook:** "The more you argue for change, the more they'll argue against it. Here's the fix."
**Visual:** A conversation where one person leans back, then forward; a slight hand gesture suggesting permission rather than persuasion.
**VO:** "Motivational interviewing works on a simple premise: people talk themselves into change, or out of it. So your job is to elicit the first. Four core skills — open questions, affirmations, reflections, and summaries. And the most powerful move when someone says 'I don't have a problem' isn't a counter-argument. It's a reflection: 'you're not convinced this is worth the cost.' That's it. No push. Ambivalence isn't a wall, it's a doorway — and people move through it when they don't have to fight you first. This is standard training for substance use work, health behaviour change, and frankly for talking to teenagers."
**Caption:** `#motivationalinterviewing #behaviourchange #triunebiblicaluniversity` · **Pinned Q:** "What change did someone talk you into — by not pushing?"

### 36 · Resistance Is Information, Not Obstruction
**Hook:** "When a client goes quiet on you, they're not being difficult. They're telling you something."
**Visual:** Client's arms folded, gaze at the window; therapist still, patient; then a shift — hands opening, one inch of lean.
**VO:** "In therapy, 'resistance' is a word about the therapist's experience, not the client's character. Silence, lateness, changing the subject, agreeing too quickly — each is data. Often it means the pace is wrong, the goal isn't really theirs, or shame arrived in the room and no one named it. The intervention is rarely to push harder. It's to notice out loud: 'I wonder if I moved too fast there.' Handing the client the brakes usually gets the car moving again. This is called working with rupture, and it's one of the most important competencies in clinical training. Our students practise it on camera, where it's impossible to fake."
**Caption:** `#ruptureandrepair #counselingskills #triunebiblicaluniversity` · **Pinned Q:** "When do you go quiet in a hard conversation?"

### 37 · Boundaries Are Not Walls
**Hook:** "A boundary isn't a demand on someone else. It's a statement about you."
**Visual:** A garden fence with a gate, half-open; then a clinical room with a door and a visible clock; calm, bounded space.
**VO:** "A wall says: you can't come in. A boundary says: this is what I can offer, and here's what happens if it's crossed. Boundaries are about your behaviour, not their obedience. In practice: clear session times, no contact between sessions except for scheduling or crisis, a defined response window, and an honest no. Clients often test boundaries because a boundary is the first proof that the relationship is real and won't consume either person. The clinician's risk runs the other way — over-functioning, over-giving, and calling it care. Burnout starts with a boundary that was never set out loud, and got resented silently instead."
**Caption:** `#boundaries #clinicalpractice #triunebiblicaluniversity` · **Pinned Q:** "Which boundary do you struggle to hold?"

### 38 · Compassion Fatigue Is Occupational
**Hook:** "You can love this work and still be hollowed out by it. That's not a character flaw."
**Visual:** A counselor at a desk at the end of the day, headlights sweeping the wall; a full notebook; the room emptied of people.
**VO:** "Compassion fatigue — sometimes called secondary traumatic stress — is the cost of bearing witness. It shows up as cynicism, intrusive images from other people's stories, numbness, disrupted sleep, and a shrinking capacity to care that frightens people who chose a caring profession. It isn't weakness, and it isn't solved by a weekend off. What the evidence supports: regular supervision, workload control, boundaries on caseload, peer consultation, and a life outside the room that is genuinely yours. And a theology of limits — you are not the saviour of your clients. That's a relieving sentence when you finally believe it."
**Caption:** `#compassionfatigue #selfcareforhelpers #triunebiblicaluniversity` · **Pinned Q:** "What's your earliest warning sign of depletion?"

### 39 · Self-Care Isn't a Bubble Bath
**Hook:** "Bubble baths don't prevent burnout. These four things do."
**Visual:** Plain, unglamorous self-care: running shoes by a door, a paper diary with blocks of time, a phone face-down, a shared meal.
**VO:** "Real self-care is structural, not indulgent. One: sleep and movement, boringly consistent — the two most evidence-backed mood interventions available to any human. Two: boundaries that are decided in advance rather than negotiated in the moment. Three: at least one relationship where you are not the helper. Four: a schedule with white space that isn't a reward for finishing everything, because you never finish everything. Self-care that requires surplus energy isn't self-care; it's a bonus. The version that works is the version you can do on your worst day. Our students build a personal sustainability plan before they build a caseload."
**Caption:** `#selfcare #wellbeing #triunebiblicaluniversity` · **Pinned Q:** "Which of the four is missing this week?"

### 40 · Cultural Humility Beats Cultural Competence
**Hook:** "You will never be competent in someone else's culture. That's the starting point."
**Visual:** Two people in a session room, visibly different in dress and background, both attentive; a world map out of focus on the wall.
**VO:** "Cultural competence implies a finish line — learn the group, tick the box. Cultural humility replaces it with a stance: I am never the expert on your experience, I'm a learner in this room, and I'll keep noticing my own assumptions out loud. In practice that means asking rather than assuming — about family, faith, gender, language, and what help is supposed to look like. It means knowing that in some families the extended system makes the decision, and the individual client is not the unit of care. And it means naming the power difference instead of pretending it isn't there. Humility isn't vagueness. It's a discipline, and it's testable in supervision."
**Caption:** `#culturalhumility #diversityincounseling #triunebiblicaluniversity` · **Pinned Q:** "When did a professional get your culture right?"

### 41 · The Dual Relationship Question
**Hook:** "Your client asks you to come to their wedding. What do you say?"
**Visual:** An envelope on a desk, unopened; a wedding invitation half visible; late afternoon light and a held silence.
**VO:** "Dual relationships are any second role layered on the clinical one — friend, employer, congregation member, business partner. Some are unavoidable in small towns and small faith communities, and the ethics codes recognise that; the standard isn't prohibition, it's avoiding exploitation and managing risk. So: decline the role, kindly and without shame. 'I'm honoured, and I can't be your counselor and your guest — I want to keep this clean for you.' Then document the conversation, and take it to supervision. The test is simple: does the second role serve the client, or does it serve me? If the honest answer is me, the answer is no."
**Caption:** `#ethics #counselingpractice #triunebiblicaluniversity` · **Pinned Q:** "Would you have said yes or no?"

### 42 · Confidentiality Has a Border
**Hook:** "Confidentiality is the foundation of therapy. It also has a door in it."
**Visual:** A closed door with light beneath it; then a folder labelled clearly but unreadably; then a phone off the hook.
**VO:** "Clients need to know the edges before they need to trust the middle. So you say it in the first session, in plain language: what's shared stays here — with four exceptions. Imminent risk to self. Imminent risk to an identifiable other. Abuse or neglect of a child, an elder, or a dependent adult. And a court order you're legally compelled to follow. Add the local duty-to-protect wording that applies in your jurisdiction, because it varies by state. Then the clinical point: informed consent isn't paperwork, it's the first intervention. A client who knows the boundary can decide what to tell you, which is precisely what makes telling you possible."
**Caption:** `#confidentiality #informedconsent #triunebiblicaluniversity` · **Pinned Q:** "Did your therapist explain the limits up front?"

### 43 · Scope of Practice: Know the Edge of Your Map
**Hook:** "Being a good clinician means knowing exactly where you stop."
**Visual:** A folded map with one route marked in pencil, then a hand setting the pencil down at a boundary; muted desk light.
**VO:** "Scope of practice is legal, ethical, and personal. Legal: what your licence permits. Ethical: what your competence supports — and competence is specific, not general. Having trained in anxiety doesn't qualify you to treat a dissociative disorder. Personal: what your own history makes hard to hold. The professional response to the edge is not to stretch. It's consultation, then supervision, then continuing education, then a referral if the answer is still no. Clients are rarely harmed by a clinician who says 'I'm not the right fit.' They are harmed by one who can't. In an admissions interview, we listen for that humility — it's a better predictor than confidence."
**Caption:** `#scopepractice #clinicalethics #triunebiblicaluniversity` · **Pinned Q:** "Have you ever been failed by overconfidence?"

### 44 · The Anatomy of a 50-Minute Session
**Hook:** "A session has a shape. Most beginners run out of it at minute forty."
**Visual:** An analog clock, hand moving; three marks appear on a notepad at 5, 35, and 45 minutes; therapist's pen resting.
**VO:** "Five minutes: bridge and set the agenda — what matters most today, in the client's words. Thirty minutes: the working middle, where you go one layer deeper than last week and stay there. Five minutes: consolidate — name what was noticed, link it to the pattern. Five minutes: close — one specific thing to carry out, and a check that the client is steady enough to leave. The shape isn't rigid; it's a container, and containers make depth possible. What burns beginners is the fear of silence early and the rush at the end. Ending well is a skill: name the time, land the plane, don't open a new runway at minute forty-nine."
**Caption:** `#sessionstructure #counselingtraining #triunebiblicaluniversity` · **Pinned Q:** "What makes a conversation feel finished to you?"

### 45 · Termination Done Well
**Hook:** "How therapy ends matters as much as how it starts — and most clinicians rush it."
**Visual:** Two chairs, one empty; a folder closed on a table; a door left open onto a bright corridor.
**VO:** "Termination isn't abandonment, and it isn't a formality. It's an intervention. Done well, it consolidates gains — you review what changed, name what the client did, and attribute it correctly, because the point is that they can do this without you. It also reworks loss: a planned ending, discussed in advance, is a repair for every ending that was sudden. So set the date early, taper rather than stop, and expect a resurgence of symptoms near the end — that's normal and worth naming before it arrives. Slow the ending down and the work deepens. Rush it and the client learns that relationships disappear without a conversation."
**Caption:** `#termination #therapyprocess #triunebiblicaluniversity` · **Pinned Q:** "How did your most important relationship end?"

### 46 · Why Groups Heal Faster Than You'd Think
**Hook:** "Eight strangers in a room can do something one therapist can't."
**Visual:** Circle of chairs, one empty, a box of tissues in the middle; wide shot, natural light, no faces sharply in focus.
**VO:** "Group therapy works through mechanisms individual work can't fully replicate. Universality — the realisation that you are not the only one. Altruism — helping someone else, which rebuilds a sense of worth faster than being helped. Instillation of hope — watching someone further along. And interpersonal learning — the group becomes a live rehearsal of how you relate, and the members will notice what a therapist might not say aloud. Your job shifts: you're not the source of insight, you're the guardian of the process. Screening, structure, and protecting safety are the clinical work. It's also the most efficient use of a clinician's hour that exists."
**Caption:** `#grouptherapy #counselingskills #triunebiblicaluniversity` · **Pinned Q:** "Would you rather process alone or in a group?"

### 47 · The Intake Is the Whole Case in Miniature
**Hook:** "You can predict most of a treatment plan from the first twenty minutes."
**Visual:** An intake form on a clipboard, a hand writing, then the same hand setting the pen down and pushing the clipboard aside.
**VO:** "The intake has two jobs: gather information, and begin the relationship. Beginners over-invest in the first. The structure: presenting problem in the client's own words, onset and course, function — what has it cost in work, sleep, relationships — risk assessment, history, medical and medication status, substance use, supports, and the client's own goal. Then the part that isn't on the form: what happened in this room in the last ten minutes? Did they arrive early or late? What did they avoid? That's data too. Good assessment is thorough and unhurried at once. It's a skill, and it's the one our practicum assesses hardest."
**Caption:** `#clinicalassessment #intake #triunebiblicaluniversity` · **Pinned Q:** "What would you want a new therapist to ask you first?"

### 48 · Reliability and Validity in 45 Seconds
**Hook:** "A test can be reliable and still be wrong. Here's the sentence that saves careers."
**Visual:** A bathroom scale, then a ruler, then a target with arrows clustered off-centre; studio-plain lighting.
**VO:** "Reliability is consistency — does it give the same answer on Tuesday as it did on Monday? Validity is accuracy — does it measure what it claims to measure? The classic illustration: a scale that reads two kilos heavy every single time is perfectly reliable and completely invalid. Your target can be tight and still off the bullseye. This matters because a diagnosis, an IQ score, or a screening result is used to make decisions about a person's life. So we ask: standardised on whom? What's the sensitivity and specificity? And is this instrument validated for this population, in this language? Psychometrics isn't a course you pass. It's a habit of scepticism you keep."
**Caption:** `#psychometrics #assessment #triunebiblicaluniversity` · **Pinned Q:** "Have you ever been measured by the wrong instrument?"

### 49 · Evidence-Based Practice Has Three Legs
**Hook:** "'Evidence-based' doesn't mean 'follow the manual.' It means three things at once."
**Visual:** A three-legged stool being set down on a plain floor; each leg labelled only in the viewer's mind, not on screen.
**VO:** "The APA definition has three components. One: the best available research evidence. Two: clinical expertise — your judgment, built from supervised hours. Three: the client's characteristics, culture, and preferences. Remove a leg and the stool falls. So a manual that ignores the client's context isn't evidence-based practice, it's protocol-following. And a clinician who ignores the literature isn't practising, they're improvising with a licence. The tension between the three legs is the job. Our students learn to read a randomised trial critically and then sit with a family whose values complicate it. Holding both — that's the training."
**Caption:** `#evidencebasedpractice #scientistpractitioner #triunebiblicaluniversity` · **Pinned Q:** "Which leg do you tend to over-trust?"

### 50 · Where a Counseling Psychology Degree Can Take You
**Hook:** "One degree, six very different careers. None of them look like a couch."
**Visual:** Montage of six settings — university office, hospital corridor, school, corporate wellbeing room, private practice, community agency — same person walking through each.
**VO:** "Counseling psychology graduates work in community mental health, university counselling centres, hospitals and integrated care, schools and colleges, private practice, research and programme evaluation, organisational wellbeing, and teaching. Some go on to doctoral study; some build practices; some shape policy. What they share isn't a setting, it's a stance — a scientist-practitioner orientation, a respect for context, and a commitment to the person in front of them. And if you're coming to this with faith, there's a further question worth sitting with: what is this training for? Not just a licence. A calling, with a scope, and a limit, and someone on the other side of it. That question shapes our admissions interviews."
**Caption:** `#psychologycareers #graduatestudy #triunebiblicaluniversity` · **Pinned Q:** "Which of the six settings could you see yourself in?"

---

# 25 SHORTS · M.A. IN MENTAL HEALTH COUNSELING
### TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)

> **SPEC LOCK — 9:16.** Every Short in this program is vertical: **1080 × 1920, 30 fps, 38–55 s.** Visual prompts are written for a 9:16 frame, and `tools/short_builder.py` refuses to render anything that isn't 1080×1920.

Shorts 51–75 · full spec and master prompt in [`README.md`](README.md)

---

### 51 · What a Mental Health Counselor Actually Does
**Hook:** "The most common job in American mental health has a name most people don't know."
**Visual:** A plain clinic office being readied: blinds opened, two chairs angled, a box of tissues set on a side table, a clock checked.
**VO:** "Licensed mental health counselors are one of the largest behavioural health workforces in the United States. They assess, diagnose, and treat mental health conditions — depression, anxiety, trauma, addiction, relational crisis — using talk therapy, usually weekly, usually over months. They work in community agencies, hospitals, schools, private practice, and telehealth. What distinguishes the training is breadth plus a strong clinical-mental-health core: you learn to hold a diagnosis and a person at the same time. And the practical question students always ask: can I diagnose? In most states, yes, under supervision and then independently, once licensed. Your state board has the final word — always check it."
**Caption:** `#mentalhealthcounseling #lmhc #triunebiblicaluniversity` · **Pinned Q:** "Did you know counselors can diagnose in most states?"

### 52 · Depression Is Not Sadness
**Hook:** "Sadness is an emotion. Depression is a system failure. They need different responses."
**Visual:** Rain on a window; then the same window, weeks later, still raining, blinds unchanged; a calendar with days crossed off.
**VO:** "Sadness has a cause and it moves. Depression is a cluster that persists for two weeks or more and takes function with it: low mood or loss of interest, plus changes in sleep, appetite, energy, concentration, and worth. Grief and depression can look alike and can co-occur — and the distinction matters clinically. The mistake families make is trying to argue someone out of it, because depression isn't a conclusion you can correct with a better argument. It's a state. What works: assessment, therapy with a solid evidence base, medication where indicated, sleep, movement, and human contact that doesn't require the person to perform being okay."
**Caption:** `#depression #mentalhealthliteracy #triunebiblicaluniversity` · **Pinned Q:** "How do you tell your own sadness from something deeper?"

### 53 · The Anxiety Cycle, in Three Moves
**Hook:** "Anxiety survives on the thing you do to make it go away."
**Visual:** A hand hovering over a phone, then retreating; a door left unopened; a loop of three chalk arrows drawn on glass.
**VO:** "Trigger, appraisal, avoidance. Something happens. Your brain reads it as threat. You do something to feel safer — leave the party, cancel the flight, check the lock nine times. And relief arrives. That relief is the reinforcer. It teaches your nervous system that avoidance works, so the next trigger feels bigger and the safe world gets smaller. That's why the treatment is exposure — not recklessness, but graded, planned, repeated contact with the feared thing, with the safety behaviour dropped, so the brain can learn a new prediction. It is uncomfortable by design and effective by evidence. The clinical skill is building the ladder at the right rung."
**Caption:** `#anxiety #exposuretherapy #triunebiblicaluniversity` · **Pinned Q:** "What's the smallest avoidance you'd like to drop?"

### 54 · Panic Attack or Heart Attack?
**Hook:** "A panic attack can feel exactly like a cardiac event. Here's what to do either way."
**Visual:** A person seated on a kerb at night, hand on chest, phone in the other hand; streetlight, breath visible in cold air.
**VO:** "Both can bring chest pain, a racing heart, breathlessness, dizziness, and a sense of doom — which is why people call an ambulance, and why they should. First rule: if it's new, severe, or you're unsure, treat it as medical. Get it checked. That's not overreacting. Once a clinician has ruled out cardiac causes and panic disorder is diagnosed, the mechanism is different: a false alarm in the threat system, peaking within about ten minutes and always resolving. What helps in the moment: slow the out-breath, reduce stimulation, and stop fighting the sensations. What helps long-term: therapy, often CBT, sometimes medication. The point is that reassurance alone doesn't treat panic. Understanding the loop does."
**Caption:** `#panicattack #anxietyawareness #triunebiblicaluniversity` · **Pinned Q:** "Have you ever been sure something was wrong when it wasn't?"

### 55 · PTSD Has Four Symptom Clusters (CRISIS)
**Hook:** "PTSD isn't one symptom. It's four, and you need more than a memory to diagnose it."
**Visual:** A car backfiring on a quiet street; a person flinching at a distance; no faces sharp; a corridor with one closed door.
**VO:** "Four clusters. One: intrusion — flashbacks, nightmares, the memory arriving uninvited. Two: avoidance — of places, people, conversations, and internal feelings. Three: negative changes in thinking and mood — blame, shame, numbness, detachment. Four: hyperarousal — startle, sleep disruption, scanning, irritability. It has to last more than a month and cause real impairment; before that, the picture may be acute stress. And here's the hopeful part: PTSD is one of the most treatable conditions in mental health. Trauma-focused therapies with strong evidence exist, and they don't require reliving everything in detail to work. Clients often wait years for a treatment that takes weeks."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#ptsd #traumaawareness #triunebiblicaluniversity` · **Pinned Q:** "Which cluster surprises people most?"

### 56 · Six Principles of Trauma-Informed Care (CRISIS)
**Hook:** "Trauma-informed care isn't a technique. It's six commitments, and the first one is on the wall."
**Visual:** Clinic waiting room reimagined: chairs not facing each other, a visible exit, a written welcome, a staff member at eye level with a seated person.
**VO:** "Safety. Trustworthiness and transparency. Peer support. Collaboration and mutuality. Empowerment, voice, and choice. And attention to cultural, historical, and gender issues. Read that list again and notice how much of it is environmental rather than verbal. A person with a trauma history is scanning for threat before they can think — so the room, the seating, the exit, the tone, and who holds the power all matter clinically. That's why we don't say 'what happened to you' in a hallway. And it's why 'trauma-informed' is not a certificate. It's a redesign of how services are delivered, from the front desk onward."
**Caption:** `#traumainformedcare #mentalhealthservices #triunebiblicaluniversity` · **Pinned Q:** "Which of the six is most often missing in practice?"

### 57 · Asking About Suicide Without Flinching (CRISIS)
**Hook:** "Ask directly. 'Are you thinking about killing yourself?' The evidence is clear — asking doesn't plant it."
**Visual:** Two people seated, one leaning slightly forward, hands open on knees; an unhurried, quiet room; nothing dramatic.
**VO:** "Direct language lowers the temperature, because it tells the person you can hear the answer. 'Are you thinking about suicide?' Then, if yes: how often, how recently, and do you have a plan? Means, intent, timeline, and past attempts are the things that shape risk. Then the crucial part — don't leave the room with the answer. Stay, and build something: a safety plan, a means restriction conversation, an emergency contact, a same-day appointment. And be honest about limits: you cannot promise secrecy, and you should not carry this alone. Consult. Document. Follow up within twenty-four hours. Most people who are asked honestly describe it as a relief."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#suicideprevention #riskassessment #triunebiblicaluniversity` · **Pinned Q:** "Would you know what to say next?"

### 58 · A Safety Plan Is Not a No-Suicide Contract (CRISIS)
**Hook:** "No-suicide contracts have no evidence behind them. Safety plans do. Here's the difference."
**Visual:** A folded index card on a bedside table beside a phone; handwriting visible but illegible; soft lamp light at night.
**VO:** "A no-suicide contract is a signature that promises not to act. It protects the clinician, not the client, and the evidence doesn't support it. A safety plan is a written sequence the client builds with you. Warning signs in their own words. Internal coping — what they can do alone. People and places that distract. People they can tell. Professionals and crisis lines, including 988 in the US. And means restriction: the concrete step that removes access, because time and distance save lives. Then you rehearse it, like a fire drill, and revise it. That's the difference between a piece of paper and a plan someone can actually use at two in the morning."
**Caption:** `#safetyplanning #suicideprevention #triunebiblicaluniversity` · **Pinned Q:** "Who's the person you'd call at 2 a.m.?"

### 59 · SBIRT: Three Minutes That Change a Trajectory
**Hook:** "You don't need a specialist to screen for substance use. You need three minutes."
**Visual:** A clipboard with a short screening form, then a conversation at a table; a hospital corridor blurred behind.
**VO:** "Screening, Brief Intervention, and Referral to Treatment. Screen everyone, with a validated tool, not a hunch. Then a brief intervention: feedback on the score, in numbers and without shame — 'your score suggests your drinking is above the level associated with health risk.' Then an invitation, not a verdict: 'would you be willing to talk about cutting back?' Then a referral for those who need more. The mechanism is motivational, not confrontational. Confrontation produces defensiveness; the evidence has been clear on that for decades. Brief interventions in medical settings have a real, if modest, effect — and modest effects multiplied across a population are how public health actually works."
**Caption:** `#sbirt #substanceuse #triunebiblicaluniversity` · **Pinned Q:** "What would make you honest on a screening form?"

### 60 · Mania: The Signs People Miss
**Hook:** "The most dangerous phase of bipolar disorder is the one that feels good."
**Visual:** A kitchen at 3 a.m. with a laptop open and multiple projects in progress; then the same kitchen, weeks later, with unopened post.
**VO:** "Hypomania and mania can present as productivity, charisma, and vision — which is why they go unrecognised for years. The markers: decreased need for sleep without feeling tired, pressured speech, racing thoughts, grandiosity, spending that doesn't fit the person's means, and unusual risk-taking. The clinical question is not 'are they happy?' It's 'has this changed, how fast, and what is it costing?' Because the crash comes, and the consequences of the manic phase — debt, relationships, jobs — are often what the depression then has to sit in. Bipolar disorder requires careful assessment; treating it as ordinary depression can destabilise it. That's why accurate diagnosis is not a formality."
**Caption:** `#bipolardisorder #mentalhealthliteracy #triunebiblicaluniversity` · **Pinned Q:** "How do you tell excitement from escalation?"

### 61 · OCD Is Not Neatness
**Hook:** "OCD has nothing to do with being tidy. It's about doubt."
**Visual:** A hand hovering over a light switch; a row of taps; an empty hallway with one door checked twice; tension held in stillness.
**VO:** "Obsessive-compulsive disorder is a loop of intrusive thoughts and rituals performed to neutralise them. The thoughts are distressing and often shameful — harm, contamination, religion, sex, relationships. The rituals are the attempt to earn certainty: checking, washing, counting, mentally reviewing, seeking reassurance. It's the doubt that runs it. And the reassurance a person seeks feeds the disorder, because it works for four minutes and then teaches the brain the ritual was necessary. Which is why the first-line treatment is ERP — exposure and response prevention — where the client learns to tolerate the doubt without the ritual. It's hard work, it's effective, and it's nothing like 'just relax.'"
**Caption:** `#ocd #erptherapy #triunebiblicaluniversity` · **Pinned Q:** "What's the difference between a habit and a compulsion?"

### 62 · Eating Disorders: Early Signs Are Behavioural (CRISIS)
**Hook:** "You will not see an eating disorder by looking at someone's body."
**Visual:** A plate pushed to the side at a family table; a packet of laxatives in a gym bag; a mirror wiped and left; no bodies in focus.
**VO:** "Eating disorders occur across every body size. The early signs are behavioural, not visual: food rules that multiply, cutting out whole categories, eating alone, secrecy around meals, a sudden intense interest in 'clean' eating, ritualised cutting and arranging, compulsive exercise after eating, and a rigid need for control that spreads into the rest of life. Weight is not a diagnostic test. Anorexia, bulimia, and binge-eating disorder all carry real medical risk, and anorexia has one of the highest mortality rates in psychiatry. Which is why assessment belongs with a team — therapy, medical, and nutritional care together. If you're worried, don't wait for the appearance of a problem."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#eatingdisorderawareness #mentalhealth #triunebiblicaluniversity` · **Pinned Q:** "Which behavioural sign did you not know about?"

### 63 · First Episode Psychosis: The Window That Closes (CRISIS)
**Hook:** "In first-episode psychosis, the treatment window is measured in weeks, not years."
**Visual:** A quiet bedroom, posters slightly askew, a curtain moving in an open window; a pair of headphones left on the floor; no dramatised imagery.
**VO:** "Early signs can be subtle: a young person withdrawing, speech becoming vague or hard to follow, unusual beliefs held with conviction, suspicion of people who were trusted, a drop in self-care and function. Families often describe it as 'something is off' months before a diagnosis. This matters because duration of untreated psychosis predicts outcome — the shorter, the better. Coordinated specialty care programmes exist precisely for this, combining low-dose medication, therapy, family involvement, and support returning to study or work. Recovery is far more common than the old picture suggested. The clinical task is to keep the young person engaged, not to argue them out of a belief. Argument costs the relationship, and the relationship is the treatment."
**Text overlay 4s:** `In crisis? Call or text 988 (US) or your local emergency number.`
**Caption:** `#psychosis #earlyintervention #triunebiblicaluniversity` · **Pinned Q:** "Did you know early treatment changes outcomes this much?"

### 64 · Therapy and Medication Work Better Together
**Hook:** "Therapy or medication? For most moderate-to-severe conditions, the evidence says both."
**Visual:** Two objects on a table — a pill bottle and a notebook — evenly lit; a hand moves one to sit beside the other.
**VO:** "The framing is wrong before the question is finished. For many conditions, combined treatment outperforms either alone, and for some of the most common — moderate to severe depression, anxiety disorders, OCD, bipolar disorder — the evidence base is strongest for combination. Medication can reduce symptoms enough to make therapy possible. Therapy teaches skills that outlast the prescription. And a counselor's job in this is specific: know the common classes and side effects, ask about adherence without nagging, coordinate with the prescriber with consent, and never tell a client to stop or start anything. Scope of practice. We teach the pharmacology you need to be a good collaborator, not a prescriber."
**Caption:** `#therapyandmedication #integratedcare #triunebiblicaluniversity` · **Pinned Q:** "What has your experience of combined care been?"

### 65 · De-Escalation in Six Moves
**Hook:** "When someone is escalating, everything you say should make you smaller."
**Visual:** A corridor; one person standing, one seated on a bench; distance deliberately kept; hands visible and still; no sudden movement.
**VO:** "First: safety — your own, before anything. Know your exit and don't corner anyone. Second: space — give more distance than feels natural. Third: lower your voice and slow it. Volume is contagious; so is calm. Fourth: few words, short sentences, no 'calm down,' which has never once worked. Fifth: name the feeling and offer two choices — choice restores control and control reduces threat. Sixth: defer the content. 'I want to get this right. Let's sit down and I'll listen properly.' Then follow through, because the next escalation depends on whether you did. This is a trainable sequence, and it belongs in every clinical curriculum, not just crisis teams."
**Caption:** `#deescalation #crisisskills #triunebiblicaluniversity` · **Pinned Q:** "What actually calms you when you're furious?"

### 66 · Diagnosis Is a Hypothesis, Not a Verdict
**Hook:** "The DSM-5-TR is a tool. It is not the person in your office."
**Visual:** A thick manual closed on a shelf; a person seated opposite, in focus; the gap between them held in frame.
**VO:** "Diagnosis does three things: it guides treatment, it communicates with colleagues, and it creates access — to insurance, services, accommodation. Those are real and necessary goods. It also risks something: a label that follows a person, narrows how they're seen, and gets repeated as identity. So the clinical stance is provisional. Diagnose with the manual, present the reasoning, revisit it, and hold comorbidity honestly — most people meet criteria for more than one thing. And write it the way you'd want yours written, because the record outlives the session. The best diagnosticians we graduate are the ones who can defend a diagnosis and also change it without ego. That's rigor with humility."
**Caption:** `#dsm5tr #diagnosis #triunebiblicaluniversity` · **Pinned Q:** "Has a label ever helped you — or limited you?"

### 67 · Documentation That Protects Everyone
**Hook:** "If it isn't in the note, it didn't happen. And if it's written badly, it did harm."
**Visual:** A progress note with a pen resting on it; a locked filing cabinet; a timestamp on a screen; low light, unglamorous realism.
**VO:** "Notes have four audiences: you, the next clinician, the client if they request it, and a court if it ever comes to that. So: write it the day of, assume it will be read aloud, and keep the clinically relevant facts — presenting concern, risk assessed, intervention used, response, plan, and follow-up. Quote the client sparingly and never gratuitously. Never write an opinion you can't support, never editorialise, and never write something a client would be humiliated to read. If a decision was difficult, document the reasoning and the consultation. That's not defensive; that's professional. Good documentation is a form of respect for the person you saw — and it's what lets you be a reliable witness later."
**Caption:** `#clinicaldocumentation #professionalpractice #triunebiblicaluniversity` · **Pinned Q:** "Should clients be able to read their own notes?"

### 68 · Telehealth Therapy: What Changes on Camera
**Hook:** "Therapy by video isn't therapy in person with a camera attached. Five things change."
**Visual:** A desk with a laptop showing an empty waiting room, a lamp, headphones, a door closed behind; evening light.
**VO:** "First: the room. You now see into someone's home, so you manage privacy out loud — headphones, a neutral corner, who else is in the house. Second: the frame. You lose the body and pick up the face, so you have to ask what you'd otherwise have seen. Third: sound. Poor audio costs more therapeutic presence than poor video ever will. Fourth: risk. You need a physical address and a local emergency contact before the first session, every time. Fifth: the ordinary. The transition at the end of a session disappears, so you build it deliberately. The evidence on videoconferencing therapy for common conditions is broadly reassuring. The competence, though, is specific — and it's now core training, not an add-on."
**Caption:** `#telehealth #onlinetherapy #triunebiblicaluniversity` · **Pinned Q:** "Does therapy feel different on screen to you?"

### 69 · Dual Diagnosis Is the Rule, Not the Exception
**Hook:** "Treat the addiction without the trauma and both come back. Treat both at once."
**Visual:** Two overlapping circles of light on a wall; a person sitting where they intersect; a chair opposite, empty.
**VO:** "Co-occurring disorders — a mental health condition alongside a substance use disorder — are common enough that treating them separately is the exception, not the standard. And the logic is straightforward: people use substances to manage symptoms, and substances worsen the symptoms they were managing. So integrated treatment addresses both at once, with the same clinician or the same team, one plan. What doesn't work: requiring sobriety before starting mental health treatment, or treating the depression and hoping the drinking stops. Sequencing like that drops the people with the most complex presentations, who need continuity most. Integrated care is harder to organise and better for outcomes. That's the trade, and it's worth making."
**Caption:** `#dualdiagnosis #integratedcare #triunebiblicaluniversity` · **Pinned Q:** "Why do you think services get split this way?"

### 70 · Grief Has a New Diagnosis — Use It Carefully
**Hook:** "Prolonged grief is now a diagnosis. That's a gift and a risk."
**Visual:** An empty chair at a table set for two; a coat still on a hook; dust in a shaft of afternoon light.
**VO:** "The DSM-5-TR added prolonged grief disorder: intense, persistent longing or preoccupation with the deceased, with significant impairment, lasting beyond the expected timeframe — roughly a year for adults, six months for children. The gift is access: recognition, treatment, reimbursement, and a name for suffering people were told was a failure of faith or willpower. The risk is pathologising grief that is simply love continuing. The clinical test is function, not duration alone — is this preventing a life? And culture matters enormously: mourning rituals, timelines, and what 'moving on' even means. Our students learn to hold both truths: grief is not a disorder, and sometimes grief needs treatment."
**Caption:** `#grief #prolongedgriefdisorder #triunebiblicaluniversity` · **Pinned Q:** "Is there a right amount of time to grieve?"

### 71 · When the Body Carries What the Mouth Won't Say
**Hook:** "Chronic pain, gut trouble, headaches — and a clean medical workup. Then what?"
**Visual:** A folder of test results closed on a table; a hand pressed to a shoulder; a clinical room with no instruments visible.
**VO:** "Somatic symptoms are real symptoms. The pain is real; the mechanism is stress physiology, not imagination. The clinical mistake is telling someone 'it's stress' before they feel believed — that lands as 'it's nothing.' So the sequence: take the symptom seriously, support the medical workup, then offer the connection without taking the symptom away. 'Your body is carrying something. I believe the pain is real, and I think we should look at what your nervous system has been holding.' Evidence-based approaches include CBT, mindfulness-based work, and nervous-system regulation. And the goal isn't to prove it's psychological. It's to give the person a way to feel better that doesn't require a diagnosis to be revoked."
**Caption:** `#somaticsymptoms #mindbody #triunebiblicaluniversity` · **Pinned Q:** "Where does stress land in your body first?"

### 72 · Mental Health Disparities Are Clinical Facts
**Hook:** "Same symptoms, different diagnosis — and the difference is often the client's race."
**Visual:** Two identical intake forms side by side on a desk; then two different coloured chairs in the same room; restrained, flat light.
**VO:** "Disparities in mental health are documented, not hypothetical. People from minoritised groups are less likely to receive care, more likely to receive it late, more likely to be diagnosed with severe conditions and less likely to be offered evidence-based therapy. Language, cost, transport, stigma, and mistrust — earned through histories of coercion and neglect — all shape access. A clinician's job has three parts: notice the pattern, examine your own assessment habits, and reduce friction in your own practice — translation, flexible hours, plain language, careful explanation of confidentiality. And then know the difference between cultural difference and pathology, because misreading one as the other is how harm gets documented as treatment."
**Caption:** `#healthdisparities #equityinmentalhealth #triunebiblicaluniversity` · **Pinned Q:** "What's one friction point you've experienced getting care?"

### 73 · Mandated Reporting: The Call You Don't Want to Make
**Hook:** "You don't need proof. You need reasonable suspicion. That's the legal standard."
**Visual:** A phone on a desk, hand resting beside it, not lifting it; a window at dusk; a held beat before the call.
**VO:** "Mandated reporters — counselors included in every state — must report suspected child abuse or neglect. The threshold is reasonable suspicion, not certainty, and not your job to investigate. Investigating is the agency's role; reporting is yours. So know four things before you need them: your state's reporting line, the timeline, exactly what information you're required to give, and how to tell the client. Tell them, unless doing so would endanger someone — the relationship survives honesty far better than concealment. Then document: what you observed, what was said, when you reported, to whom, and the reference number. This is one of the few places where a counselor acts on behalf of someone who isn't in the room — and that's the point."
**Caption:** `#mandatedreporting #childprotection #triunebiblicaluniversity` · **Pinned Q:** "Should the client be told before or after the report?"

### 74 · Supervision Is Where Good Clinicians Are Made
**Hook:** "The hour you spend in supervision may be the most important hour of your clinical week."
**Visual:** Two clinicians at a small table with a case note between them; a window, a plant, two cups; no hierarchy in the framing.
**VO:** "Supervision is not a performance review. It's the place where the work gets thought about properly — where you bring the case that's keeping you awake, the reaction you're embarrassed by, and the mistake you'd rather not describe. Good supervision does three things: protects the client, develops the clinician, and supports the person doing the work. So come prepared with the specific moment, not the summary. Say the uncomfortable thing. And notice if you're editing yourself for your supervisor — that's a signal, and it's worth naming, because a supervisee who can't be honest is a risk to clients. Every hour of supervised practice in our program is structured for this, not for signature-collecting."
**Caption:** `#clinicalsupervision #counselingtraining #triunebiblicaluniversity` · **Pinned Q:** "What would you be afraid to admit to a supervisor?"

### 75 · A Week in the Life of a Mental Health Counselor
**Hook:** "Twenty-two sessions, four crises, one no-show, and a note you'll write twice. This is the job."
**Visual:** Montage: a waiting room at 8 a.m., a phone call taken standing, a box of tissues moved between rooms, a keyboard at 6 p.m., keys, a closing door.
**VO:** "Monday: six sessions and an intake. Tuesday: a crisis call that replaces your afternoon, and a safety plan that takes ninety minutes instead of fifty. Wednesday: two no-shows, which is time you spend catching up on notes — and yes, that counts as work. Thursday: a client says something that stays with you, and you take it to supervision on Friday. Between all of it: documentation, coordination calls, insurance, and the quiet discipline of being fully present for the sixth person of the day. It is slower and harder and more human than the training films suggest. It is also, for the right person, the most meaningful work there is. Ask yourself honestly whether that rhythm fits you."
**Caption:** `#dayinthelife #mentalhealthcareers #triunebiblicaluniversity` · **Pinned Q:** "Could you hold six people's stories in one day?"

---

# 25 SHORTS · M.A. IN MARRIAGE & FAMILY THERAPY
### TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)

> **SPEC LOCK — 9:16.** Every Short in this program is vertical: **1080 × 1920, 30 fps, 38–55 s.** Visual prompts are written for a 9:16 frame, and `tools/short_builder.py` refuses to render anything that isn't 1080×1920.

Shorts 76–100 · full spec and master prompt in [`README.md`](README.md)

---

### 76 · The Identified Patient Isn't the Problem
**Hook:** "The family brings you one person to fix. Systems thinking says: look at the whole room."
**Visual:** A family seated in a circle with one chair pulled slightly forward; wide, still shot; nobody centred.
**VO:** "In family therapy, the 'identified patient' is the member the family has nominated as the problem — the teenager who won't talk, the child who's failing, the one who's drinking. The systemic view asks a different question: what is this symptom doing in this system, and what would happen to the system if it stopped? Sometimes a child's behaviour is the only thing holding a fragile marriage together, because it gives the couple a shared task. That's not blame; it's structure. So a family therapist reframes the diagnosis from a person to a pattern — and then works on the pattern. It's the single most important shift in the field, and it changes everything that follows."
**Caption:** `#familytherapy #systemsthinking #triunebiblicaluniversity` · **Pinned Q:** "Who gets named the problem in your family?"

### 77 · Circular Causality in 45 Seconds
**Hook:** "In a family argument, nobody starts it. That's not evasion — it's structure."
**Visual:** A hand-drawn loop on a whiteboard: three words, three arrows, no starting point; then a couple mid-conversation, out of focus.
**VO:** "Linear causality asks who started it. Circular causality asks how the loop sustains itself. She withdraws because he criticises; he criticises because she withdraws. Both statements are true, and neither is a starting point — the loop has no first cause, only a pattern that repeats. Why does this matter clinically? Because the moment a therapist assigns blame, the couple's energy goes into defending their innocence, and the therapy becomes a trial. Reframing from a person to a cycle does something extraordinary: it makes the couple's enemy the pattern instead of each other. From there, they can work together. That reframe is worth more than any advice you'll ever give them."
**Caption:** `#circularcausality #couplestherapy #triunebiblicaluniversity` · **Pinned Q:** "What's the loop you keep getting caught in?"

### 78 · Draw a Genogram in 60 Seconds
**Hook:** "One drawing shows three generations of your family's patterns. Here's how."
**Visual:** Hands drawing on paper: squares, circles, horizontal lines, a cross for a death; a hand hovering over a repeated diagonal.
**VO:** "A genogram is a family map across at least three generations. Squares for males, circles for females, a horizontal line for a marriage, a slash for divorce, a cross for a death. Then you layer in what matters: mental health, addiction, illness, faith, occupation, migration, cut-offs, and the names people repeat across generations. The point isn't the diagram. It's what appears — the depression that shows up in the women in every generation, the brother nobody mentions, the pattern of marrying at twenty-two. Families transmit both wounds and resources, often silently. A genogram makes the invisible visible, in one session, with a pencil. Few tools in our field are that cheap and that powerful."
**Caption:** `#genogram #familypatterns #triunebiblicaluniversity` · **Pinned Q:** "What pattern repeats in your family line?"

### 79 · The Pursuer–Distancer Dance
**Hook:** "One partner chases. One retreats. Both are asking for the same thing."
**Visual:** Two figures on a beach: one stepping forward as the other steps back, matched pace; wide shot, wind, grey-gold light.
**VO:** "It's the most common couple pattern there is. The pursuer moves toward to get connection; the distancer moves away to get safety. Each reads the other's move as the threat. So the pursuer says 'you never talk to me,' and the distancer hears 'you're failing,' and withdraws further, and the pursuer escalates to reach them. The therapy is not to teach the pursuer to back off or the distancer to open up. It's to slow the cycle down enough that both can see it, and then to get underneath it — because under the pursuit is usually fear of being unimportant, and under the withdrawal is usually fear of being inadequate. Name those two fears in one session and the dance loses its music."
**Caption:** `#couplestherapy #relationshippatterns #triunebiblicaluniversity` · **Pinned Q:** "Are you the chaser or the retreat-er?"

### 80 · The Four Horsemen of the Apocalypse
**Hook:** "Four behaviours predict divorce better than almost anything else. Learn to spot them."
**Visual:** Four objects on a table, one at a time: a slammed door, a rolling eye, an unread letter, a turned back; no faces.
**VO:** "Gottman's four: criticism — attacking character rather than behaviour; contempt — mockery, eye-rolling, name-calling, the strongest single predictor; defensiveness — counter-attack and victim-stance; and stonewalling — shutting down and going silent. Their antidotes are specific. For criticism: a gentle start-up — 'I feel overwhelmed when the dishes pile up,' not 'you're lazy.' For contempt: build a culture of appreciation, out loud, daily. For defensiveness: take even a little responsibility first. For stonewalling: physiological self-soothing, then return. Notice all four are learned behaviours. Which means they can be unlearned — and unlearning them is what couple therapy actually does, session after session."
**Caption:** `#gottman #marriage #triunebiblicaluniversity` · **Pinned Q:** "Which horseman lives in your house?"

### 81 · The 90-Second Repair (CRISIS-adjacent: conflict safety)
**Hook:** "Every couple fights. What predicts survival is what happens in the ninety seconds after."
**Visual:** A kitchen mid-argument: a hand reaching out, a pause, a kettle switched off; the stillness after the noise.
**VO:** "Repair attempts are anything one partner does to interrupt escalation: a joke, a hand on the arm, 'can we start again,' 'I'm sorry, that was below the belt.' Gottman's research calls repair the happy couple's secret — not the absence of conflict but the speed of return. So in session, you don't just teach communication; you build a repair repertoire and rehearse it. And one boundary always comes first: repair is for conflict, not for abuse. If there is coercion, intimidation, or fear, that is not a communication problem and couples work is not the intervention. Screen for it every time, alone with each partner. Safety before skill, always."
**Caption:** `#conflictresolution #relationshiphealth #triunebiblicaluniversity` · **Pinned Q:** "What's your partner's signal that they want to repair?"

### 82 · Emotionally Focused Therapy: The Cycle Underneath
**Hook:** "Under every couple's argument is a simpler sentence neither of them can say."
**Visual:** Two people standing apart in a room, then each taking one step; slow, symmetrical camera; soft directional light.
**VO:** "Emotionally focused therapy works on attachment, not negotiation. The logic: the surface fight is about logistics; the underlying question is 'are you there for me?' EFT names the cycle — pursue and withdraw — then accesses the primary emotions underneath the secondary ones. Anger is usually secondary; under it sits fear, shame, or loneliness. Then the therapist helps each partner turn and state the attachment need directly: 'I get loud because when you go quiet I feel like I disappear.' And when the other responds with softness, the cycle reorganises. It's one of the best-supported couple therapies in the literature, and the mechanism is not technique. It's a corrective emotional experience."
**Caption:** `#eft #couplestherapy #triunebiblicaluniversity` · **Pinned Q:** "What's the sentence under your argument?"

### 83 · Boundaries With In-Laws
**Hook:** "The problem usually isn't your mother-in-law. It's your spouse's silence."
**Visual:** A doorway between two rooms; one person standing at the threshold, phone in hand; a table set for too many people.
**VO:** "In-law conflict is almost never about the in-law. It's about whether the couple functions as a unit with a clear boundary around it. The rule that resolves most of these cases: each partner manages their own family of origin. You handle your mother; your spouse doesn't. That protects the marriage from becoming a contest of loyalties, and it stops the 'you always take their side' spiral. Then negotiate the specifics — holidays, frequency, money, parenting advice — as a couple, in private, before either of you speaks to the family. And when it's genuinely a values clash rather than a boundary problem, say so, because a couple that names the real conflict stops having the same fight in disguise."
**Caption:** `#inlaws #marriageboundaries #triunebiblicaluniversity` · **Pinned Q:** "Who handles your family of origin?"

### 84 · The Speaker–Listener Tool, Correctly
**Hook:** "Most couples use the speaker-listener technique wrong. The fix is one rule."
**Visual:** Two chairs facing each other, an object being handed between them; a timer; no raised voices, no interruptions.
**VO:** "The structure: one partner speaks for a set time about one issue, using 'I' statements. The other listens without responding — no rebuttal, no fixing, no face-making — then paraphrases back until the speaker says 'that's it.' Then you swap. The rule most couples break is the paraphrase. They summarise the content and skip the feeling, or they add a rebuttal disguised as a summary: 'so you think I'm useless.' That's not listening, that's a counter-attack with a preamble. The paraphrase has to be acceptable to the speaker, not to the listener. It feels mechanical for two weeks, and then it stops being mechanical — because being understood, even clumsily, is what people were arguing to get."
**Caption:** `#communicationskills #couplestherapy #triunebiblicaluniversity` · **Pinned Q:** "Can you paraphrase your partner's complaint without arguing?"

### 85 · After Infidelity: The Three Stages
**Hook:** "Betrayal doesn't end a relationship by itself. Secrecy does."
**Visual:** A phone screen turned face-down; a suitcase by a door; a wedding ring on a bedside table, then worn again; muted tones.
**VO:** "Three stages, and couples rush them at their peril. First, atonement: the unfaithful partner discloses fully, answers the same questions repeatedly without defensiveness, and takes unambiguous responsibility — no 'it was complicated.' Second, attunement: both partners make meaning of what the affair was doing in the relationship, without either partner becoming the sole cause. Third, attachment: rebuilding trust through consistency over time, not promises. Trust returns through repetition, not reassurance. And a hard truth — some couples shouldn't reconcile, particularly where coercion or serial betrayal is present. The therapist's job isn't to save the marriage. It's to make honesty possible and let the couple choose with clear eyes."
**Caption:** `#infidelityrecovery #couplestherapy #triunebiblicaluniversity` · **Pinned Q:** "Can trust be rebuilt? What would it take?"

### 86 · Premarital Counseling: Six Conversations
**Hook:** "Six conversations before the wedding can save you six years of the same argument."
**Visual:** A notebook open with six headings on a kitchen table; two cups; an engagement ring catching light; warm, ordinary.
**VO:** "Money: not how much, but how decisions get made, and what debt exists. Family of origin: which traditions carry forward, and which don't. Conflict: how you fight and how you repair, because that's a skill, not a temperament. Intimacy and expectations: spoken out loud, not assumed. Faith and meaning: how you practise, how you'll raise children, and what happens if one of you changes. And the sixth, the one couples skip: what will you do when it's hard? Name the plan for the season when you don't feel like it. Premarital work isn't about predicting compatibility. It's about building the skill set before the stakes rise — which is exactly the wrong order for most couples."
**Caption:** `#premaritalcounseling #marriageprep #triunebiblicaluniversity` · **Pinned Q:** "Which of the six have you never discussed?"

### 87 · Parenting as a Team: The United Front Isn't What You Think
**Hook:** "Being a united front doesn't mean agreeing. It means not negotiating in front of the child."
**Visual:** Two parents in a hallway, voices low, a child's bedroom door behind them; one nods; then both enter the kitchen together.
**VO:** "Children are extraordinary at finding the seam between two adults. So the rule isn't 'always agree' — that's not possible, and pretending to agree teaches dishonesty. The rule is: decide in private, present in public, and if you disagree in the moment, back each other up and revisit later. 'Dad and I will talk and get back to you' is a complete sentence. Then, later, actually talk. Couples who can't repair their parenting disagreements in private will keep having them in front of the child, and the child will start managing the marriage — which is a burden no child should carry. A family therapist's first move is often to make the parental subsystem strong enough to hold the boundary."
**Caption:** `#parentingteam #familytherapy #triunebiblicaluniversity` · **Pinned Q:** "Who did you go to when your parents disagreed?"

### 88 · Blended Families: The 3-Year Rule
**Hook:** "A blended family needs about three years to become a family. Most couples give it six months."
**Visual:** A staircase with photographs added one at a time to the wall; a dinner table with mismatched chairs; warm evening light.
**VO:** "Stepfamilies fail on a timeline problem, not a love problem. The couple expects instant cohesion; the children are grieving a family that no longer exists — even when they wanted the divorce. So: go slower than feels right. The biological parent disciplines; the stepparent builds relationship first and earns authority over time. Preserve space for the other household and never criticise it in front of the children, because children experience that as an attack on half of themselves. Rituals help more than rules — the Friday night thing, the Sunday breakfast. And expect loyalty binds: a child who feels disloyal for liking you will act it out. That's grief, not rejection. Give it years, not months."
**Caption:** `#stepfamily #blendedfamily #triunebiblicaluniversity` · **Pinned Q:** "What ritual helped your family blend?"

### 89 · Family Secrets and Loyalty
**Hook:** "Every family has a secret. The secret shapes the family whether or not it's told."
**Visual:** A closed drawer, a locked tin, an envelope behind a bookshelf; dust in a light beam; nothing opened.
**VO:** "Systemic theory treats secrets as structure, not morality. A secret organises the family: who knows, who doesn't, who must be protected from the truth, and what can't be said at dinner. Children feel the shape of a secret even when they don't know the content — and they often fill the gap with something worse, or with self-blame. The clinical question isn't 'should you tell?' It's 'what is this secret costing, and who is it protecting?' Some secrets are safe to hold — the details of a parent's past, a medical history not yet relevant. Others, especially those involving identity, parentage, or harm, tend to leak sideways for decades. A therapist works at the family's pace, not the therapist's conscience."
**Caption:** `#familysecrets #systemictherapy #triunebiblicaluniversity` · **Pinned Q:** "Do families do better with the truth?"

### 90 · Differentiation of Self
**Hook:** "The goal of family work isn't closeness. It's the ability to stay yourself while staying connected."
**Visual:** Two trees whose canopies touch but whose trunks stand apart; then a family dinner where one person says a hard thing calmly.
**VO:** "Bowen called it differentiation of self — the capacity to hold your own values, feelings, and convictions inside an emotional system, without either fusing into it or cutting yourself off from it. Low differentiation looks like two people who can't disagree without the relationship threatening to collapse, or one who leaves the room rather than be known. The mark of differentiation is that you can say 'I see it differently' and stay at the table — no attack, no exit. Families transmit this across generations, which is why an anxious family tends to produce anxious families. The good news: differentiation can be grown in adulthood, and family therapy is one of the places it grows."
**Caption:** `#bowen #differentiation #triunebiblicaluniversity` · **Pinned Q:** "Can you disagree with your family and stay close?"

### 91 · Triangulation: When Two People Recruit a Third
**Hook:** "If you're being pulled into someone else's conflict, you're in a triangle. Here's how to step out."
**Visual:** Two people at a table, a third seated slightly between them, then the third's chair moved out of line; overhead framing.
**VO:** "Triangulation is what two people do when their tension is too much to hold between them: they recruit a third to carry it. Parents who talk to the child about the marriage. An adult child who becomes the messenger between siblings. A therapist who is invited to be the referee. Triangles relieve pressure and prevent resolution, because the tension never gets worked out where it actually lives. The move out is not confrontation, it's re-positioning: 'I care about you both; I'm not going to carry messages.' Then, gently, direct the person back to the person. It's simple, it's slow, and it reliably lowers the temperature of a whole family system — including the therapist's own."
**Caption:** `#triangulation #familydynamics #triunebiblicaluniversity` · **Pinned Q:** "Which triangle are you currently standing in?"

### 92 · Enmeshment and Disengagement
**Hook:** "Two ways a family can fail to let a person be a person. Both are about boundaries."
**Visual:** A house where every door is open, then a house where every door is shut; then one door, ajar at the right angle.
**VO:** "Minuchin described family boundaries on a spectrum. At one end, enmeshment — so little boundary that one person's mood is everyone's mood, privacy is treated as betrayal, and no one can tell whose feeling is whose. At the other, disengagement — so much boundary that nobody knows what's happening to anybody, and support is available only in crisis. Both look different and hurt the same way: the individual never gets to be both separate and connected. The clinical task is the same in each direction — build a boundary that's permeable. Close enough to feel, separate enough to think. Families rarely need more love. They need a better structure for the love they already have."
**Caption:** `#enmeshment #familystructure #triunebiblicaluniversity` · **Pinned Q:** "Which direction does your family lean?"

### 93 · Externalise the Problem
**Hook:** "Stop asking what's wrong with the child. Ask what the worry does to the family."
**Visual:** A pencil sketch of a heavy shape on a chair beside a child — not a monster, just weight; then the shape drawn smaller.
**VO:** "Narrative therapy separates the person from the problem, linguistically and literally. Instead of 'he's an anxious child,' it's 'the anxiety has been visiting, and it's been telling him school is dangerous.' That shift isn't decoration. It changes identity: the child is not the problem, the child is in a relationship with a problem — and relationships can be renegotiated. So you ask about the problem's tactics: when does it show up, when does it lose, who has seen you beat it? Then you build a counter-story and let the family witness it. Externalising works with children because it hands them agency without requiring insight they don't developmentally have. And it works with adults for exactly the same reason."
**Caption:** `#narrativetherapy #externalising #triunebiblicaluniversity` · **Pinned Q:** "What would you name the problem, if it weren't you?"

### 94 · Conflict or Abuse? The Line That Changes the Plan
**Hook:** "Couples counseling can be harmful where there is abuse. Learn the line."
**Visual:** Two chairs in a room; one is moved deliberately out of the room and the door closed; a phone left on a table, available.
**VO:** "Conflict is mutual, cyclical, and both people have power to influence it. Abuse is not conflict: it's a pattern of control — coercion, intimidation, isolation, monitoring, financial restriction, threats — and it is not symmetrical. The clinical implications are serious. Conjoint sessions can escalate danger, because a partner may be punished later for what was said. So screen individually, every time, and ask directly about fear: 'Are you ever afraid of your partner?' A 'yes' changes the treatment plan entirely — separate sessions, safety planning, referral to a specialist domestic violence service. A therapist who treats coercion as a communication problem has misdiagnosed the situation and possibly increased the risk. This is core training, not an elective."
**Caption:** `#domesticviolence #clinicalsafety #triunebiblicaluniversity` · **Pinned Q:** "Do you know what you'd do if a client said yes?"

### 95 · Helping Children Through Divorce, Structurally
**Hook:** "Divorce doesn't damage children. Chronic conflict does. That's a solvable problem."
**Visual:** Two homes, two doorways, a child's bag moving between them; a calendar with two colours; steady, kind light.
**VO:** "Research is consistent: the level of conflict children are exposed to is the strongest predictor of their adjustment — more than the separation itself. So the structural rules matter. Never use the child as a messenger. Never ask them to choose sides or report on the other household. Keep routines identical across both homes where possible — bedtime, homework, rules — because predictability is the antidote to instability. And say the same sentence in both houses: 'You are loved by both of us, and this isn't your fault.' Parents who can hold a business-like, low-conflict relationship with each other give their children the single biggest protective factor available. That's a relational skill, and it can be taught."
**Caption:** `#divorce #coparenting #triunebiblicaluniversity` · **Pinned Q:** "What did your parents get right in a hard season?"

### 96 · Money Fights Are Never About Money (CRISIS-adjacent)
**Hook:** "The fight about the credit card is never about the credit card."
**Visual:** A bank statement on a table with a coffee ring, a calculator, two hands pulling it slightly; then hands still.
**VO:** "Money carries meaning: security, freedom, status, care, control, and the memory of what money was like in the house you grew up in. So when a couple fights about spending, they're usually fighting about safety or respect. Two questions get to it faster than any budget: 'What does money mean in the family you came from?' and 'What do you need to feel safe about our finances?' Then, structure: separate accounts for autonomy, joint for shared obligations, and a threshold above which you talk first. And always ask about debt honestly — hidden debt is a betrayal issue, not an accounting one, and it needs treating as such. Budget apps don't fix meaning. Conversation does."
**Caption:** `#moneyandmarriage #financialtherapy #triunebiblicaluniversity` · **Pinned Q:** "What did money mean in your childhood home?"

### 97 · Faith in the Room With a Couple
**Hook:** "When a couple's conflict is theological, a communication tool won't reach it."
**Visual:** Two people seated with a Bible closed between them on a table; then the same table with two open hands instead; soft window light.
**VO:** "Some couple conflicts are not about chores. They're about what marriage is for, how scripture is read, whether submission means what one partner says it means, how children should be raised, and what faithfulness requires. A therapist who skips that layer will keep treating symptoms. A therapist who takes a side has stopped being a therapist. The stance is curiosity with structure: what does each partner believe, where did that belief come from, and what is non-negotiable? Then look for the shared commitment underneath the disagreement — usually a fear of losing the other, dressed as doctrine. Integration means holding faith seriously enough to ask hard questions, and humbly enough not to answer them for the couple. That's the discipline our program trains."
**Caption:** `#faithandtherapy #coupleswork #triunebiblicaluniversity` · **Pinned Q:** "Can a couple disagree theologically and stay close?"

### 98 · Your First Session With a Couple
**Hook:** "Your first couple session has one job: make the cycle the enemy."
**Visual:** Two chairs angled toward each other, therapist's chair set back and to the side; a notepad face-down; neutral, balanced frame.
**VO:** "Structure it deliberately. Open by setting the frame: you're not a judge, you won't take sides, and you'll interrupt — because interrupting is what keeps a session from becoming a fight. Then ask each partner what happens, in behavioural detail: 'what does he do, and what do you do next?' You're mapping the sequence, not the character. Then reflect the cycle back to them as a shared pattern, and watch their posture change when the blame lifts. Screen individually for safety before session two. And end with one small experimental task, not a lecture. What you're doing in that first hour is establishing that the relationship is the client — not either person in it."
**Caption:** `#couplestherapy #clinicalskills #triunebiblicaluniversity` · **Pinned Q:** "What would you want a couple therapist to do first?"

### 99 · What an MFT Can Do That Others Can't
**Hook:** "One licence. Couples, families, individuals, children. Here's what that means in practice."
**Visual:** Four chairs in a room, one at a time occupied by different people — a couple, a family, a teenager, a single adult — same room, same lamp.
**VO:** "Marriage and family therapists are trained systemically, which means the unit of treatment is the relationship, not just the individual. In practice, that means an MFT can see a couple, a family, a parent and child, a sibling pair, or an individual — and can move between those configurations as the work requires, which is enormously useful when a child's symptom turns out to be a family issue. Training includes supervised hours across those modalities, plus a systemic lens on assessment, ethics, and culture. Scope varies by state, so check the board where you intend to practise. But the distinctive contribution is this: an MFT treats the space between people. That's where most human suffering actually happens."
**Caption:** `#mft #familytherapycareers #triunebiblicaluniversity` · **Pinned Q:** "Why treat the relationship rather than the person?"

### 100 · A Day in the Life of a Family Therapist
**Hook:** "A couple, a teenager, a grandmother, and a family that arrives with four people and leaves with a plan."
**Visual:** Montage: a waiting room with mismatched family members, a genogram on a whiteboard, a tissue box moved between rooms, an empty chair pushed back in at dusk.
**VO:** "Morning: a couple, twenty sessions in, who can now name their cycle before they're inside it. Midday: a fifteen-year-old who agreed to come for one session and stays for six. Afternoon: a family session where a grandmother says the thing nobody has said in thirty years, and everyone goes quiet. Then notes, a consultation call, and the walk to the car. Family therapy is loud, slow, unpredictable, and occasionally holy — you are in the room when a family decides to be different. If you've read this far down a list of a hundred, that's worth noticing. The question isn't whether you're interested. It's whether you're willing to be trained."
**Caption:** `#familytherapy #counselingcareers #triunebiblicaluniversity` · **Pinned Q:** "What would you want to say in a family session that's never been said?"

---

