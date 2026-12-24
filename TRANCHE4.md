# ContextCon Entry — Build Tranche 4 Record (Thu Dec 24, 2026)

**The two named cures, and the demo path walked end to end.**
Tranche 3's audit named this tranche's work: cure weakest point 2
(the follow proven only across sessions of one client) and prove
the union merge live on Meko. The road named Dec 29 – Jan 1 for
this tranche; it was pulled forward to Dec 24 on the keeper's word.
The full audit context stands in the house paper
`contextcon-tranche3-2026-12-21.md`; this file is the repo-side
record of what Tranche 4 built and ran.

## Cure 1 — the follow, across client implementations

`src/second_client.py` is a Meko client built on the **official MCP
Python SDK** (mcp 2.x, streamable HTTP) — a different codebase from
`src/meko_client.py`'s hand-rolled adapter, sharing no code with
it (an offline test pins the independence structurally: neither the
client nor the follow imports any entry module but second_client).

`src/second_client_follow.py` ran it live: **Agent D** — an agent
identity the datapack had never seen — opened a cold session through
the SDK, searched shared memory, found Mara's day-first decision in
its own words, and formed the day-first build instruction. First
standalone run: conversation `4b9f83036f8f5e80835cb034ab0f1ba7`; the
demo walk repeated it in conversation
`644f19fd959c738572b40d2906d8ab04`. The follow is now proven across
client implementations, not just sessions.

## Cure 2 — the union merge, live on Meko

`src/merge_live.py`: Agent A and Agent B opened parallel sessions
on the live datapack and each added a different fact as a private
candidate (A: "The garden notebook opens with the week's weather
before the task list." B: "Seed beds are watered in the evening,
never at midday."). Both live stores were pulled back, mapped into
local records, and unioned additions-only; the merged record was
written back whole as one knowledge document
(`whole-record-merged-tranche4.md`); Agent C — who wrote nothing —
re-read it and found both facts (first polling attempt). Nothing
was promoted: the merge governs what survives being carried; the
keeper's gate governs what becomes shared. Different laws, neither
bypassed.

Two live shapes the runs taught, cured in the open:
- `memory_get_all` rows carry their text inside `data` (a
  JSON-encoded string) and answer datapack-wide, naming each row's
  writer in `agent_id`; the merge's row mapping reads the shape and
  keeps each side to its own writer's rows (offline-tested).
- The upload verb answers `already_uploaded: true` with no URL when
  the same filename and content hash already stand in the knowledge
  base; the adapter now returns that reply as the success it is.
Honesty note: the two facts were first added during walk attempts
that failed later at the write-back stage; the completed walk
reused them by the script's designed idempotency and carried the
union, write-back, and re-read through. The receipts say "reused",
not "added", and so does this record.

## The demo path, walked end to end

`src/demo_walk.py` executed every beat the film and deck will
claim, in order, in one run — offline spine (round trip whole,
damage refused, carriage exact, local union lossless) → the gate
standing (the Tranche 2 promotion still stands in the shared
layer; this walk promoted nothing) → Agent B's cold follow (entry
client, conversation `b3f93a0bd66d64f742df130f2f2d28e6`) → Agent
D's cold follow (second client, separate process) → the witness,
citation-first, from real receipts → the live merge → the token
table. Receipts: `measurements/tranche4.json`.

The walk's token table (one counter, as always): A paste-plain
746 · B shorthand 298 (2.5×) · C whole search body **2,137**. C's
whole-body arm grows with the store — the datapack now holds
Tranche 3's and 4's additions, and the whole body carries them all;
Tranche 3's found-rows measure (C3, 187) stands as the narrowed
figure, and the README prints the method beside the numbers.

## Battery

Spine 12/12 · mock adapter 2/2 · Tranche 4 offline tests 3/3
(second-client independence, merge row mapping and union, fact
distinctness). All green after this tranche's code.

## Still owed (in order)

1. The portal-trace screenshots (a signed-in browser surface; the
   exhibit in `demo/TRACE-EXHIBIT.md` names the four slots). This
   build hand cannot run a browser; the item is flagged to the
   parent for a browser hand.
2. Tranche 5 — the telling: the film shot to `demo/VIDEO-CUT-PLAN.md`
   (which gains the second-client follow and the live merge as
   beats) and the deck built from `demo/DECK-SKELETON.md`, then
   the keeper's batched exact-text pass, the rehearsal submission,
   and the final submit on Jan 16 evening. Outlines stand in the
   house paper `contextcon-tranche-4-2026-12-24.md`.
