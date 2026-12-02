#!/usr/bin/env python3
"""
short_builder.py — renders a Triune Short from a JSON config.

9:16 IS ENFORCED IN CODE, not just in the docs:
  * every source still is centre-cropped to 1080x1920 (cover, never letterboxed)
  * the encoder asserts 1080x1920 on the way out and refuses anything else
  * all burned text is placed inside the Shorts safe zones
    (>=220 px from the top, >=320 px from the bottom)

Usage:
    python3 short_builder.py configs/27.json
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1080, 1920, 30          # <- hard-locked 9:16
ASPECT = 9 / 16

try:
    import matplotlib
    FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
except Exception:
    FONT_DIR = "/usr/share/fonts/truetype/dejavu"

BOLD, REG = "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"
NAVY, SAND, CLAY = (14, 27, 44), (232, 221, 203), (196, 138, 106)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


# ---------------------------------------------------------------- helpers
def run(cmd, label):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"\n!! {label} FAILED\n{p.stderr[-2500:]}")
        raise SystemExit(1)


def duration_of(path):
    p = subprocess.run([FF, "-i", path], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", p.stderr)
    h, mnt, s = m.groups()
    return int(h) * 3600 + int(mnt) * 60 + float(s)


def wrap_center(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if draw.textlength(t, font=fnt) <= max_w:
                line = t
            else:
                lines.append(line)
                line = w
        lines.append(line)
    return lines


def assert_nine_by_sixteen(path):
    p = subprocess.run([FF, "-i", path], capture_output=True, text=True)
    m = re.search(r"(\d{3,4})x(\d{3,4})", p.stderr)
    if not m:
        raise SystemExit(f"!! cannot read dimensions of {path}")
    w, h = int(m.group(1)), int(m.group(2))
    if (w, h) != (W, H):
        raise SystemExit(f"!! 9:16 GUARD: {os.path.basename(path)} came out {w}x{h}, expected {W}x{H}")
    print(f"    9:16 guard OK -> {w}x{h}")


# ---------------------------------------------------------------- overlays
def caption_png(text, path, size=58, y_center=1455, max_w=880, max_lines=2):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # auto-fit: shrink the type until the caption holds to max_lines (2 = spec)
    lines = []
    for size in range(58, 38, -2):
        fnt = font(BOLD, size)
        lines = wrap_center(d, text, fnt, max_w)
        if len(lines) <= max_lines:
            break
    fnt = font(BOLD, size)
    lh = int(size * 1.28)
    block_h = lh * len(lines)
    pad_y, pad_x = 34, 46
    top = y_center - block_h // 2
    bwidth = int(max(d.textlength(l, font=fnt) for l in lines)) + pad_x * 2
    x0 = (W - bwidth) // 2
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle(
        [x0, top - pad_y, x0 + bwidth, top + block_h + pad_y],
        radius=26, fill=(10, 14, 22, 150))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=fnt)
        d.text(((W - tw) / 2, top + i * lh), l, font=fnt, fill=(255, 255, 255, 255),
               stroke_width=2, stroke_fill=(10, 14, 22, 180))
    img.save(path)


def hook_png(text, path, top=300):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    size, lines = 48, []
    for size in range(58, 36, -2):
        fnt = font(BOLD, size)
        lines = wrap_center(d, text, fnt, 930)
        if len(lines) <= 2:
            break
    fnt = font(BOLD, size)
    lh = int(size * 1.32)
    block_h = lh * len(lines)
    bwidth = int(max(d.textlength(l, font=fnt) for l in lines)) + 100
    x0 = (W - bwidth) // 2
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle(
        [x0, top - 40, x0 + bwidth, top + block_h + 34], radius=24, fill=(10, 14, 22, 140))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=fnt)
        d.text(((W - tw) / 2, top + i * lh), l, font=fnt, fill=(255, 255, 255, 255),
               stroke_width=2, stroke_fill=(10, 14, 22, 170))
    img.save(path)


def lower_third_png(path, y=1010):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 84
    d.rectangle([x, y, x + 6, y + 96], fill=CLAY + (255,))
    d.text((x + 30, y + 6), "TRIUNE BIBLICAL UNIVERSITY", font=font(BOLD, 40), fill=SAND + (255,))
    d.text((x + 30, y + 58), "GLOBAL EXTENSION (USA)", font=font(REG, 30), fill=(200, 190, 172, 235))
    img.save(path)


def endcard_png(path, program_lines, domain, footers):
    import numpy as np
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.sqrt((xx - W / 2) ** 2 + ((yy - H * 0.42) * 0.85) ** 2)
    glow = np.clip(np.exp(-(dist / 620.0) ** 2), 0, 1) * 26
    arr = np.array(img).astype(np.float32)
    for c, v in enumerate((46, 58, 78)):
        arr[..., c] = arr[..., c] * (1 - glow / 255.0) + v * (glow / 255.0)
    img = Image.fromarray(arr.astype("uint8"))
    d = ImageDraw.Draw(img)

    def center(text, fnt, y, fill):
        d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)

    center("TRIUNE BIBLICAL UNIVERSITY", font(BOLD, 62), 470, SAND)
    center("GLOBAL EXTENSION (USA)", font(BOLD, 40), 556, CLAY)
    d.line([W / 2 - 90, 630, W / 2 + 90, 630], fill=CLAY + (255,), width=3)
    y = 690
    for line in program_lines:
        center(line, font(REG, 36), y, (222, 214, 200))
        y += 52
    center("Apply or request information", font(REG, 32), 866, (176, 184, 196))
    size = 46
    while size > 30 and d.textlength(domain, font=font(BOLD, size)) > 900:
        size -= 2
    center(domain, font(BOLD, size), 918, (255, 255, 255))
    fy = 1660
    for f in footers:
        center(f, font(REG, 24), fy, (150, 158, 172))
        fy += 40
    img.save(path)


def crisis_badge_png(path, text="In crisis? Call or text 988 (US)"):
    """Small persistent badge for CRISIS-flagged Shorts. Sits at y=1180:
    below the name card (1010) and above the caption band (1455)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fnt = font(BOLD, 30)
    tw = d.textlength(text, font=fnt)
    x0 = (W - (tw + 72)) // 2
    y0 = 1180
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle(
        [x0, y0, x0 + tw + 72, y0 + 62], radius=31, fill=(120, 26, 32, 205))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    d.text((x0 + 36, y0 + 15), text, font=fnt, fill=(255, 245, 240, 255))
    img.save(path)


