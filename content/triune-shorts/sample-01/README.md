# SAMPLE SHORT #01 — "The First 1,000 Days Are Not a Countdown"
### TRIUNE BIBLICAL UNIVERSITY — GLOBAL EXTENSION (USA)

**Deliverable:** [`TRIUNE-Shorts-01-First-1000-Days.mp4`](TRIUNE-Shorts-01-First-1000-Days.mp4) — 46.1 s, 1080×1920, 30 fps, H.264 / AAC.
**Thumbnail / poster frame:** [`poster.jpg`](poster.jpg)

This is Short **01** from [`../01-children-adolescent.md`](../01-children-adolescent.md), built
end to end so the whole pipeline can be judged — not just described.

---

## 1. What this sample proves

| Element | Delivered | Notes |
|---|---|---|
| Aspect / resolution | 1080 × 1920 (9:16) | Uploads cleanly as a Short |
| Runtime | 46.1 s | Inside the 60 s cap; inside the 38–55 s target |
| Voiceover | Synthesised, one voice, 5 segments | Read pace ≈ 150 wpm, warm/educational |
| Captions | Burned in, sentence level, safe zones respected | 2 lines max, all text ≥ 220 px from top / ≥ 320 px from bottom |
| Hook | 0–2.5 s, upper third | "The first five years matter more than you think." |
| Name card | 34.5 s lower third | Series signature from the playbook |
| End card | 42.5–46.1 s | Wordmark + program + CTA (**tbuglobalextensionusa.com**) + 988 disclaimer |
| Audio | −16.1 LUFS integrated, true peak −1.5 dBFS | Meets the spec in `../README.md` |
| Colour | TV range, warm documentary grade, film grain, vignette | Guarded against the washy JPEG-range look |

---

## 2. Shot list (as built)

| # | Time | Shot | VO line | Caption |
|---|---|---|---|---|
| 1 | 0.00 – 6.70 | Toddler's hand gripping an adult finger, kitchen table, morning light | "Neuroscience calls it serve and return. A baby babbles, you answer." | *Neuroscience calls it "serve and return."* |
| 2 | 6.70 – 16.80 | Parent and baby on the kitchen floor, at eye level | "A baby points, you look. Every time an adult responds to a child's bid for attention, connections in the brain get stronger." | *Every time you respond, the brain gets stronger.* |
| 3 | 16.80 – 22.25 | Toddler pointing out of a window, adult crouched beside | "Not flashcards. Not apps. Attention." | *Not flashcards. Not apps. Attention.* |
| 4 | 22.25 – 32.45 | Tired parent and six-year-old drawing at dusk | "You don't need to be a perfect parent. Research on good enough caregiving is clear. You need to be a responsive one, most of the time." | *You don't need to be perfect. Responsive, most of the time.* |
| 5 | 32.45 – 42.45 | Parent and twelve-year-old walking away down a tree-lined path | "That's the skill our students learn to teach families. Small, repeated, ordinary moments. That's where a person is built." | *Small, repeated, ordinary moments.* |
| — | 42.45 – 46.05 | End card (navy) | — | CTA + disclaimer |

Every shot uses the same palette, one consistent (implied) family, and only slow push-ins —
no whip pans, no zoom snaps, per the channel style in `../README.md`.

---

## 3. Source assets

```
shots/   shot1_hand.jpg  shot2_floor.jpg  shot3_point.jpg  shot4_table.jpg  shot5_walk.jpg
vo/      vo1.mp3 … vo5.mp3          (one clip per shot, so captions stay in sync by construction)
build_sample_01.py                  (the whole pipeline, reproducible)
```

Rebuild from scratch:

```bash
python3 -m venv .venv && .venv/bin/pip install pillow imageio-ffmpeg   # from repo root
cd content/triune-shorts/sample-01 && ~/.venv/bin/python build_sample_01.py
```

The script renders the caption/hook/lower-third/end-card PNGs, does the Ken Burns moves,
burns the overlays, concatenates, loudness-normalises and muxes to the final MP4. Change
`SEGMENTS` at the top to retime anything; each entry is (image, VO, duration, zoom rate, caption).

---

## 4. Honest gaps — what a real production adds

1. **Music bed.** This cut is VO-only by choice (it reads as premium documentary), but the
   playbook spec calls for a soft piano/pad at −22 LUFS under the voice. Add it before publishing.
2. **Stills, not footage.** These are generated stills with camera moves. Real b-roll from a
   shoot — or AI video (Veo/Sora/Runway) using the prompts in the playbook — would add
   motion inside each shot. The shot list here is exactly what you'd hand a director.
3. **Program title still needs confirming.** The enrollment link is live and correct —
   **tbuglobalextensionusa.com** — but the degree name
   "M.A. in Children & Adolescent Psychology / Counseling" is still my working label. Confirm
   the awarded title and any accreditation wording with the Registrar before publishing.
4. **Series sting.** The 3-note audio signature on the end card isn't in yet.
5. **Accessibility.** Burned captions are in, but no SRT sidecar is exported — YouTube's
   auto-captions will compete with the burned text. Upload the VO transcript as the caption track.

---

## 5. Reusing this for the other 99

The pipeline is program-agnostic. For any Short in the pack:

1. Take the **Hook**, **Visual**, and **VO** lines from the playbook entry.
2. Generate or shoot 3–5 stills from the Visual prompt (9:16, warm documentary realism).
3. Split the VO at sentence boundaries — one clip per shot — so captions sync automatically.
4. Edit `SEGMENTS` and the `HOOK` string, point the end card at the right program, rerun.

Shorts **02, 04, 12, 27, 29, 33, 51, 54, 79, 82** are the recommended next ten: strongest
hooks, single-subject setups, no child actors required.
