#!/usr/bin/env python3
"""
Builds the sample Short #01 — "The First 1,000 Days Are Not a Countdown"
Triune Biblical University · Global Extension (USA)

Pipeline: stills + VO -> Ken Burns segments -> burned captions/hook/lower-third/end card
-> concat -> loudness-normalised 1080x1920 / 30fps / H.264 MP4.

Run:  python3 build_sample_01.py            (from this directory)
Deps: pillow, imageio-ffmpeg  (see ../../README.md for setup)
"""
import os, subprocess, textwrap, json
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1080, 1920, 30

BUILD = os.path.join(HERE, "build")
OUT = os.path.join(HERE, "TRIUNE-Shorts-01-First-1000-Days.mp4")

NAVY = (14, 27, 44)
SAND = (232, 221, 203)
CLAY = (196, 138, 106)

FONT_DIR = "/home/user/sma/.venv/lib/python3.11/site-packages/matplotlib/mpl-data/fonts/ttf"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"

# ---------------------------------------------------------------- shot timing
# (image, vo, segment duration in s, zoom rate, caption text)
SEGMENTS = [
    ("shots/shot1_hand.jpg",  "vo/vo1.mp3", 6.70, 0.00045,
     'Neuroscience calls it\n"serve and return."'),
    ("shots/shot2_floor.jpg", "vo/vo2.mp3", 10.10, 0.00040,
     "Every time you respond,\nthe brain gets stronger."),
    ("shots/shot3_point.jpg", "vo/vo3.mp3", 5.45, 0.00065,
     "Not flashcards. Not apps.\nAttention."),
    ("shots/shot4_table.jpg", "vo/vo4.mp3", 10.20, 0.00040,
     "You don't need to be perfect.\nResponsive, most of the time."),
    ("shots/shot5_walk.jpg",  "vo/vo5.mp3", 10.00, 0.00040,
     "Small, repeated,\nordinary moments."),
]
HOOK = "The first five years\nmatter more than you think."
ENDCARD_DUR = 3.60
VO_DELAY_MS = 250          # breath before the first word of each segment

os.makedirs(BUILD, exist_ok=True)


# ---------------------------------------------------------------- overlay art
def wrap_center(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        words, line = para.split(), ""
        for w in words:
            t = (line + " " + w).strip()
            if draw.textlength(t, font=fnt) <= max_w:
                line = t
            else:
                lines.append(line)
                line = w
        lines.append(line)
    return lines


def caption_png(text, path, size=58, y_center=1455, max_w=880):
    """Bottom-third caption on a soft band. Kept above the 320px UI safe zone."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fnt = font(BOLD, size)
    lines = wrap_center(d, text, fnt, max_w)
    lh = int(size * 1.28)
    block_h = lh * len(lines)
    pad_y, pad_x = 34, 46
    top = y_center - block_h // 2

    widths = [d.textlength(l, font=fnt) for l in lines]
    bwidth = int(max(widths)) + pad_x * 2
    x0 = (W - bwidth) // 2
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.rounded_rectangle([x0, top - pad_y, x0 + bwidth, top + block_h + pad_y],
                         radius=26, fill=(10, 14, 22, 150))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=fnt)
        d.text(((W - tw) / 2, top + i * lh), l, font=fnt, fill=(255, 255, 255, 255),
               stroke_width=2, stroke_fill=(10, 14, 22, 180))
    img.save(path)


def hook_png(path):
    """Upper-third hook. Sits inside the top safe zone (y >= 220)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    size, lines = 48, []
    for size in range(58, 36, -2):          # shrink until it fits two lines
        fnt = font(BOLD, size)
        lines = wrap_center(d, HOOK, fnt, 930)
        if len(lines) <= 2:
            break
    fnt = font(BOLD, size)
    lh = int(size * 1.32)
    top = 300
    block_h = lh * len(lines)
    widths = [d.textlength(l, font=fnt) for l in lines]
    bwidth = int(max(widths)) + 100
    x0 = (W - bwidth) // 2
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle(
        [x0, top - 40, x0 + bwidth, top + block_h + 34], radius=24,
        fill=(10, 14, 22, 140))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=fnt)
        d.text(((W - tw) / 2, top + i * lh), l, font=fnt, fill=(255, 255, 255, 255),
               stroke_width=2, stroke_fill=(10, 14, 22, 170))
    img.save(path)


