# Tranche 6 — the presentation, raised (Dec 26, 2026)

On the keeper's word — "as good as possible, then better" — the
standing package was measured against the field's bar and raised
part by part. The bar, researched fresh: the hackathon's own
rubric (Use of Meko 30 · Impact 25 · Technical 20 · Innovation
15 · Presentation 10), a standing competitor's judges'-path
README (Kumbuka, Challenge 3), and winning-demo practice (hook
inside 15 seconds, one person's problem first, the demo at half
the runtime, impact quantified, the criteria's own words, what
comes next at the close). The evidence underneath did not
change; nothing in this tranche adds a claim.

## What was raised

- **Film** (`src/make_film.py`, re-rendered): the title card
  halved (8s → 4s) so the hook — "Every agent starts from zero" —
  is fully on screen at 4 seconds, inside the 15-second bar;
  padded holds trimmed (the gate's second line 9s → 7s, the
  numbers table 20s → 16s); the closing card gained a
  what-comes-next line. Runtime 4:15.5 → 4:03. Verified by eye
  from extracted frames (hook at 0:06, close card whole).
  New sha256:
  `2d27d8d596c430756430602313836ebf5c5b0c687e477a968c6a4fa59220cade`
  (2,423,617 bytes).
- **Deck** (`src/make_deck.py`, re-rendered): the title slide
  gained its proof line ("Proven live on Meko, not staged…"), and
  an eleventh slide closes the deck — "From a miniature to a
  working tool," the what-comes-next the practice bar names.
  1,034 words over 11 slides. New sha256:
  `ba60202ad4c11106f8a3d014286b68eeff8b7fcae30cf968689bf1db1c2f791d`
  (1,584,411 bytes, 11 pages).
- **README**: a five-minute judges' path ("For judges — five
  minutes, no keys needed"), a section mapping the entry to the
  judging criteria in the criteria's own words, and a limits
  section. The battery instructions now reproduce the full 17
  tests exactly (plain discovery loads only the spine file; the
  other two suites run as scripts).
- **Portal description**: rewritten to the raised standard —
  person and problem first, the criteria's words named, the
  numbers with their losses. It stands as draft in the
  submission paper's raise section, under the same exact-text
  pass as every other word.

## Confessed, not cured

- Meko's **artifacts** are not used, and no **Postgres** dataset
  is blended into the context; the README's criteria map says
  both in the open. The datapack on Meko is the context whole.
- The film is **silent** — no voice tool stands on the bench
  that struck it, and a robotic narration would lower it. The
  raise tightened the picture instead.
- The **portal-trace screenshots** still stand owed
  (`demo/TRACE-EXHIBIT.md`); the witness claims the API receipts
  only, on the film's and deck's faces as before.
- The standalone follow capture renders 17.5 seconds for the run
  the papers call 60-second (the name is the run's; the render is
  time-compressed). Shot 3's re-strike road, if the keeper's
  verdict goes against the capture, is `src/capture_follow.py` →
  `src/make_capture.py` → `src/make_film.py` — Shot 3 alone.

## Proof, re-run over the raised tree

- Battery: **17/17 green** — spine 12/12 (`unittest discover`),
  mock adapter 2/2, Tranche 4 tests 3/3, each run as the README
  now prints.
- `src/demo_record.py` reads the record back whole (exit 0).
- `src/mites_measure.py` re-ran clean; its regenerated
  Tranche 1 figures drift slightly from the frozen receipt
  (paste 1,060 vs 1,080) because the demo record has grown since
  Tranche 1 — the frozen receipt stands untouched, as every old
  measure does here.
- The live demo walk was **not** re-run in this tranche: it
  stands on Tranche 4's receipts, and re-running it needs the
  Meko key through the registered connection. The Jan 16
  rehearsal re-runs it live before anything is submitted.

Every word added or changed in this tranche is DRAFT, awaiting
the keeper's batched exact-text pass.
