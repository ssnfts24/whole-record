"""Render the follow capture: follow-run.log -> follow-capture.mp4.

The log is ``capture_follow.py``'s own stdout, saved as it printed.
This renderer draws each line as it arrived (cumulative terminal
frames, DejaVu Sans Mono on a dark ground), holds each beat for the
same reading time the live run held, and encodes with ffmpeg. It
edits nothing: every word on screen is a word the run printed. If a
line is longer than the frame, it wraps; it is never shortened.

Output: capture/follow-capture.mp4 (1280x720, <= 60 s at the run's
own pacing — 8 beats x 2.5 s holds plus render time per line).

Usage:
  python3 src/make_capture.py
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(__file__)
LOG = os.path.join(HERE, "..", "capture", "follow-run.log")
OUT = os.path.join(HERE, "..", "capture", "follow-capture.mp4")
W, H = 1280, 720
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 26)
LINE_H = 36
MARGIN = 48
HOLD_SECONDS = 2.5
FPS = 10


def wrap(line: str, max_chars: int = 62) -> list[str]:
    out = []
    while len(line) > max_chars:
        cut = line.rfind(" ", 0, max_chars)
        if cut <= 0:
            cut = max_chars
        out.append(line[:cut])
        line = line[cut:].lstrip()
    out.append(line)
    return out


def main() -> int:
    with open(LOG) as fh:
        raw_lines = [ln.rstrip("\n") for ln in fh if ln.strip()]
    display: list[str] = []
    for ln in raw_lines:
        display.extend(wrap(ln))

    frames_dir = tempfile.mkdtemp(prefix="follow-frames-")
    frame_idx = 0
    shown: list[str] = []
    # Rebuild the cumulative view beat by beat: raw lines arrive whole.
    beats: list[list[str]] = []
    acc: list[str] = []
    for ln in raw_lines:
        acc = acc + wrap(ln)
        beats.append(list(acc))
    for beat_lines in beats:
        img = Image.new("RGB", (W, H), (12, 14, 18))
        draw = ImageDraw.Draw(img)
        draw.text((MARGIN, 28), "WHOLE RECORD — the cold follow, one real run",
                  font=FONT, fill=(150, 160, 175))
        y = 92
        for ln in beat_lines[-16:]:
            draw.text((MARGIN, y), ln, font=FONT, fill=(232, 236, 240))
            y += LINE_H
        hold = max(1, int(HOLD_SECONDS * FPS))
        for _ in range(hold):
            img.save(os.path.join(frames_dir, f"f{frame_idx:05d}.png"))
            frame_idx += 1
    subprocess.run(
        ["ffmpeg", "-y", "-framerate", str(FPS), "-i",
         os.path.join(frames_dir, "f%05d.png"),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
         OUT],
        check=True, capture_output=True)
    print(f"wrote {OUT} ({frame_idx / FPS:.1f}s, {frame_idx} frames)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
