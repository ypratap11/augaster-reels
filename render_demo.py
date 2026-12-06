#!/usr/bin/env python3
"""Narrated 1920x1080 terminal demo video from demo.json (Augaster brand, Kokoro voice).

Usage:
  python3 render_demo.py demos/<slug>/demo.json --voice kokoro:af_heart

demo.json:
  {"title": "...", "tag": "CLAUDE FOR YOUR TEAM", "window": "orders-service — claude",
   "scenes": [
     {"kind": "card", "label": "...", "title": "...", "bullets": ["..."], "narration": "..."},
     {"kind": "terminal", "label": "TEST 1", "title": "...", "bullets": ["..."],
      "lines": [["prompt", "text"], ["tool", "..."], ["out", "..."], ["block", "..."], ["ok", "..."], ["say", "..."]],
      "narration": "..."}
   ]}

Terminal lines are replayed from real Claude Code runs (stream-json transcripts); this script only draws them.
Writes demo.mp4, thumbnail.png and captions.srt next to demo.json.
"""
import argparse
import json
import os
import subprocess
import textwrap

from PIL import Image, ImageDraw, ImageFont

import render_reel as rr

W, H, FPS = 1920, 1080, 30
B = rr.BRAND
DEJAVU = "/usr/share/fonts/truetype/dejavu"
F_MONO = ImageFont.truetype(os.path.join(DEJAVU, "DejaVuSansMono.ttf"), 25)
F_MONO_B = ImageFont.truetype(os.path.join(DEJAVU, "DejaVuSansMono-Bold.ttf"), 25)
F_HEAD = rr.font("Black", 34)
F_TAG = rr.font("Bold", 28)
F_LABEL = rr.font("Bold", 28)
F_TITLE = rr.font("ExtraBold", 54)
F_BULLET = rr.font("Medium", 32)
F_CARD_TITLE = rr.font("Black", 92)
F_CARD_BULLET = rr.font("SemiBold", 42)
F_CAP = rr.font("SemiBold", 34)

COLORS = {"prompt": B["accent"], "tool": B["muted"], "out": (205, 210, 230), "say": B["text"],
          "block": (244, 114, 114), "ok": (126, 222, 156), "dim": (120, 125, 160)}
PREFIX = {"prompt": "> ", "tool": "⏺ ", "block": "✗ ", "ok": "✓ ", "say": "", "out": "  ", "dim": "  "}
PAD_START, PAD_END = 0.35, 0.75

TERM = (60, 140, 1190, 930)          # x0, y0, x1, y1
SIDE_X = 1250
LINE_H = 36


def gradient():
    bg = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        f = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(B["bg_top"][i] * (1 - f) + B["bg_bottom"][i] * f) for i in range(3)))
    return bg


def header(d, tag):
    d.polygon(rr.star_points(86, 70, 40), fill=B["accent"])
    d.text((120, 50), "AUGASTER", font=F_HEAD, fill=B["text"])
    x = 120 + d.textlength("AUGASTER  ", font=F_HEAD)
    d.text((x, 55), tag, font=F_TAG, fill=B["accent"])


def wrap_terminal(lines):
    """Expand (kind, text) into display rows that fit the terminal width."""
    cw = F_MONO.getlength("M")
    cols = int((TERM[2] - TERM[0] - 60) / cw)
    rows = []  # (line_index, kind, text, is_first_row)
    for i, (kind, text) in enumerate(lines):
        first = True
        for para in text.split("\n"):
            for r in textwrap.wrap(para, cols - 2, subsequent_indent="  ") or [""]:
                rows.append((i, kind, (PREFIX[kind] if first else "  ") + r, first))
                first = False
    return rows


def draw_terminal(d, scene, t, dur, window):
    x0, y0, x1, y1 = TERM
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(9, 11, 30), outline=(60, 66, 110), width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 46], radius=18, fill=(26, 30, 62))
    d.rectangle([x0, y0 + 30, x1, y0 + 46], fill=(26, 30, 62))
    for k, c in enumerate([(244, 114, 114), (227, 178, 92), (126, 222, 156)]):
        d.ellipse([x0 + 22 + k * 28, y0 + 15, x0 + 38 + k * 28, y0 + 31], fill=c)
    d.text((x0 + 130, y0 + 11), window, font=F_MONO, fill=B["muted"])

    lines = scene["lines"]
    n = len(lines)
    # Line i appears at an even pace across the first 80% of the narration; the prompt types out.
    span = max(dur - PAD_START - PAD_END, 1.0) * 0.8
    appear = [PAD_START + span * i / max(n, 1) for i in range(n)]
    visible = [r for r in wrap_terminal(lines) if t >= appear[r[0]]]
    max_rows = (y1 - y0 - 80) // LINE_H
    visible = visible[-max_rows:]
    y = y0 + 66
    for idx, kind, text, first in visible:
        shown = text
        if kind == "prompt":
            chars = int((t - appear[idx]) * 45) + 2
            shown = text[:chars]
        f = F_MONO_B if kind in ("prompt", "block") else F_MONO
        d.text((x0 + 30, y), shown, font=f, fill=COLORS[kind])
        y += LINE_H
    if int(t * 2) % 2 == 0:  # blinking cursor
        d.rectangle([x0 + 30, y + 4, x0 + 44, y + 30], fill=B["accent"])


