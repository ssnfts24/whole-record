"""The union merge, proven live on Meko (Tranche 4).

Tranche 3's audit deducted: "the design's parallel-additions union
merge is proven only in the local spine, not live on Meko." This
script is the cure. Two agents add DIFFERENT facts to the record in
parallel sessions on the live datapack; the two live states are
pulled back, unioned additions-only by the record spine, written
back to the datapack as one merged document, and re-read whole by a
third agent — both facts present, neither overwritten, nothing lost.

The beat, in order:

  1. PARALLEL SESSIONS — Agent A's and Agent B's conversations are
     both opened before either adds anything; the adds then
     interleave (A, B) inside one wall-clock window. Each fact is a
     private candidate memory in its writer's own store, tagged with
     this batch. (Re-runs are idempotent: a fact already standing in
     its writer's store, by exact text, is reused, not re-added.)
  2. PULL — each side's store is read back whole (memory_get_all);
     the batch rows are mapped into local Whole Records by the pure
     function ``rows_to_record`` (offline-tested).
  3. UNION — ``whole_record.union_merge``: additions-only; an id
     present on both sides with different content would refuse the
     merge whole, and the refusal law is exercised in the local
     battery, not re-staged here.
  4. WRITE BACK — the merged record's recital (meko_layout's shelf
     document) is uploaded to the datapack's knowledge base as one
     document, carried whole.
  5. RE-READ — Agent C, who wrote nothing, searches the knowledge
     base for each fact and finds both in the merged document's
     ground. The knowledge base indexes asynchronously, so the
     re-read polls briefly and says so; if the facts never surface,
     the script fails honestly.

Nothing here is promoted: both facts stay candidates. The keeper's
gate governs what becomes shared memory; the merge governs what
survives being carried — different laws, neither bypassed.

Usage:
  python3 src/merge_live.py
"""

from __future__ import annotations

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

import meko_layout  # noqa: E402
import seed_ground  # noqa: E402
import whole_record as wr  # noqa: E402
from meko_client import MekoClient, MekoError  # noqa: E402
from proof_roundtrip import pick_datapack, _memory_id  # noqa: E402

AGENT_A = "agent-a"
AGENT_B = "agent-b"
AGENT_C = "agent-c"
BATCH = "tranche4"

FACT_A = "The garden notebook opens with the week's weather before the task list."
FACT_B = "Seed beds are watered in the evening, never at midday."
FACTS = {AGENT_A: FACT_A, AGENT_B: FACT_B}
FRAGMENTS = {AGENT_A: "week's weather", AGENT_B: "evening, never at midday"}
DOC_FILENAME = "whole-record-merged-tranche4.md"


def row_text(row: dict) -> str:
    """A memory row's text, under whichever key the server used.
    The live shapes taught: search rows carry ``memory`` / ``text`` /
    ``content``; ``memory_get_all`` rows carry the text inside
    ``data`` — a JSON-encoded string (decoded here), or a nested
    object holding one of the plain keys."""
    for key in ("memory", "text", "content"):
        value = row.get(key)
        if isinstance(value, str) and value:
            return value
    data = row.get("data")
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except json.JSONDecodeError:
            return data
    if isinstance(data, str):
        return data
    if isinstance(data, dict):
        for key in ("memory", "text", "content"):
            value = data.get(key)
            if isinstance(value, str) and value:
                return value
    return ""


def rows_of(reply: dict) -> list[dict]:
    for key in ("results", "memories", "items"):
        value = reply.get(key)
        if isinstance(value, list):
            return [r for r in value if isinstance(r, dict)]
    return []


def rows_to_record(rows: list[dict], keeper: str, companion: str,
                   origin: str, wanted: set[str]) -> dict:
    """Map one side's live batch rows into a local Whole Record.
    Pure: offline-tested. Only rows whose text is in ``wanted`` are
    carried — the pull is the agent's whole store; the batch is the
    merge's ground."""
    rec = wr.new_record(keeper=keeper, companion=companion)
    carried: set[str] = set()
    for row in rows:
        # memory_get_all answers datapack-wide on this deployment;
        # a row that names its writer belongs to that writer's side
        # only. Rows naming no writer fall back to the text match.
        writer = row.get("agent_id")
        if writer and writer != origin:
            continue
        text = row_text(row)
        if text in wanted and text not in carried:
            carried.add(text)
            rec = wr.add_entry(rec, "decisions", text, origin)
    return rec


def _pull_side(client: MekoClient, dp: str, agent: str,
               conversation_id: str) -> list[dict]:
    reply = client.memory_get_all(datapack_id=dp, agent_id=agent,
                                  conversation_id=conversation_id)
    return rows_of(reply)