def lower_third_png(path):
    """Name card, left-aligned, appears once in the final segment."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x, y = 84, 1010
    f1, f2 = font(BOLD, 40), font(REG, 30)
    d.rectangle([x, y, x + 6, y + 96], fill=CLAY + (255,))
    d.text((x + 30, y + 6), "TRIUNE BIBLICAL UNIVERSITY", font=f1, fill=SAND + (255,))
    d.text((x + 30, y + 58), "GLOBAL EXTENSION (USA)", font=f2, fill=(200, 190, 172, 235))
    img.save(path)


def endcard_png(path):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # smooth radial glow (numpy gradient — no visible banding/edge)
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.sqrt((xx - W / 2) ** 2 + ((yy - H * 0.42) * 0.85) ** 2)
    glow = np.clip(np.exp(-(dist / 620.0) ** 2), 0, 1) * 26
    arr = np.array(img).astype(np.float32)
    for c, v in enumerate((46, 58, 78)):
        arr[..., c] = arr[..., c] * (1 - glow / 255.0) + v * (glow / 255.0)
    img = Image.fromarray(arr.astype("uint8"))
    d = ImageDraw.Draw(img)
    f_kicker = font(REG, 30)
    f_word = font(BOLD, 62)
    f_word2 = font(BOLD, 40)
    f_prog = font(REG, 36)
    f_cta = font(BOLD, 44)
    f_small = font(REG, 24)

    def center(text, fnt, y, fill):
        tw = d.textlength(text, font=fnt)
        d.text(((W - tw) / 2, y), text, font=fnt, fill=fill)

    center("TRIUNE BIBLICAL UNIVERSITY", f_word, 470, SAND)
    center("GLOBAL EXTENSION (USA)", f_word2, 556, CLAY)
    d.line([W / 2 - 90, 630, W / 2 + 90, 630], fill=CLAY + (255,), width=3)
    center("M.A. in Children & Adolescent", f_prog, 690, (222, 214, 200))
    center("Psychology / Counseling", f_prog, 742, (222, 214, 200))
    DOMAIN = "tbuglobalextensionusa.com"
    center("Apply or request information", font(REG, 32), 866, (176, 184, 196))
    dsize = 46
    while dsize > 30 and d.textlength(DOMAIN, font=font(BOLD, dsize)) > 900:
        dsize -= 2
    center(DOMAIN, font(BOLD, dsize), 918, (255, 255, 255))
    center("Education, not therapy.", f_small, 1660, (150, 158, 172))
    center("In crisis? Call or text 988 (US) or your local emergency number.", f_small, 1700, (150, 158, 172))
    img.save(path)


def run(cmd, label):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"\n!! {label} FAILED\n{p.stderr[-3000:]}")
        raise SystemExit(1)
    return p


# ---------------------------------------------------------------- build
def build():
    caption_png("", os.path.join(BUILD, "cap_blank.png"))  # sanity
    lower_third_png(os.path.join(BUILD, "lower_third.png"))
    hook_png(os.path.join(BUILD, "hook.png"))
    endcard_png(os.path.join(BUILD, "endcard.png"))

    caps = []
    for i, (_, _, dur, _, text) in enumerate(SEGMENTS, 1):
        p = os.path.join(BUILD, f"cap_{i}.png")
        caption_png(text, p)
        caps.append(p)

    seg_files = []
    for i, (img, vo, dur, rate, _) in enumerate(SEGMENTS, 1):
        out = os.path.join(BUILD, f"seg_{i}.mp4")
        inputs = ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", os.path.join(HERE, img),
                  "-i", os.path.join(HERE, vo),
                  "-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", caps[i - 1]]
        # input indices: 0 shot, 1 vo, 2 caption, then optional overlays in order
        next_idx = 3
        hook_idx = lt_idx = None
        if i == 1:
            inputs += ["-loop", "1", "-framerate", str(FPS), "-t", "2.6",
                       "-i", os.path.join(BUILD, "hook.png")]
            hook_idx = next_idx
            next_idx += 1
        if i == len(SEGMENTS):
            inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}",
                       "-i", os.path.join(BUILD, "lower_third.png")]
            lt_idx = next_idx
            next_idx += 1

        frames = int(round(dur * FPS))
        fc = (
            f"[0:v]scale=1350:2400:force_original_aspect_ratio=increase,crop=1350:2400,setsar=1,"
            f"zoompan=z='min(1.0+{rate}*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d=1:s=1350x2400:fps={FPS},"
            f"scale={W}:{H}:flags=lanczos:in_range=full:out_range=tv,"
            f"eq=contrast=1.04:saturation=1.03:brightness=-0.005,"
            f"vignette=angle=PI/4.6,"
            f"noise=alls=5:allf=t+u[bg];"
            f"[2:v]format=rgba,fade=in:st=0.10:d=0.35:alpha=1[cap];"
            f"[bg][cap]overlay=0:0:enable='between(t,0.05,{dur})'[v1];"
        )
        last = "v1"
        if hook_idx is not None:
            fc += (f"[{hook_idx}:v]format=rgba,fade=in:st=0.05:d=0.4:alpha=1,"
                   f"fade=out:st=2.10:d=0.45:alpha=1[hook];"
                   f"[v1][hook]overlay=0:0:enable='between(t,0,2.55)'[v2];")
            last = "v2"
        if lt_idx is not None:
            fc += (f"[{lt_idx}:v]format=rgba,fade=in:st=2.0:d=0.5:alpha=1[lt];"
                   f"[{last}][lt]overlay=0:0:enable='between(t,2.0,{dur})'[v3];")
            last = "v3"
        if i == 1:
            fc = fc.replace(f"[{last}]scale=in_range",
                            f"[{last}]fade=in:st=0:d=0.40,scale=in_range", 1)
        if i == len(SEGMENTS):
            fc = fc.replace(f"[{last}]scale=in_range",
                            f"[{last}]fade=out:st={dur-0.32:.2f}:d=0.32,scale=in_range", 1)
        fc += (f"[{last}]scale=in_range=full:out_range=tv:flags=lanczos,"
               f"format=yuv420p[vout];")
        fc += (f"[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
               f"adelay={VO_DELAY_MS}|{VO_DELAY_MS},apad,atrim=0:{dur},"
               f"afade=in:st=0:d=0.15[aout]")

        run([FF, "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
             "-t", f"{dur}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k",
             "-ar", "48000", out], f"segment {i}")
        seg_files.append(out)
        print(f"  segment {i} built ({dur}s)")

    # end card -------------------------------------------------------------
    end = os.path.join(BUILD, "seg_end.mp4")
    fc = (f"[0:v]scale={W}:{H},format=yuv420p,fade=in:st=0:d=0.55[v];"
          f"[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
          f"apad,atrim=0:{ENDCARD_DUR}[a]")
    run([FF, "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{ENDCARD_DUR}",
         "-i", os.path.join(BUILD, "endcard.png"),
         "-f", "lavfi", "-t", f"{ENDCARD_DUR}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{ENDCARD_DUR}",
         "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", end], "end card")
    seg_files.append(end)

    lst = os.path.join(BUILD, "concat.txt")
    with open(lst, "w") as f:
        for s in seg_files:
            f.write(f"file '{s}'\n")
    joined = os.path.join(BUILD, "joined.mp4")
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined], "concat")

    # final: loudness normalise + fade out ---------------------------------
    total = sum(s[2] for s in SEGMENTS) + ENDCARD_DUR
    run([FF, "-y", "-i", joined,
         "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=out:st={total-0.8:.2f}:d=0.8",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart",
         OUT], "final mux")
    print("\nDONE ->", OUT, f"({total:.1f}s)")


if __name__ == "__main__":
    build()
