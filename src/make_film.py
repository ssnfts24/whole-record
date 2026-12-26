"""Render the submission film: the demo path, from its own runs.

*Whole Record — One Memory, Carried Whole* (target ~4:00, hard
limit 4:59). Every frame is drawn from a receipt this repo holds:

  Shot 1–2  the recorded Tranche 2 run (measurements/tranche2.json)
            — the teach and the keeper's gate, word for word from
            its log;
  Shot 3    the standalone follow capture's own log
            (capture/follow-run.log, Dec 21) — the same run the
            60-second capture renders for Aaron's Touch 1 verdict;
  Shot 3i   the control run, struck for this film
            (demo/film/control-run.log) — the same task, no search;
  Shot 3b   Agent D's follow through the official MCP SDK, from the
            film walk's receipts (measurements/film-run.json),
            its lines as src/second_client_follow.py prints them;
  Shot 4    Agent C's witness lines, from the same walk;
  Shot 5    the live merge: the walk's spine line plus the merge
            receipts' recital, as src/merge_live.py prints them;
  Shot 6    the walk's token table (measurements/film-run.json)
            with Tranche 3's found-rows arm beside it.

Nothing is staged that did not happen, and nothing is shortened:
terminal lines wrap, they are never cut. The portal-trace
screenshots (demo/TRACE-EXHIBIT.md) stand owed at this cut, so
Shot 4 carries the narrowing on screen, in the open: the witness
rests on the API receipts only. All captions are DRAFT from
demo/DEMO-SCRIPT.md, awaiting Aaron's exact-text pass (Touch 2);
Shot 3 stands at the edge of Touch 1 — if the capture's verdict
goes against it, Shot 3 is re-struck from a fresh run and this
film is re-rendered.

Output: demo/whole-record-film.mp4 (1280x720, h264).

Usage:
  python3 src/make_film.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(__file__)
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "demo", "whole-record-film.mp4")
W, H = 1280, 720

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
MONO = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSansMono.ttf"), 25)
MONO_B = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf"), 25)
SANS = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 30)
SANS_B = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 44)
SANS_BIG = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 58)
SANS_SM = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 24)

BG = (12, 14, 18)
INK = (232, 236, 240)
MUTED = (150, 160, 175)
GOLD = (216, 178, 90)
LINE_H = 34
MARGIN = 48
CAPTION_TOP = 622


def wrap(line: str, max_chars: int = 70) -> list[str]:
    out = []
    while len(line) > max_chars:
        cut = line.rfind(" ", 0, max_chars)
        if cut <= 0:
            cut = max_chars
        out.append(line[:cut])
        line = line[cut:].lstrip()
    out.append(line)
    return out


def wrap_px(draw: ImageDraw.ImageDraw, text: str, font, max_px: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_px:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# A frame is (image, hold_seconds). Scenes append frames in order.
FRAMES: list[tuple[Image.Image, float]] = []


def terminal(header: str, shown: list[str], caption: str | None) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.text((MARGIN, 26), header, font=MONO_B, fill=GOLD)
    draw.line([(MARGIN, 66), (W - MARGIN, 66)], fill=(52, 58, 66), width=2)
    y = 84
    for ln in shown[-14:]:
        draw.text((MARGIN, y), ln, font=MONO, fill=INK)
        y += LINE_H
    if caption:
        draw.rectangle([(0, CAPTION_TOP), (W, H)], fill=(20, 23, 29))
        cy = CAPTION_TOP + 14
        for ln in wrap_px(draw, caption, SANS_SM, W - 2 * MARGIN)[:2]:
            draw.text((MARGIN, cy), ln, font=SANS_SM, fill=(240, 226, 190))
            cy += 30
    return img


def card(lines: list[tuple[str, object, tuple]], hold: float) -> None:
    """lines: (text, font, fill). One centred card, one frame."""
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    heights = []
    for text, font, _ in lines:
        wrapped = wrap_px(draw, text, font, W - 2 * MARGIN)
        heights.append(len(wrapped) * int(font.size * 1.35))
    total = sum(heights) + 18 * (len(lines) - 1)
    y = (H - total) // 2
    for (text, font, fill), h in zip(lines, heights):
        for ln in wrap_px(draw, text, font, W - 2 * MARGIN):
            tw = draw.textlength(ln, font=font)
            draw.text(((W - tw) / 2, y), ln, font=font, fill=fill)
            y += int(font.size * 1.35)
        y += 18
    FRAMES.append((img, hold))


def term_scene(header: str, beats: list[tuple[str, float]],
               caption: str | None) -> None:
    """Cumulative terminal: each beat adds its line(s), then holds."""
    shown: list[str] = []
    for text, hold in beats:
        shown.extend(wrap(text))
        FRAMES.append((terminal(header, list(shown), caption), hold))


def load_json(rel: str):
    with open(os.path.join(ROOT, rel)) as fh:
        return json.load(fh)


def load_lines(rel: str) -> list[str]:
    with open(os.path.join(ROOT, rel)) as fh:
        return [ln.rstrip("\n") for ln in fh if ln.strip()]


def main() -> int:
    t2 = load_json("measurements/tranche2.json")
    t3 = load_json("measurements/tranche3.json")
    walk = load_json("measurements/film-run.json")
    follow_log = load_lines("capture/follow-run.log")
    control_log = load_lines("demo/film/control-run.log")
    walk_log = load_lines("demo/film/walk-run.log")
    t2log = t2["log"]

    # --- Shot 0: cold open -------------------------------------------
    card([("WHOLE RECORD", SANS_BIG, INK),
          ("One Memory, Carried Whole", SANS, GOLD),
          ("A ContextCon entry · Team Codex of Reality", SANS_SM, MUTED)], 4)
    card([("Every agent starts from zero.", SANS_B, INK),
          ("Yesterday, Mara taught one of them something. "
           "Watch the other one know it.", SANS, MUTED)], 10)

    # --- Shot 1: teach once (recorded Tranche 2 run) ------------------
    beats = [(t2log[0], 2.0)]
    beats += [(ln, 1.3) for ln in t2log[1:10]]           # the seeding
    beats += [(t2log[10], 6.0)]                          # the teach
    term_scene("SHOT 1 — TEACH ONCE · the recorded Tranche 2 run · Dec 21, 2026",
               beats, "A learning is not shared because an agent wrote it down.")

    # --- Shot 2: the keeper's gate (recorded Tranche 2 run) -----------
    term_scene("SHOT 2 — THE KEEPER'S GATE · the recorded Tranche 2 run",
               [(t2log[11], 5.0), (t2log[12], 7.0)],
               "Nothing becomes shared until the keeper says so. "
               "And the saying is recorded.")

    # --- Shot 3: the follow (the standalone capture run) --------------
    beats = [(ln, 2.5) for ln in follow_log[:-1]]
    beats.append((follow_log[-1], 7.0))
    term_scene("SHOT 3 — THE FOLLOW · Agent B · the standalone capture run · Dec 21, 2026",
               beats, "A different agent. A cold start. Nobody told it.")

    # --- Shot 3i: the control (struck for this film) ------------------
    beats = [(ln, 2.4) for ln in control_log[:-1]]
    beats.append((control_log[-1], 5.0))
    term_scene("SHOT 3i — THE CONTROL · the same task, no search · struck for this film",
               beats, "The same task, with nothing behind it: "
                      "the build opens on a menu.")

    # --- Shot 3b: the follow again, through the second client ---------
    d = walk["follow_second_client"]
    term_scene("SHOT 3b — THE FOLLOW, AGAIN · Agent D · the official MCP SDK · "
               "the demo walk, struck for this film",
               [("AGENT D — the official SDK client. A cold session. "
                 "A seat the datapack has never seen.", 5.0),
                (f"Session opened: {d['conversation_id']}", 4.0),
                (f"Found: {d['found_row']}", 7.0),
                (f"Agent D builds: {d['instruction']}", 6.0),
                ("Taught once, by another agent, in another client. "
                 "Followed cold, in this one.", 5.0)],
               "Followed, never told — in two different clients.")

    # --- Shot 4: the witness ------------------------------------------
    term_scene("SHOT 4 — THE WITNESS · Agent C · citation-first, from the walk's receipts",
               [(ln, 12.0) for ln in walk["witness"]],
               "Why did it do that? The record can answer.")
    card([("THE WITNESS, IN THE OPEN", SANS_B, GOLD),
          ("The witness rests on this repo's API receipts.", SANS, INK),
          ("The matching screenshots from Meko's own portal "
           "(demo/TRACE-EXHIBIT.md) stand owed at this cut.", SANS, MUTED),
          ("No witness line is shown against a portal trace "
           "until its slot is filled.", SANS, MUTED)], 12)

    # --- Shot 5: carried whole (the live merge) ------------------------
    mg = walk["merge_live"]
    beats = [(walk_log[1], 6.0),
             (f"Parallel adds: A added {mg['added']['agent-a']}; "
              f"B added {mg['added']['agent-b']}", 5.0),
             ("The union, read back whole:", 2.0)]
    beats += [(ln, 1.1) for ln in mg["recital"]]
    beats += [(f"Written back as {mg['writeback']['filename']}; Agent C "
               f"re-read found both facts "
               f"(attempt {mg['reread']['attempts']}).", 6.0),
              ("note: the two facts first stood from an earlier walk; "
               "this run reused them by the script's designed "
               "idempotency, and the receipts say so.", 6.0),
              ("Two sessions, two facts. Unioned, carried back, "
               "re-read. Nothing lost, nothing overwritten.", 5.0)]
    term_scene("SHOT 5 — CARRIED WHOLE · the live merge, on Meko · the demo walk",
               beats, "Nothing lost. Nothing overwritten. "
                      "And a damaged record is refused, whole.")

    # --- Shot 6: the numbers -------------------------------------------
    tt = walk["token_table"]
    c3 = t3["table"]["C3_search_memory_only_found_rows"]
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.text((MARGIN, 26), "SHOT 6 — THE NUMBERS · measured, losses included",
              font=MONO_B, fill=GOLD)
    draw.line([(MARGIN, 66), (W - MARGIN, 66)], fill=(52, 58, 66), width=2)
    rows = [
        ("A — carry the record, pasted plain",
         f"{tt['A_paste_plain']['est_tokens']} tokens"),
        ("B — carry it shorthand",
         f"{tt['B_paste_shorthand']['est_tokens']} tokens  (2.5x fewer)"),
        ("C — search, the whole body as returned",
         f"{tt['C_context_search']['est_tokens']} tokens  (grows with the store)"),
        ("C3 — the decision-bearing rows alone",
         f"{c3['est_tokens']} tokens"),
    ]
    y = 120
    for label, value in rows:
        draw.text((MARGIN, y), label, font=SANS, fill=INK)
        draw.text((MARGIN, y + 44), value, font=MONO_B, fill=GOLD)
        y += 108
    for ln in wrap_px(draw, "One counter for every arm (src/token_table.py). "
                            "Search as returned costs more than paste — and "
                            "nobody has to carry the record at all.",
                      SANS_SM, W - 2 * MARGIN):
        draw.text((MARGIN, y + 6), ln, font=SANS_SM, fill=MUTED)
        y += 32
    FRAMES.append((img, 16))

    # --- Close ----------------------------------------------------------
    card([("One memory. Every agent. Nothing lost.", SANS_B, INK),
          ("What comes next: a fleet of coding agents on one governed "
           "record — taught once, followed cold, every act answerable "
           "from the traces.", SANS, MUTED),
          ("github.com/ssnfts24/whole-record", SANS, GOLD),
          ("Mara and Pell are synthetic — a keeper and her companion, "
           "invented for this entry.", SANS_SM, MUTED),
          ("Every caption in this film is DRAFT, awaiting the keeper's "
           "exact-text pass.", SANS_SM, MUTED)], 14)

    # --- Encode (concat demuxer, one file per held frame) ---------------
    frames_dir = tempfile.mkdtemp(prefix="film-frames-")
    list_path = os.path.join(frames_dir, "list.txt")
    total = 0.0
    with open(list_path, "w") as fh:
        for i, (img, hold) in enumerate(FRAMES):
            name = f"f{i:04d}.png"
            img.save(os.path.join(frames_dir, name))
            fh.write(f"file '{name}'\nduration {hold}\n")
            total += hold
        fh.write(f"file 'f{len(FRAMES) - 1:04d}.png'\n")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-movflags", "+faststart", OUT],
        check=True, capture_output=True)
    print(f"wrote {OUT} ({total:.0f}s of held frames, {len(FRAMES)} frames)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
