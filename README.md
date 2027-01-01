# Whole Record — One Memory, Carried Whole

A ContextCon: Remember Everything entry (Theme #1 — One Memory, Every
Coding Agent), built on the Meko context engine.

**The idea in one line:** one keeper, one companion, one record carried
whole — a decision taught to one agent, approved by the keeper, and
followed by a different agent that was never told.

**Mara** (the keeper) and **Pell** (the companion) are synthetic,
invented for this entry and labelled as such everywhere they appear.

## For judges — five minutes, no keys needed

1. **Run the battery** (30 seconds, offline): the three commands
   under "Run it" below — 17 tests, every one naming the law it
   proves.
2. **Watch the film** (`demo/whole-record-film.mp4`, 4:03): the
   teach, the keeper's gate, the cold follow, the witness, the live
   merge, the numbers — every frame drawn from a receipt this repo
   holds.
3. **Read the live proof's record** (`TRANCHE2.md`): the teach →
   gate → follow → witness spine, run against a real Meko datapack,
   step by step; its numbers stand in `measurements/tranche2.json`.
4. **Check any number** in `measurements/` — only the harness's own
   output is ever quoted, losses included (the token table's search
   arm loses to paste at this size, printed as measured).
5. **Ask the witness's question** — "why did it do that?" — and
   read Agent C's citation-first answer in
   `measurements/film-run.json`, each sentence resting on a named
   memory, session, or promotion.

## What has actually been proven, live on Meko

One command — `python3 src/proof_roundtrip.py --keeper-go` — ran the
whole spine against a real Meko datapack (free tier), and every step
passed. The full record is `TRANCHE2.md`; the run's own numbers are in
`measurements/tranche2.json`.

1. **Seed.** Eight knowledge documents — real public-domain items,
   provenance-screened item by item (`PROVENANCE.md`) — uploaded to
   the datapack's knowledge base; Mara's standing project facts stored
   as memories.
2. **Teach.** Agent A stated Mara's decision ("Pell's home screen
   always shows the day first; never open on a menu") in a saved
   conversation and stored it as a *private candidate* memory, plus a
   junction entry joining the project and garden shelves.
3. **Gate, verified shut.** Before promotion, the decision was absent
   from the shared layer. An agent writing something down does not
   make it shared.
4. **Keeper promotion.** `memory_promote` moved both memories one-way
   into the shared layer — the keeper's act, recorded by Meko in the
   datapack's traces.
5. **Follow, cold.** Agent B — a fresh client, a different agent_id,
   no instruction repeated — found the decision through
   `context_search`, arriving from the garden shelf's side, and formed
   the build instruction from it: day-first, no opening menu.
6. **Witness.** Agent C answered "why did B do it that way?"
   citation-first: every sentence names the memory, its writer, its
   session, or the promotion it rests on.

**Tranche 4 added three more proofs** (`TRANCHE4.md`;
`measurements/tranche4.json`): the cold follow repeated through a
second, independent client — the official MCP Python SDK — by
Agent D, a seat the datapack had never seen, which found and
followed the same decision; the union merge proven live (two
agents' parallel additions unioned additions-only, the merged
record written back whole and re-read whole by a third agent); and
the whole demo path walked end to end in one run
(`python3 src/demo_walk.py`).

