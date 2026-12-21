# Whole Record — One Memory, Carried Whole

A ContextCon: Remember Everything entry (Theme #1 — One Memory, Every
Coding Agent), built on the Meko context engine.

**The idea in one line:** one keeper, one companion, one record carried
whole — a decision taught to one agent, approved by the keeper, and
followed by a different agent that was never told.

**Mara** (the keeper) and **Pell** (the companion) are synthetic,
invented for this entry and labelled as such everywhere they appear.
The project they keep — a market-garden planner — is fictional too.

## The pattern

- **One record, named sections.** Identity, goods, decisions, cards,
  honours, voice, traces — a companion's whole record in one datapack.
- **A learning is a candidate until the keeper promotes it.** Agents
  write; only the keeper's gate makes a learning shared, and the
  promotion itself is recorded in the traces.
- **Additions-only union.** Parallel sessions merge by union. Nothing is
  overwritten; a conflict refuses the merge and names why.
- **Damaged records are refused whole.** Every section and the whole
  carry checksums. A record cut mid-write or tampered with is refused —
  never partially read, never silently repaired.
- **A witness answers "why?"** A small agent walks the traces and
  explains, in plain words, why another agent acted as it did.

## The fence this entry keeps

This is a clean-room public miniature of a pattern, built from
synthetic cloth. It contains: no real person, no real record, no real
companion or agent identity, no credential, no key (the Meko key, when
used, lives in the environment as `MEKO_API_KEY` and nowhere else),
and no material from any private collection. The demo's knowledge is
invented for Mara and Pell. Every number quoted is measured by this
repo's own scripts and reproducible from them.

## Layout

- `src/whole_record.py` — the record spine: format, checksums,
  refusal-on-damage, the keeper's promotion gate, additions-only union.
- `src/demo_record.py` — Mara and Pell's record, built from the spine.
- `src/shorthand.py` — a small public shorthand for carrying a record
  between agents at a fraction of the cost (lossless; a miniature of
  the idea, published so its cost can be measured).
- `src/mites_measure.py` — the measurement harness: paste-the-record vs
  shorthand-carried vs search, counted on the same task.
- `tests/` — the battery. Each test names the law it proves.
- `measurements/` — the harness's own output. Only these numbers are
  ever quoted.
- `demo/DEMO-SCRIPT.md` — the film's shot-by-shot script (draft).

## Run it

```sh
python3 -m unittest discover -s tests -v   # the battery: 12 tests
python3 src/mites_measure.py               # the token table
python3 src/demo_record.py                 # the record, read back whole
```

No dependencies beyond Python 3. The Meko wiring — the same spine
standing in a real datapack, agents teaching and following across
clients — is the next tranche; the local spine it stands on is proven
here first.
