# ContextCon Entry — Build Tranche 3 Record (Mon Dec 21, 2026)

**Audit + owed items + presentation groundwork.** The full audit —
scores against the five judging weights, the three weakest points,
the honest odds — stands in the house paper
`contextcon-tranche3-2026-12-21.md`. This file is the repo-side
record of what Tranche 3 built, the blocker it met, and the runs
that closed it.

## The blocker — and its cure

Every live Meko call in this tranche's first sitting returned
`HTTP 401 invalid_token` — the key behind the registered connection
was not accepted by Meko (invalid, expired, or revoked). The Tranche
2 proof had run live hours earlier on the same code path; what
changed was the key, not the code. **The cure landed the same
evening:** a fresh, unrevoked API key entered once through the
connection's capture page, and the first live call answered. The
three live items then ran back-to-back; their verdicts stand below.

## Run record (Dec 21, 2026, after the cure)

- **C arm re-measured** (`measurements/tranche3.json`; Tranche 2's
  file untouched). A paste-plain 746 · B shorthand-carried 298
  (2.5× fewer) · C1 whole body, all sources, Tranche 2's method
  re-run **1,689** (the loss reproduces) · C2 whole body narrowed
  with `force_source="memory"` **1,468** (narrowing barely helps —
  the bulk rides per row) · C3 the found decision-bearing rows only
  **187** — 4.0× fewer than paste. One counter for every arm.
- **One self-learning gap closed** (`measurements/selflearning.json`).
  The datapack's open `add_context` to-do named six searches that
  found little; the top shortfall was the day-first query itself
  (partial match, best score 0.5584). A context memory drawn from
  the entry's own seed ground was added as a private candidate in
  Agent A's namespace — nothing promoted, the keeper's gate not
  bypassed. The `selflearning_verify` replay: **outcome "improved"**,
  best score 0.5584 → 0.5680, the new context memory the top hit.
  The band stayed "mid" — the gain is small and is printed as small.
- **The follow capture rendered** (`capture/follow-capture.mp4`,
  77,118 bytes, 17.5 s at the run's own pacing). One real cold
  follow, nothing else: fresh session `2c0c8de46eeaa9cf359a5962f4a1f8a2`,
  the search found the decision in its own words, Agent B formed the
  day-first build instruction. Held for the keeper's verdict;
  published nowhere.
- **Two script cures the live shapes forced, named in the open:**
  the search rows carry their text under the key `memory`, where
  `tranche3_measure.py` and `capture_follow.py` read only `text` /
  `content` — both now read `memory` too, method unchanged; and
  `selflearning_gap.py` took the status list's first to-do (a setup
  item already done) — it now takes the first *open* one and reads
  its step kind from the to-do's `id`, as the live server names it.

## Built in this tranche

- `src/meko_client.py` — `context_search` gains the documented
  `force_source` narrowing; `memory_search` added; all four
  self-learning verbs added (`selflearning_status`,
  `selflearning_shortfalls`, `selflearning_query_log`,
  `selflearning_verify`), shapes from Meko's MCP reference.
- `src/tranche3_measure.py` — the token table's C arm re-measured
  three ways (whole body all sources / whole body memory-only /
  found rows only), old measure kept in `measurements/tranche2.json`,
  the new one to land in `measurements/tranche3.json` when it runs.
- `src/selflearning_gap.py` — reads the datapack's self-learning
  to-dos, names one gap, closes an `add_context` gap with a context
  memory from the entry's own seed ground (a private candidate —
  the keeper's gate is not bypassed), and replay-verifies it.
  Other to-do kinds are named, not automated.
- `src/capture_follow.py` + `src/make_capture.py` — the 60-second
  capture of the cold follow: the follow run only (no re-teach, no
  re-promote), its stdout teed whole and rendered line-for-line to
  `capture/follow-capture.mp4`. A missed search prints its failure
  on screen and exits non-zero.
- `demo/TRACE-EXHIBIT.md` — the witness answer paired line-by-line
  with the Tranche 2 API receipts; the portal-trace capture slots
  named beside each line.
- `demo/VIDEO-CUT-PLAN.md` — the film's full cut plan (4:30 target,
  real runs only, the claim each shot carries).
- `demo/DECK-SKELETON.md` — 10 slides, every claim tied to a
  measured number or a live artefact.
- `README.md` — rewritten: the live proof leads; the token table
  prints its loss with its reason; stale pre-Tranche-2 lines removed.

## Still owed (in order)

1. ~~The credential cure, then one bench run~~ — **done**, see the
   run record above.
2. The portal-trace screenshots (a signed-in browser surface; the
   exhibit names the four slots).
3. Tranche 4's named cure: the cold follow repeated through a
   second, independent MCP client, and the union-merge beat proven
   live on Meko.
