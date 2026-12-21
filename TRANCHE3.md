# ContextCon Entry — Build Tranche 3 Record (Mon Dec 21, 2026)

**Audit + owed items + presentation groundwork.** The full audit —
scores against the five judging weights, the three weakest points,
the honest odds — stands in the house paper
`contextcon-tranche3-2026-12-21.md`. This file is the repo-side
record of what Tranche 3 built and what it could not run.

## The blocker

Every live Meko call in this tranche returned `HTTP 401
invalid_token` — the key behind the registered connection is not
accepted by Meko (invalid, expired, or revoked). The Tranche 2 proof
ran live hours earlier on the same code path; what changed since is
the key, not the code. The cure is a fresh, unrevoked API key
entered once through the connection's capture page. Until then the
three live items below are **built, compiled, and blocked** — their
scripts are in this commit, their run verdicts are this paragraph,
and no number in this repo quotes a run that did not happen.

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

1. The credential cure, then one bench run: `tranche3_measure.py`,
   `selflearning_gap.py --close`, `capture_follow.py` +
   `make_capture.py` — back-to-back, under an hour.
2. The portal-trace screenshots (a signed-in browser surface; the
   exhibit names the four slots).
3. Tranche 4's named cure: the cold follow repeated through a
   second, independent MCP client, and the union-merge beat proven
   live on Meko.