def draw_side(d, scene, alpha_t):
    y = 170
    d.text((SIDE_X, y), scene.get("label", ""), font=F_LABEL, fill=B["accent"])
    y += 56
    for line in rr.wrap(d, scene["title"], F_TITLE, W - SIDE_X - 70):
        d.text((SIDE_X, y), line, font=F_TITLE, fill=B["text"])
        y += 66
    y += 30
    for b in scene.get("bullets", []):
        d.ellipse([SIDE_X, y + 14, SIDE_X + 12, y + 26], fill=B["accent"])
        for k, line in enumerate(rr.wrap(d, b, F_BULLET, W - SIDE_X - 100)):
            d.text((SIDE_X + 30, y), line, font=F_BULLET, fill=(215, 218, 235))
            y += 42
        y += 18


def draw_card(d, scene):
    y = 250
    if scene.get("label"):
        lw = d.textlength(scene["label"], font=F_LABEL)
        d.text(((W - lw) / 2, y), scene["label"], font=F_LABEL, fill=B["accent"])
        y += 70
    for line in rr.wrap(d, scene["title"], F_CARD_TITLE, W - 300):
        lw = d.textlength(line, font=F_CARD_TITLE)
        d.text(((W - lw) / 2, y), line, font=F_CARD_TITLE, fill=B["text"])
        y += 108
    y += 40
    for b in scene.get("bullets", []):
        lw = d.textlength(b, font=F_CARD_BULLET)
        d.text(((W - lw) / 2, y), b, font=F_CARD_BULLET, fill=(215, 218, 235))
        y += 64


def draw_caption(d, text):
    if not text:
        return
    lines = rr.wrap(d, text, F_CAP, W - 400)[:2]
    y = 1020 - 46 * len(lines)
    for line in lines:
        lw = d.textlength(line, font=F_CAP)
        d.rounded_rectangle([(W - lw) / 2 - 18, y - 6, (W + lw) / 2 + 18, y + 42], radius=10, fill=(5, 6, 20))
        d.text(((W - lw) / 2, y), line, font=F_CAP, fill=B["text"])
        y += 46


def caption_chunks(narration, start, voice_dur):
    words = narration.split()
    chunks = [" ".join(words[i:i + 9]) for i in range(0, len(words), 9)]
    total = sum(len(c.split()) for c in chunks)
    out, t = [], start
    for c in chunks:
        d = voice_dur * len(c.split()) / total
        out.append((t, t + d, c))
        t += d
    return out


def srt_time(s):
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int((sec % 1) * 1000):03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("demo")
    ap.add_argument("--voice", default="kokoro:af_heart")
    args = ap.parse_args()
    demo = json.load(open(args.demo, encoding="utf-8"))
    outdir = os.path.dirname(os.path.abspath(args.demo))
    work = os.path.join(outdir, "_work")
    os.makedirs(work, exist_ok=True)

    # Narration: one padded clip per scene, then concatenated.
    timeline, clips, t0 = [], [], 0.0
    for i, s in enumerate(demo["scenes"]):
        raw, padded = os.path.join(work, f"s{i}_raw.wav"), os.path.join(work, f"s{i}.wav")
        rr.tts(s["narration"], args.voice, raw)
        voice_dur = rr.wav_duration(raw)
        rr.pad_wav(raw, padded, PAD_START, PAD_END)
        dur = rr.wav_duration(padded)
        timeline.append({"scene": s, "start": t0, "dur": dur,
                         "caps": caption_chunks(s["narration"], t0 + PAD_START, voice_dur)})
        clips.append(padded)
        t0 += dur
    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{c}'\n" for c in clips)
    narration = os.path.join(work, "narration.wav")
    rr.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", narration])
    total = t0

    with open(os.path.join(outdir, "captions.srt"), "w", encoding="utf-8") as f:
        n = 1
        for seg in timeline:
            for a, b, c in seg["caps"]:
                f.write(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{c}\n\n")
                n += 1

    bg = gradient()
    out = os.path.join(outdir, "demo.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", narration,
                            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
                           stdin=subprocess.PIPE)
    thumb_done, previewed = False, set()
    for fno in range(int(total * FPS)):
        t = fno / FPS
        seg = next(s for s in reversed(timeline) if t >= s["start"])
        local = t - seg["start"]
        frame = bg.copy()
        d = ImageDraw.Draw(frame)
        header(d, demo.get("tag", ""))
        sc = seg["scene"]
        if sc["kind"] == "card":
            draw_card(d, sc)
        else:
            draw_terminal(d, sc, local, seg["dur"], demo.get("window", "claude"))
            draw_side(d, sc, local)
        cap = next((c for a, b, c in seg["caps"] if a <= t < b), "")
        draw_caption(d, cap)
        if not thumb_done and sc["kind"] == "card" and local > 1.0:
            frame.save(os.path.join(outdir, "thumbnail.png"))
            thumb_done = True
        si = timeline.index(seg)
        if si not in previewed and local >= seg["dur"] * 0.85:
            os.makedirs(os.path.join(outdir, "preview"), exist_ok=True)
            frame.save(os.path.join(outdir, "preview", f"scene-{si + 1}.png"))
            previewed.add(si)
        enc.stdin.write(frame.tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg encode failed")
    print(f"Wrote {out} ({total:.1f}s)")


if __name__ == "__main__":
    main()