def run(client: MekoClient | None = None, dp: str | None = None) -> dict:
    client = client or MekoClient()
    dp = dp or pick_datapack(client)
    stamp = int(time.time())
    receipts: dict = {"datapack": dp, "batch": BATCH}

    # 1. Parallel sessions: both conversations open before any add.
    convs = {}
    for agent in (AGENT_A, AGENT_B):
        conv = client.conversation_create(
            datapack_id=dp, agent_id=agent,
            session_id=f"merge-{agent}-{stamp}",
            title=f"Merge beat ({BATCH}): {agent} adds in parallel")
        convs[agent] = conv.get("conversation_id") or conv.get("id")
    receipts["conversations"] = convs

    # Adds interleave; a fact already standing is reused, not re-added.
    added: dict[str, str | None] = {}
    for agent in (AGENT_A, AGENT_B):
        existing = _pull_side(client, dp, agent, convs[agent])
        if any(row_text(r) == FACTS[agent]
               and (not r.get("agent_id") or r.get("agent_id") == agent)
               for r in existing):
            added[agent] = "already standing (reused)"
            continue
        reply = client.memory_add(
            datapack_id=dp, agent_id=agent, text=FACTS[agent],
            conversation_id=convs[agent],
            metadata={"shelf": "shelf:decisions", "section": "decisions",
                      "origin": agent, "status": "candidate",
                      "merge_batch": BATCH})
        added[agent] = _memory_id(reply)
    receipts["added"] = added

    # 2+3. Pull both sides whole and union them additions-only.
    sides = {}
    for agent in (AGENT_A, AGENT_B):
        rows = _pull_side(client, dp, agent, convs[agent])
        sides[agent] = rows_to_record(rows, seed_ground.KEEPER,
                                      seed_ground.COMPANION, agent,
                                      {FACTS[agent]})
        count = len(sides[agent]["sections"]["decisions"])
        if count != 1:
            raise MekoError(
                f"merge beat failed: {agent}'s batch fact not found in "
                f"its live store after the add (rows pulled: {len(rows)})")
    merged = wr.union_merge(sides[AGENT_A], sides[AGENT_B])
    wr.validate(merged)
    merged_texts = sorted(e["text"] for e in merged["sections"]["decisions"])
    if merged_texts != sorted([FACT_A, FACT_B]):
        raise MekoError(f"merge beat failed: union lost or altered a fact: "
                        f"{merged_texts}")
    receipts["merged_decisions"] = merged_texts
    receipts["recital"] = wr.recite(merged)

    # 4. Write the merged record back, whole, as one document.
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_A,
        session_id=f"merge-writeback-{stamp}",
        title="Merge beat: the merged record, written back whole")
    write_cid = conv.get("conversation_id") or conv.get("id")
    client.knowledgebase_upload_document(
        datapack_id=dp, agent_id=AGENT_A, conversation_id=write_cid,
        filename=DOC_FILENAME, content=meko_layout.shelf_document(merged))
    receipts["writeback"] = {"filename": DOC_FILENAME,
                             "conversation_id": write_cid}

    # 5. Agent C re-reads: both facts found in the merged ground.
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_C,
        session_id=f"merge-reread-{stamp}",
        title="Merge beat: Agent C re-reads the merged record")
    read_cid = conv.get("conversation_id") or conv.get("id")
    found: dict[str, bool] = {AGENT_A: False, AGENT_B: False}
    attempts = 0
    for attempt in range(9):
        attempts = attempt + 1
        for agent, fragment in FRAGMENTS.items():
            if found[agent]:
                continue
            hits = client.knowledgebase_search(
                datapack_id=dp, agent_id=AGENT_C, conversation_id=read_cid,
                query=fragment, limit=10)
            if fragment in json.dumps(hits):
                found[agent] = True
        if all(found.values()):
            break
        time.sleep(10)  # the knowledge base indexes asynchronously
    receipts["reread"] = {"conversation_id": read_cid, "found": found,
                          "attempts": attempts}
    if not all(found.values()):
        raise MekoError(f"merge beat failed: the merged document did not "
                        f"surface both facts on re-read: {found}")
    return receipts


def main() -> int:
    receipts = run()
    print(f"Parallel adds: A added {receipts['added'][AGENT_A]}; "
          f"B added {receipts['added'][AGENT_B]}")
    print("The union, read back whole:")
    for line in receipts["recital"]:
        print(" ", line)
    print(f"Written back as {receipts['writeback']['filename']}; "
          f"Agent C re-read found both facts "
          f"(attempt {receipts['reread']['attempts']}).")
    print("Two sessions, two facts. Unioned, carried back, re-read. "
          "Nothing lost, nothing overwritten.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
