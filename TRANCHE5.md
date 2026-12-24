# Tranche 5 — the film and the deck, struck

**Struck:** Thu Dec 24, 2026, on Aaron's surge word ("fill the
field"). Tranche 4's road named this work Tranche 5a/5b, after
Touch 1; the surge pulled the striking forward, and the film is
built to the edge of that verdict, as recorded below. Nothing
submitted. Hard deadline **Jan 17, 2027, 11:59 PM PT**; target
**Jan 16 evening**. Aaron's touches stand at three: the capture
verdict (Touch 1), the batched exact-text pass (Touch 2), the
final go (Touch 3).

## The film

`demo/whole-record-film.mp4` — 4:16, 1280×720, h264, rendered by
`src/make_film.py` in the house renderer idiom (each line drawn as
it arrived, cumulative terminal frames, captions leading). Every
frame is drawn from a receipt this repo holds; nothing is staged
that did not happen, and terminal lines wrap — they are never cut:

- **Shots 1–2** — the teach and the keeper's gate, word for word
  from the recorded Tranche 2 run's log (`measurements/tranche2.json`),
  labelled on screen as the recorded run. (The proof is not re-run
  for the camera: its gate check would now fail by design, the
  decision already standing shared.)
- **Shot 3** — the follow, from the standalone capture's own log
  (`capture/follow-run.log`, Dec 21): the same run the 60-second
  capture renders. **This shot stands at the edge of Touch 1.** If
  Aaron's verdict on the capture goes against it, Shot 3 is
  re-struck from a fresh `capture_follow.py` run and the film is
  re-rendered; nothing else in the film depends on that verdict.
- **Shot 3i** — the control, struck new for this film:
  `src/no_memory_run.py` ran the same task in a cold session with
  zero searches (conversation `6b7ab8f5b729fe7838f58b67a75f5c80`;
  log and receipt in `demo/film/`). Until this run, the drift claim
  rested on the decision's own wording; it now rests on a receipt
  whose trace shows the absence of any search.
- **Shots 3b, 4, 5, 6** — a fresh demo walk, struck for the camera
  (`demo/film/walk-run.log`; receipts copied to
  `measurements/film-run.json`; the walk also refreshed
  `measurements/tranche4.json`, its designed receipt file — the
  Dec 24 morning walk's receipts stand in Tranche 4's paper and in
  git at `8b76f9a`). All beats passed: Agent B followed cold
  (conversation `69de8bfacaa742827a93f820b78276a7`); Agent D
  followed through the official SDK (`f6777c7c543d0089c3bdcb514777ce00`);
  the witness answered citation-first; the live merge wrote back
  whole (`3e089e4a16f640adccf57aaaac0e36a7`) and Agent C re-read
  both facts on attempt 1 (`7fd63b0d062c36f8b36a72f04c77cb01`); the
  token table re-measured at A 746 · B 298 (2.5×) · C whole-body
  2,137 — the same figures as the morning walk, the store's growth
  notwithstanding.
- **Shot 4's narrowing, on screen:** the portal-trace screenshots
  (`demo/TRACE-EXHIBIT.md`) stand owed — a signed-in browser hand
  fills them; this bench cannot. The film shows no witness line
  against a portal trace; a card states the narrowing in the open,
  and the witness rests on the API receipts only.

All captions are the DEMO-SCRIPT drafts; every word is DRAFT until
Touch 2.

## The deck

`demo/whole-record-deck.pdf` + `demo/deck/slide-01..10.png`,
rendered by `src/make_deck.py`, which also writes `demo/DECK.md`
— the same words as plain text for the exact-text pass. The
skeleton's three Tranche 4 amendments are folded in: the live
merge as Slide 3's additions-only evidence, the second client on
Slide 5, and the walk's token table on Slide 8 with its method
printed beside it (whole body 2,137 and why it grew; found rows
187). Slide 2's evidence is the struck control run plus the
gate-shut receipt. Slide 6 carries the portal narrowing on the
slide itself. Slide 10's meter is the Tranche 2 founding run's
counted calls, as its evidence line names. All words DRAFT until
Touch 2.

## What remains

| # | Item | Owner / gate |
|---|---|---|
| 1 | Portal-trace screenshots — the four slots in `demo/TRACE-EXHIBIT.md` | Browser hand (parent routes) |
| 2 | Touch 1 — Aaron's verdict on the 60-second capture; a verdict against it re-strikes Shot 3 only | Aaron |
| 3 | Touch 2 — the batched exact-text pass: deck words (`demo/DECK.md`) + film captions (`demo/DEMO-SCRIPT.md`), one sitting | Aaron |
| 4 | Jan 16 — rehearsal submission (every field, every link live-checked), then final submit Jan 16 evening | Build hand; submit on Aaron's word |
| 5 | Touch 3 — Aaron's final go on the submission as it stands | Aaron |
| 6 | Jan 17 — pure buffer before the 11:59 PM PT deadline | — |
