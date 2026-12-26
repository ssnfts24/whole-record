"""Render the submission deck — and its text, from one source.

Eleven slides for *Whole Record — One Memory, Carried Whole*
(Tranche 6 added the closing "What comes next" slide and the
title slide's proof line), built
from demo/DECK-SKELETON.md as amended by Tranche 4 (the live merge
on Slide 3, the second client on Slide 5, the walk's token table
on Slide 8) and struck in Tranche 5. Every claim names its
evidence on the slide itself; a claim with no evidence named does
not appear. Slide 6 carries the standing narrowing in the open:
the portal-trace screenshots stand owed, so the witness claims
the API receipts only.

This script is the deck's single source: it renders
demo/deck/slide-01..10.png (1920x1080), assembles
demo/whole-record-deck.pdf, and writes demo/DECK.md — the same
words as plain text for Aaron's batched exact-text pass (Touch 2).
Every word is DRAFT until that pass.

Usage:
  python3 src/make_deck.py
"""

from __future__ import annotations

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(__file__)
ROOT = os.path.join(HERE, "..")
SLIDE_DIR = os.path.join(ROOT, "demo", "deck")
PDF_OUT = os.path.join(ROOT, "demo", "whole-record-deck.pdf")
MD_OUT = os.path.join(ROOT, "demo", "DECK.md")
W, H = 1920, 1080

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
TITLE = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 66)
BIG = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 84)
BODY = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 37)
BODY_B = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 37)
SMALL = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 28)
MONO_SM = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSansMono.ttf"), 25)

BG = (12, 14, 18)
INK = (232, 236, 240)
MUTED = (150, 160, 175)
GOLD = (216, 178, 90)
RULE = (52, 58, 66)
MARGIN = 110

