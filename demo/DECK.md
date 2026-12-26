# The deck — full text (DRAFT)

**Deck:** *Whole Record — One Memory, Carried Whole*, 11 slides, rendered by `src/make_deck.py` to `demo/deck/slide-01..11.png` and `demo/whole-record-deck.pdf`.
Every word below is DRAFT until Aaron's batched exact-text pass (Touch 2). This file is generated from the same source as the slides; edit the script, not this file.

## Slide 1 — Whole Record
*ContextCon · Theme #1 — Shared Memory*

One Memory, Carried Whole.

An agent's learning, kept whole, gated by its keeper, and carried to every other agent — on Meko.

Mara, the keeper, and Pell, her companion, are synthetic — labelled here, as everywhere in this entry.

Proven live on Meko, not staged: taught once, gated by the keeper, followed cold by two different clients. Every claim in this deck names its receipt.

*Evidence: this repository — github.com/ssnfts24/whole-record*

## Slide 2 — Every agent starts from zero
*The problem*

- A decision taught to one agent dies with its session.

- The next agent, handed the same task, starts from the bare task. Struck as a control run for this entry, a cold agent with nothing to search built Pell's home screen opening on a menu — the default the day-first decision exists to override.

- Before the keeper promoted the decision, a cold read of the shared layer found it absent: unshared, a learning is invisible.

*Evidence: the control run, src/no_memory_run.py (demo/film/control-run.log, conversation 6b7ab8f5b729fe7838f58b67a75f5c80, zero searches); the gate-shut check, measurements/tranche2.json*

## Slide 3 — One record, carried whole
*The pattern*

- One record, named sections. A learning stands as a private candidate until the keeper's gate shares it.

- Copies merge additions-only — nothing overwritten, ever. A damaged record is refused whole, its reason named.

- Proven live, not only locally: two sessions added different facts on Meko in parallel; the union was written back whole as one document, and a third agent re-read it and found both facts on the first attempt.

*Evidence: src/whole_record.py and its 12-test battery; the live merge, measurements/film-run.json (write-back conversation 3e089e4a16f640adccf57aaaac0e36a7, re-read 7fd63b0d062c36f8b36a72f04c77cb01)*

## Slide 4 — The datapack is the record's home
*On Meko*

- The datapack stands as shelves and junctions; the shared library is knowledge documents, each with its source named.

- Memories are private by default. memory_promote is the keeper's gate — one-way, and recorded in the datapack's traces.

- Traces are the record of the saying: who wrote it, in which session, promoted when.

*Evidence: the Tranche 2 live run, step by step in TRANCHE2.md; datapack eb4f934f-9924-468e-b2c0-cface9ed9515*

## Slide 5 — Taught once. Followed cold.
*The follow*

- Agent B — a different client, a cold session, no instruction repeated — searched the shared memory first, found Mara's day-first decision, and built the home screen day-first.

- Then the same follow was repeated by Agent D, a seat the datapack had never seen, through a second client implementation — the official MCP Python SDK.

Two clients. One memory. Followed, never told.

*Evidence: follow conversations 5c91becd5f4a5663abe9287b587a24cc (Tranche 2), 69de8bfacaa742827a93f820b78276a7 (Agent B, the walk), f6777c7c543d0089c3bdcb514777ce00 (Agent D, the SDK); the 60-second capture, capture/follow-capture.mp4*

## Slide 6 — “Why did it do that?” — answerable
*The witness*

Agent C answers citation-first, from the receipts:

“Agent B built the home screen day-first because the promoted memories carry Mara's day-first decision.”

“Those memories were written by agent-a in the teach session, and became shared only when the keeper promoted them.”

“In this walk, agent-b retrieved the decision cold by context_search before acting, and agent-d — a seat the datapack had never seen, speaking through the official MCP SDK — retrieved it the same way.”

In the open: the matching screenshots from Meko's own portal stand owed (demo/TRACE-EXHIBIT.md). This slide claims the API receipts only, until those slots are filled.

*Evidence: the witness lines and their receipts, measurements/film-run.json; the exhibit, demo/TRACE-EXHIBIT.md (portal slots empty at this cut)*

## Slide 7 — The shared ground is real
*The library*

- The library the agents draw on is provenance-screened public-domain ground — not toy data written for the demo.

- Every crossed item names its source. The screen's refusals are published beside the crossings.

*Evidence: PROVENANCE.md — 8 items crossed, 2 refused, each with its source named*

## Slide 8 — Measured, losses included
*The numbers*

- A — carry the record, pasted plain: 746 tokens.

- B — carry it shorthand: 298 tokens (2.5× fewer).

- C — search, the whole body as returned: 2,137 tokens. The body grows with the store; that growth is the number's honesty, printed beside it.

- C3 — the decision-bearing rows alone: 187 tokens.

One counter for every arm. Search as returned costs more than paste — and nobody has to carry the record at all.

*Evidence: measurements/film-run.json (the walk's table); measurements/tranche3.json (the C3 re-measure and its method)*

## Slide 9 — The loop closes, verified
*Self-learning*

- One real shortfall on this datapack — searches that found little — was named by Meko's own self-learning surface.

- The gap was closed on the record, and the closure was replay-verified against the same query: outcome improved, best score 0.5584 → 0.568, two hits above the mid band where the baseline stood lower.

*Evidence: measurements/selflearning.json (the verify outcome field)*

## Slide 10 — A rounding error, by design
*The cost*

The founding proof run's counted calls: 4 conversations, 2 messages, 9 memory adds, 1 promoted-layer listing, 1 promotion (2 memories), 1 context search, 8 knowledge uploads, 1 token-usage record.

Against the free tier's lifetime allowances — 1,000 conversation turns · 10,000 memory adds · 1,000 context searches · 100 MB of knowledge storage — the whole proof is a rounding error.

One memory. Every agent. Nothing lost.

*Evidence: the meter count, TRANCHE2.md (counted from the run's own calls)*

## Slide 11 — From a miniature to a working tool
*What comes next*

- This entry is the pattern at miniature size: one decision, one keeper, one datapack. The pattern itself is size-free — named sections, a keeper's gate, additions-only union, refusal on damage.

- Next: a fleet of coding agents on one governed record — project decisions taught once, promoted by their keeper, followed cold by every new seat, each answer traceable to who taught it.

- And the witness at production size: “why did the agent do that?” answered from traces in under two minutes, for any act the record carries.

One memory. Every agent. Nothing lost.

*Evidence: the pattern, src/whole_record.py; the road, this deck — Slides 3, 5, and 6*