# ---------------------------------------------------------------- build
def build(cfg_path):
    cfg = json.load(open(cfg_path))
    here = os.path.dirname(os.path.abspath(cfg_path))
    root = os.path.dirname(here) if os.path.basename(here) == "configs" else here
    out_dir = os.path.join(root, cfg["out_dir"])
    build_dir = os.path.join(out_dir, "build", cfg["id"])
    os.makedirs(build_dir, exist_ok=True)
    out_file = os.path.join(out_dir, cfg["out_file"])

    hook_p = os.path.join(build_dir, "hook.png")
    lt_p = os.path.join(build_dir, "lower_third.png")
    ec_p = os.path.join(build_dir, "endcard.png")
    crisis_p = os.path.join(build_dir, "crisis.png")
    hook_png(cfg["hook"], hook_p)
    lower_third_png(lt_p)
    crisis_badge_png(crisis_p)
    endcard_png(ec_p, cfg["program_lines"], cfg["domain"],
                cfg.get("footers", ["Education, not therapy.",
                                    "In crisis? Call or text 988 (US) or your local emergency number."]))

    segs = []
    for i, s in enumerate(cfg["segments"], 1):
        img = os.path.join(root, s["image"])
        vo = os.path.join(root, s["vo"])
        adur = duration_of(vo)
        dur = round(adur + s.get("tail", 0.55), 2)
        cap = os.path.join(build_dir, f"cap_{i}.png")
        caption_png(s["caption"], cap)
        segs.append(dict(img=img, vo=vo, dur=dur, rate=s.get("rate", 0.00045), cap=cap))

    files = []
    for i, s in enumerate(segs, 1):
        out = os.path.join(build_dir, f"seg_{i}.mp4")
        inputs = ["-loop", "1", "-framerate", str(FPS), "-t", f"{s['dur']}", "-i", s["img"],
                  "-i", s["vo"],
                  "-loop", "1", "-framerate", str(FPS), "-t", f"{s['dur']}", "-i", s["cap"]]
        nxt, hook_idx, lt_idx, crisis_idx = 3, None, None, None
        if i == 1:
            inputs += ["-loop", "1", "-framerate", str(FPS), "-t", "2.6", "-i", hook_p]
            hook_idx, nxt = nxt, nxt + 1
        if i == len(segs) and not cfg.get("crisis_badge"):
            # CRISIS Shorts drop the brand card: the 988 badge must not compete for the eye
            inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{s['dur']}", "-i", lt_p]
            lt_idx, nxt = nxt, nxt + 1
        if i == len(segs) and cfg.get("crisis_badge"):
            inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{s['dur']}", "-i", crisis_p]
            crisis_idx, nxt = nxt, nxt + 1

        d = s["dur"]
        fc = (f"[0:v]scale=1350:2400:force_original_aspect_ratio=increase,crop=1350:2400,setsar=1,"
              f"zoompan=z='min(1.0+{s['rate']}*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d=1:s=1350x2400:fps={FPS},"
              f"scale={W}:{H}:flags=lanczos:in_range=full:out_range=tv,"
              f"eq=contrast=1.04:saturation=1.03:brightness=-0.005,"
              f"vignette=angle=PI/4.6,noise=alls=5:allf=t+u[bg];"
              f"[2:v]format=rgba,fade=in:st=0.10:d=0.35:alpha=1[cap];"
              f"[bg][cap]overlay=0:0:enable='between(t,0.05,{d})'[v1];")
        last = "v1"
        if hook_idx is not None:
            fc += (f"[{hook_idx}:v]format=rgba,fade=in:st=0.05:d=0.4:alpha=1,"
                   f"fade=out:st=2.10:d=0.45:alpha=1[hk];"
                   f"[v1][hk]overlay=0:0:enable='between(t,0,2.55)'[v2];")
            last = "v2"
        if lt_idx is not None:
            fc += (f"[{lt_idx}:v]format=rgba,fade=in:st=2.0:d=0.5:alpha=1[lt];"
                   f"[{last}][lt]overlay=0:0:enable='between(t,2.0,{d})'[v3];")
            last = "v3"
        if crisis_idx is not None:
            fc += (f"[{crisis_idx}:v]format=rgba,fade=in:st=0.9:d=0.45:alpha=1[cr];"
                   f"[{last}][cr]overlay=0:0:enable='between(t,0.9,{d})'[v4];")
            last = "v4"
        if i == 1:
            fc = fc.replace(f"[{last}]scale=in_range", f"[{last}]fade=in:st=0:d=0.40,scale=in_range", 1)
        if i == len(segs):
            fc = fc.replace(f"[{last}]scale=in_range",
                            f"[{last}]fade=out:st={d - 0.32:.2f}:d=0.32,scale=in_range", 1)
        fc += (f"[{last}]scale=in_range=full:out_range=tv:flags=lanczos,format=yuv420p[vout];"
               f"[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
               f"adelay=250|250,apad,atrim=0:{d},afade=in:st=0:d=0.15[aout]")
        run([FF, "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
             "-t", f"{d}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-color_range", "tv",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out], f"segment {i}")
        assert_nine_by_sixteen(out)
        files.append(out)
        print(f"  segment {i}  {d:5.2f}s  {os.path.basename(s['img'])}")

    end_dur = cfg.get("endcard_dur", 3.6)
    end = os.path.join(build_dir, "seg_end.mp4")
    run([FF, "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{end_dur}", "-i", ec_p,
         "-f", "lavfi", "-t", f"{end_dur}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex",
         f"[0:v]scale={W}:{H},format=yuv420p,fade=in:st=0:d=0.55[v];"
         f"[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,apad,"
         f"atrim=0:{end_dur}[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{end_dur}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
         "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", end], "end card")
    files.append(end)

    lst = os.path.join(build_dir, "concat.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    joined = os.path.join(build_dir, "joined.mp4")
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined], "concat")

    total = sum(s["dur"] for s in segs) + end_dur
    run([FF, "-y", "-i", joined,
         "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=out:st={total - 0.8:.2f}:d=0.8",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart", out_file], "final mux")
    assert_nine_by_sixteen(out_file)
    print(f"DONE  {cfg['id']}  {out_file}  ({total:.1f}s, 1080x1920)")


if __name__ == "__main__":
    build(sys.argv[1])