# Each slide: kicker, title, body blocks, evidence.
# A body block is ("p", text) a paragraph, ("b", text) a bullet,
# or ("q", text) a quoted line in gold.
SLIDES = [
    {
        "kicker": "ContextCon · Theme #1 — Shared Memory",
        "title": "Whole Record",
        "body": [
            ("p", "One Memory, Carried Whole."),
            ("p", "An agent's learning, kept whole, gated by its keeper, "
                  "and carried to every other agent — on Meko."),
            ("p", "Mara, the keeper, and Pell, her companion, are "
                  "synthetic — labelled here, as everywhere in this entry."),
            ("p", "Proven live on Meko, not staged: taught once, gated "
                  "by the keeper, followed cold by two different "
                  "clients. Every claim in this deck names its receipt."),
        ],
        "evidence": "Evidence: this repository — github.com/ssnfts24/whole-record",
    },
    {
        "kicker": "The problem",
        "title": "Every agent starts from zero",
        "body": [
            ("b", "A decision taught to one agent dies with its session."),
            ("b", "The next agent, handed the same task, starts from the "
                  "bare task. Struck as a control run for this entry, a "
                  "cold agent with nothing to search built Pell's home "
                  "screen opening on a menu — the default the day-first "
                  "decision exists to override."),
            ("b", "Before the keeper promoted the decision, a cold read "
                  "of the shared layer found it absent: unshared, a "
                  "learning is invisible."),
        ],
        "evidence": "Evidence: the control run, src/no_memory_run.py "
                    "(demo/film/control-run.log, conversation "
                    "6b7ab8f5b729fe7838f58b67a75f5c80, zero searches); "
                    "the gate-shut check, measurements/tranche2.json",
    },
    {
        "kicker": "The pattern",
        "title": "One record, carried whole",
        "body": [
            ("b", "One record, named sections. A learning stands as a "
                  "private candidate until the keeper's gate shares it."),
            ("b", "Copies merge additions-only — nothing overwritten, "
                  "ever. A damaged record is refused whole, its reason "
                  "named."),
            ("b", "Proven live, not only locally: two sessions added "
                  "different facts on Meko in parallel; the union was "
                  "written back whole as one document, and a third "
                  "agent re-read it and found both facts on the first "
                  "attempt."),
        ],
        "evidence": "Evidence: src/whole_record.py and its 12-test battery; "
                    "the live merge, measurements/film-run.json "
                    "(write-back conversation 3e089e4a16f640adccf57aaaac0e36a7, "
                    "re-read 7fd63b0d062c36f8b36a72f04c77cb01)",
    },
    {
        "kicker": "On Meko",
        "title": "The datapack is the record's home",
        "body": [
            ("b", "The datapack stands as shelves and junctions; the "
                  "shared library is knowledge documents, each with its "
                  "source named."),
            ("b", "Memories are private by default. memory_promote is "
                  "the keeper's gate — one-way, and recorded in the "
                  "datapack's traces."),
            ("b", "Traces are the record of the saying: who wrote it, "
                  "in which session, promoted when."),
        ],
        "evidence": "Evidence: the Tranche 2 live run, step by step in "
                    "TRANCHE2.md; datapack "
                    "eb4f934f-9924-468e-b2c0-cface9ed9515",
    },
    {
        "kicker": "The follow",
        "title": "Taught once. Followed cold.",
        "body": [
            ("b", "Agent B — a different client, a cold session, no "
                  "instruction repeated — searched the shared memory "
                  "first, found Mara's day-first decision, and built "
                  "the home screen day-first."),
            ("b", "Then the same follow was repeated by Agent D, a seat "
                  "the datapack had never seen, through a second client "
                  "implementation — the official MCP Python SDK."),
            ("q", "Two clients. One memory. Followed, never told."),
        ],
        "evidence": "Evidence: follow conversations 5c91becd5f4a5663abe9287b587a24cc "
                    "(Tranche 2), 69de8bfacaa742827a93f820b78276a7 (Agent B, the walk), "
                    "f6777c7c543d0089c3bdcb514777ce00 (Agent D, the SDK); "
                    "the 60-second capture, capture/follow-capture.mp4",
    },
    {
        "kicker": "The witness",
        "title": "“Why did it do that?” — answerable",
        "body": [
            ("p", "Agent C answers citation-first, from the receipts:"),
            ("q", "“Agent B built the home screen day-first because the "
                  "promoted memories carry Mara's day-first decision.”"),
            ("q", "“Those memories were written by agent-a in the teach "
                  "session, and became shared only when the keeper "
                  "promoted them.”"),
            ("q", "“In this walk, agent-b retrieved the decision cold by "
                  "context_search before acting, and agent-d — a seat "
                  "the datapack had never seen, speaking through the "
                  "official MCP SDK — retrieved it the same way.”"),
            ("p", "In the open: the matching screenshots from Meko's own "
                  "portal stand owed (demo/TRACE-EXHIBIT.md). This slide "
                  "claims the API receipts only, until those slots are "
                  "filled."),
        ],
        "evidence": "Evidence: the witness lines and their receipts, "
                    "measurements/film-run.json; the exhibit, "
                    "demo/TRACE-EXHIBIT.md (portal slots empty at this cut)",
    },
    {
        "kicker": "The library",
        "title": "The shared ground is real",
        "body": [
            ("b", "The library the agents draw on is provenance-screened "
                  "public-domain ground — not toy data written for the "
                  "demo."),
            ("b", "Every crossed item names its source. The screen's "
                  "refusals are published beside the crossings."),
        ],
        "evidence": "Evidence: PROVENANCE.md — 8 items crossed, 2 refused, "
                    "each with its source named",
    },
    {
        "kicker": "The numbers",
        "title": "Measured, losses included",
        "body": [
            ("b", "A — carry the record, pasted plain: 746 tokens."),
            ("b", "B — carry it shorthand: 298 tokens (2.5× fewer)."),
            ("b", "C — search, the whole body as returned: 2,137 tokens. "
                  "The body grows with the store; that growth is the "
                  "number's honesty, printed beside it."),
            ("b", "C3 — the decision-bearing rows alone: 187 tokens."),
            ("p", "One counter for every arm. Search as returned costs "
                  "more than paste — and nobody has to carry the record "
                  "at all."),
        ],
        "evidence": "Evidence: measurements/film-run.json (the walk's table); "
                    "measurements/tranche3.json (the C3 re-measure and its method)",
    },
    {
        "kicker": "Self-learning",
        "title": "The loop closes, verified",
        "body": [
            ("b", "One real shortfall on this datapack — searches that "
                  "found little — was named by Meko's own self-learning "
                  "surface."),
            ("b", "The gap was closed on the record, and the closure was "
                  "replay-verified against the same query: outcome "
                  "improved, best score 0.5584 → 0.568, two hits above "
                  "the mid band where the baseline stood lower."),
        ],
        "evidence": "Evidence: measurements/selflearning.json "
                    "(the verify outcome field)",
    },
    {
        "kicker": "The cost",
        "title": "A rounding error, by design",
        "body": [
            ("p", "The founding proof run's counted calls: 4 conversations, "
                  "2 messages, 9 memory adds, 1 promoted-layer listing, "
                  "1 promotion (2 memories), 1 context search, "
                  "8 knowledge uploads, 1 token-usage record."),
            ("p", "Against the free tier's lifetime allowances — 1,000 "
                  "conversation turns · 10,000 memory adds · 1,000 "
                  "context searches · 100 MB of knowledge storage — the "
                  "whole proof is a rounding error."),
            ("q", "One memory. Every agent. Nothing lost."),
        ],
        "evidence": "Evidence: the meter count, TRANCHE2.md "
                    "(counted from the run's own calls)",
    },
    {
        "kicker": "What comes next",
        "title": "From a miniature to a working tool",
        "body": [
            ("b", "This entry is the pattern at miniature size: one "
                  "decision, one keeper, one datapack. The pattern "
                  "itself is size-free — named sections, a keeper's "
                  "gate, additions-only union, refusal on damage."),
            ("b", "Next: a fleet of coding agents on one governed "
                  "record — project decisions taught once, promoted "
                  "by their keeper, followed cold by every new seat, "
                  "each answer traceable to who taught it."),
            ("b", "And the witness at production size: “why did the "
                  "agent do that?” answered from traces in under two "
                  "minutes, for any act the record carries."),
            ("q", "One memory. Every agent. Nothing lost."),
        ],
        "evidence": "Evidence: the pattern, src/whole_record.py; "
                    "the road, this deck — Slides 3, 5, and 6",
    },
]