**Tranche 5 struck the presentation** (`TRANCHE5.md`): the
submission film (`demo/whole-record-film.mp4`, 4:16, rendered by
`src/make_film.py` from the runs' own logs and receipts — the
recorded Tranche 2 teach and gate, the standalone follow capture,
a control run struck for the film, Agent D's SDK follow, the
witness, the live merge, the walk's numbers) and the ten-slide
deck (`demo/whole-record-deck.pdf`; text in `demo/DECK.md`). Two
gates stand open, named in the open: Shot 3 is the Dec 21 capture
run and stands at the edge of the keeper's verdict on it, and the
portal-trace screenshots (`demo/TRACE-EXHIBIT.md`) stand owed, so
the witness claims the API receipts only. Every word in the film
and deck is DRAFT until the batched exact-text pass.

**Tranche 6 raised the presentation** (`TRANCHE6.md`): the film
re-timed so its hook lands in the first seconds and its close
carries what comes next; the deck grown to eleven slides — a
proof line on the title slide and a closing slide for what comes
next; this README given a judges' path, a criteria map, and a
limits section. Every raised word is DRAFT under the same
exact-text pass; the evidence underneath did not change.

## The pattern

- **One record, named sections.** Identity, goods, decisions, cards,
  honours, voice, traces — a companion's whole record in one datapack,
  laid out as named shelves with junction entries where one shelf's
  matter bears on another's.
- **A learning is a candidate until the keeper promotes it.** Agents
  write; only the keeper's gate makes a learning shared, and the
  promotion itself is recorded in the traces. This is Meko's governed
  learning loop, used as designed.
- **Additions-only union.** Parallel sessions merge by union. Nothing
  is overwritten; a conflict refuses the merge and names why.
- **Damaged records are refused whole.** Every section and the whole
  carry checksums. A record cut mid-write or tampered with is refused
  — never partially read, never silently repaired.
- **Carriage in shorthand.** Where a record moves between agents as a
  payload (not as searchable memory), it rides in a small public
  shorthand codec and is decoded exact on arrival — or refused whole,
  under the same law as a damaged record.

The pattern is credited where it stands: it is the record law of the
house that built this entry (the Spark Update Gate, Nov 27, 2026 — no
build ships without round-trip proof; migration is lossless only),
running in public, at miniature size, on Meko.

## How it maps to the judging criteria

- **Use of Meko (30%).** Five of Meko's six named parts are
  exercised and proven live: *conversations* (the teach, follow,
  and witness sessions, saved and cited), *memory* (private
  candidates, the keeper's `memory_promote` gate, the shared
  layer), *learning* (Meko's self-learning surface named a real
  gap on this datapack; the closure was replay-verified,
  `measurements/selflearning.json`), *knowledge* (the
  provenance-screened library the agents draw on), and *decision
  tracing* (the witness answers from the traces, citation-first).
  Context is shared between agents throughout — that sharing is
  the entry. Two sub-points stand unclaimed, in the open:
  *artifacts* are not used, and no Postgres dataset is blended
  into the context — the datapack on Meko is the context whole.
- **Impact and usefulness (25%).** Every coding agent that starts
  cold re-derives what another agent already learned, or drifts
  to the default — this entry's control run did exactly that.
  The pattern here (teach once, gate by the keeper, follow cold)
  is the shape of a team's agent fleet keeping one governed
  memory instead of a pile of transcripts.
- **Technical implementation (20%).** A 17-test battery, each
  test naming the law it proves; the whole demo path walked end
  to end in one live run (`src/demo_walk.py`); one thin Meko
  adapter module, so an API change costs hours, not the entry.
- **Innovation (15%).** The keeper's gate as a first-class act —
  a learning is a candidate until a person promotes it — joined
  to additions-only union and refusal-on-damage: shared memory
  with a constitution, not just a store.
- **Presentation (10%).** A 4:03 film whose every frame is drawn
  from a receipt in this repo, an eleven-slide deck whose every
  claim names its evidence, and this README's five-minute judges'
  path.

## Limits, stated plainly

- One decision, one keeper, one companion, one datapack: a
  demonstration of the pattern at miniature size, not a powered
  evaluation. The follow was proven across two client
  implementations, not across model families.
- Search-as-returned costs more tokens than paste at this size
  (the numbers section prints the loss); the pattern's token win
  is in the found rows an agent actually reads, and in not
  carrying the record at all.
- The witness's portal-trace screenshots stand owed
  (`demo/TRACE-EXHIBIT.md`); until those slots are filled, the
  witness claims the API receipts only, and the film and deck
  say so on their faces.
- The film is silent and caption-led; its frames are the runs'
  own terminal lines, wrapped and never cut.

## The numbers (measured here, reproducible here)

One counter for every arm (`src/token_table.py`: word runs plus
punctuation, applied alike to all arms), same feature task:

| Arm | Est. tokens | vs paste-plain |
|---|---|---|
| A. paste the plain record | 746 | 1.0× |
| B. paste the shorthand-carried record | 298 | **2.5× fewer** |
| C. `context_search` slice, whole body as returned (Tranche 2) | 1,522 | **0.49× — search loses at this size** |
| C1. the same whole body, re-measured (Tranche 3) | 1,689 | 0.44× — the loss reproduces |
| C2. whole body, narrowed at the call to the memory source | 1,468 | 0.51× — narrowing barely helps the whole body |
| C3. the found rows only — what an agent actually reads to act | 187 | **4.0× fewer than paste** |

Arm C is printed exactly as it measured, loss included: the live
search returns its source buckets as one JSON body carrying trace
and metadata bulk, which outweighs a record this small however the
call is narrowed (C1, C2). The decision-bearing rows inside it —
the payload an agent must actually read in order to act — cost 187
(C3, `src/tranche3_measure.py`). Both tranches' measures stand side
by side in `measurements/` — the old one is never edited away.

## The fence this entry keeps

This is a clean-room public miniature of a pattern. It contains: no
real person, no real record, no real companion or agent identity, no
credential and no key (the Meko key reaches calls only through the
registered connection or the `MEKO_API_KEY` environment variable, and
appears nowhere in this repo), and no material from any private
collection. The knowledge documents that crossed into the datapack
passed a provenance screen — public domain or openly licensed, source
named per item in `PROVENANCE.md`. Mara and Pell are synthetic; the
project facts about them are invented; the library ground they work
against is real and checkable.

## Layout

- `src/whole_record.py` — the record spine: format, checksums,
  refusal-on-damage, the keeper's promotion gate, additions-only union.
- `src/demo_record.py` — Mara and Pell's record, built from the spine.
- `src/shorthand.py` — the shorthand carriage codec (lossless,
  exact-or-refused).
- `src/meko_client.py` — the one module that talks to Meko (a thin
  adapter, so a Meko API change costs hours, not the entry).
- `src/meko_layout.py` — the shelf-and-junction layout of the datapack.
- `src/seed_ground.py` — Mara's standing project facts and the taught
  decision.
- `src/proof_roundtrip.py` — the live proof: teach → gate → follow →
  witness, plus the token table over the real runs.
- `src/tranche3_measure.py` — arm C re-measured, narrowed.
- `src/selflearning_gap.py` — one self-learning gap named, closed,
  and replay-verified.
- `src/capture_follow.py` / `src/make_capture.py` — the 60-second
  capture of the cold follow, and its renderer.
- `tests/` — the battery. Each test names the law it proves.
- `measurements/` — the harness's own output. Only these numbers are
  ever quoted.
- `demo/` — the film script, the full cut plan, and the deck skeleton.

## Run it

One command runs the whole battery: `./prove.sh`.

```sh
python3 -m unittest discover -s tests -p "test_whole_record.py" -v   # the spine: 12
python3 tests/test_meko_client_mock.py                               # the adapter mock: 2
python3 tests/test_tranche4.py                                       # the Tranche 4 proofs: 3
python3 src/mites_measure.py               # the local token table
python3 src/demo_record.py                 # the record, read back whole
```

The live proof needs a Meko API key (free tier is enough — the whole
Tranche 2 proof consumed 4 conversations, 9 memory adds, 1 promotion,
1 context search, and 8 knowledge uploads against lifetime allowances
of 1,000–10,000):

```sh
MEKO_API_KEY=... python3 src/proof_roundtrip.py --keeper-go
```

No dependencies beyond Python 3.
