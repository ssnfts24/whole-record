# ContextCon Entry — Build Tranche 2, Live Record (Mon Dec 21, 2026)

**Design:** `contextcon-entry-design-2026-12-21.md` (v1 + v2 amendment), held in the
house record. **Repo:** https://github.com/ssnfts24/whole-record — Tranche 1 `8c21859`,
Tranche 2 code `947d54e`, this record on top.

## The headline

**The live round trip stands proven on Meko itself.** One command,
`python3 src/proof_roundtrip.py --keeper-go`, ran the whole spine against
Aaron's Meko account (free tier) through Muse's registered `custom.meko`
connection — the key reached the calls as a credential surrogate swapped in
at egress; it was never printed, logged, written to a file, or placed in an
environment variable. Datapack: the account's default
(`eb4f934f-9924-468e-b2c0-cface9ed9515`, "meko_default_datapack", owner grant).

## The proof, step by step (all live, all passing)

1. **Seed** — 8 knowledge documents uploaded through the presigned
   multipart road (the provenance-screened library items of
   `PROVENANCE.md`, shelves 22 + 17) and Mara's 7 standing project facts
   stored as memories under one seed conversation.
2. **Teach** — Agent A stated the day-first decision in a saved
   conversation (`396778416ddf9d807dd3f4904dc110f0`) and stored it as two
   private candidate memories: the decision itself
   (`cce602e0-b5f3-4915-8ae9-1ba846d21c73`) and its junction entry joining
   the project and garden shelves (`e903f1b7-4222-4048-b242-dcc913a07ecd`).
3. **Gate, verified shut** — before promotion, the decision was absent
   from the shared (promoted) layer.
4. **Keeper promotion** — `memory_promote` moved both memories one-way:
   reply `inserted_ids` names both, `not_found_ids` empty.
5. **Follow, cold** — Agent B, a fresh client object and a different
   agent_id, with no instruction repeated, found the decision through
   `context_search` from the garden side in its own session
   (`5c91becd5f4a5663abe9287b587a24cc`) and formed the build instruction
   from it: day-first, no opening menu.
6. **Witness** — Agent C's answer printed citation-first: the promoted
   memory ids, the writing agent and teach conversation, the promotion
   reply as the gate's record, and B's own cold session as the retrieval.

The full run log and table are in `measurements/tranche2.json`.

## The three-way token table, measured on the real run

One stated counter (see `src/token_table.py`), all three arms counted alike:

| Arm | Chars | Est. tokens | vs paste-plain |
|---|---|---|---|
| A. paste the plain record | 3,366 | 746 | 1.0× |
| B. paste the shorthand-carried record | 1,088 | 298 | **2.5× fewer** |
| C. context_search slice, as returned | 4,758 | 1,522 | **0.49× — the search arm loses on this run** |

C is printed exactly as it measured, per the design's standing commitment
that a losing arm prints its loss. The reason is visible in the payload:
the live `context_search` returns all three source buckets (conversation,
memory, knowledge base) as one JSON body carrying trace and metadata bulk,
so on a record this small the slice as delivered outweighs the record
itself. The decision-bearing text inside it is a few lines. Tranche 3
sizes the demo's claim to this measure — narrowing the search to the
memory source, or counting the found row rather than the whole body, are
its named candidates; neither is claimed here.

## What the live road corrected in the adapter

Shapes read from the server's own tool list (49 tools) and folded into
`src/meko_client.py`, the one module that talks to Meko:

- Most tools require a `conversation_id` for trace nesting — including
  `datapack_list`, which answers `conversation_id_required` without one.
  The driver opens a bootstrap conversation first.
- `metadata` travels as a JSON string, not an object.
- The knowledge upload is a presigned multipart POST: the tool call
  takes filename, byte size, SHA-256 and the head sample, and returns
  the URL plus ordered form fields; the file goes last. No Meko
  credential rides that POST.
- A list-shaped reply (the datapack listing) is carried as results,
  and an error payload inside a 200 result is raised, not swallowed.

Offline battery, re-run at landing: spine 12/12, mock adapter tests 2/2.
Fence scan over the landed tree: clean (the only hits are the usage
docstring's `MEKO_API_KEY=...` placeholder and the mock test's dummy
`test-key`, both inert).

## Free-tier meters consumed by the proof

Counted from the run's own calls (no meter-read tool was in the reviewed
set, so these are the calls made, not a portal reading): 4 conversations
created, 2 conversation messages, 9 memory adds, 1 promoted-layer listing,
1 promotion (2 memories), 1 context search, 8 knowledge uploads, 1
token-usage record. Against the free tier's lifetime allowances
(1,000 conversation turns · 10,000 memory adds · 1,000 context searches ·
100 MB knowledge storage), the proof is a rounding error, as designed.

## What Tranche 3 still owes

1. **The 60-second follow capture** — the follow moment filmed for
   Aaron's verdict (his first designed touch).
2. **Agent C's portal-trace exhibit** — the witness answer shown
   against Meko's own portal traces, not only the API receipts.
3. **One self-learning gap closed** — Meko's self-learning surface
   (`selflearning_status` / `selflearning_shortfalls` /
   `selflearning_verify` stand in the live tool list, unreviewed)
   read for a real shortfall on this datapack, one gap named and
   closed, the demo script updated where the road differs.
4. The token table's C arm re-measured under whichever narrowing
   Tranche 3 strikes, with the old measure kept beside it.