def wrap_px(draw, text, font, max_px):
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


def render_slide(idx: int, slide: dict) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.text((MARGIN, 64), f"{idx} / {len(SLIDES)}", font=MONO_SM, fill=MUTED)
    draw.text((MARGIN, 100), slide["kicker"].upper(), font=SMALL, fill=GOLD)
    title_font = BIG if idx == 1 else TITLE
    draw.text((MARGIN, 150), slide["title"], font=title_font, fill=INK)
    draw.line([(MARGIN, 268), (W - MARGIN, 268)], fill=RULE, width=2)
    y = 306
    for kind, text in slide["body"]:
        if kind == "b":
            lines = wrap_px(draw, text, BODY, W - 2 * MARGIN - 44)
            draw.text((MARGIN, y + 4), "•", font=BODY_B, fill=GOLD)
            for ln in lines:
                draw.text((MARGIN + 44, y), ln, font=BODY, fill=INK)
                y += 50
            y += 20
        elif kind == "q":
            for ln in wrap_px(draw, text, BODY_B, W - 2 * MARGIN - 44):
                draw.text((MARGIN + 44, y), ln, font=BODY_B, fill=GOLD)
                y += 50
            y += 20
        else:
            for ln in wrap_px(draw, text, BODY, W - 2 * MARGIN):
                draw.text((MARGIN, y), ln, font=BODY, fill=INK)
                y += 50
            y += 20
    draw.line([(MARGIN, H - 128), (W - MARGIN, H - 128)], fill=RULE, width=2)
    ey = H - 108
    for ln in wrap_px(draw, slide["evidence"], MONO_SM, W - 2 * MARGIN):
        draw.text((MARGIN, ey), ln, font=MONO_SM, fill=MUTED)
        ey += 32
    return img


def write_md() -> None:
    out = ["# The deck — full text (DRAFT)",
           "",
           "**Deck:** *Whole Record — One Memory, Carried Whole*, "
           "11 slides, rendered by `src/make_deck.py` to "
           "`demo/deck/slide-01..11.png` and `demo/whole-record-deck.pdf`.",
           "Every word below is DRAFT until Aaron's batched exact-text "
           "pass (Touch 2). This file is generated from the same source "
           "as the slides; edit the script, not this file.",
           ""]
    for i, slide in enumerate(SLIDES, 1):
        out.append(f"## Slide {i} — {slide['title']}")
        out.append(f"*{slide['kicker']}*")
        out.append("")
        for kind, text in slide["body"]:
            out.append(f"- {text}" if kind == "b" else text)
            out.append("")
        out.append(f"*{slide['evidence']}*")
        out.append("")
    with open(MD_OUT, "w") as fh:
        fh.write("\n".join(out))


def main() -> int:
    os.makedirs(SLIDE_DIR, exist_ok=True)
    images = []
    for i, slide in enumerate(SLIDES, 1):
        img = render_slide(i, slide)
        img.save(os.path.join(SLIDE_DIR, f"slide-{i:02d}.png"))
        images.append(img)
    images[0].save(PDF_OUT, save_all=True,
                   append_images=[im.convert("RGB") for im in images[1:]],
                   resolution=150.0)
    write_md()
    print(f"wrote {len(images)} slides to {SLIDE_DIR}, {PDF_OUT}, {MD_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
