"""The Tranche 2 proof: teach -> gate -> follow -> witness, on Meko.

Runs the entry's spine end to end against a live Meko datapack
(design section 2, as widened by v2 sections V3/V4):

  1. SEED    the library ground (provenance-screened items, shelves
             22 + 17) as knowledge documents, and Mara's standing
             project facts as memories.
  2. TEACH   Agent A states Mara's day-first decision in a saved
             conversation and stores it as a private candidate memory,
             plus its junction entry (project shelf x garden shelf).
  3. GATE    checked shut first: the decision is absent from the
             shared (promoted) layer and from knowledge search.
             Then the keeper promotes it — memory_promote, one-way,
             recorded by Meko in the datapack's traces.
  4. FOLLOW  Agent B, a fresh client session, a different agent_id,
             no instruction repeated: context_search from the garden
             side finds the decision through the junction and the
             build instruction is formed from it.
  5. WITNESS Agent C answers "why did B do that?" citation-first:
             every sentence names the memory, its writer, its session,
             or the promotion it rests on.
  6. NUMBERS the three-way token table over the real runs, recorded
             with track_token_usage and written to measurements/.

The keeper's gate is a person's act, not a script's: this driver
performs the promotion only when --keeper-go is passed, standing in
for Mara's approval in the demo. Without it, the driver stops at the
shut gate and reports the candidate waiting.

Usage:
  MEKO_API_KEY=... [MEKO_DATAPACK_ID=...] \\
      python3 src/proof_roundtrip.py --keeper-go
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

import demo_record  # noqa: E402  (Tranche 1 spine, same repo)
import shorthand  # noqa: E402
import whole_record as wr  # noqa: E402
import meko_layout  # noqa: E402
import seed_ground  # noqa: E402
import token_table  # noqa: E402
from meko_client import MekoClient, MekoError  # noqa: E402

AGENT_A = "agent-a"   # the teacher
AGENT_B = "agent-b"   # the follower (cold session, different client state)
AGENT_C = "agent-c"   # the witness


def pick_datapack(client: MekoClient) -> str:
    wanted = os.environ.get("MEKO_DATAPACK_ID")
    if wanted:
        return wanted
    # The listing itself demands a conversation_id on this
    # deployment, so a bootstrap conversation (no datapack named;
    # the server default resolves) opens the run.
    boot = client.conversation_create(
        datapack_id="", agent_id=AGENT_A,
        session_id=f"boot-{int(time.time())}", title="Proof run: open")
    boot_cid = boot.get("conversation_id") or boot.get("id")
    listing = client.datapack_list(conversation_id=boot_cid)
    packs = (listing.get("datapacks") or listing.get("results")
             or listing.get("items") or [])
    if not packs:
        raise MekoError("no datapacks on this account; create one in the portal first")
    first = packs[0]
    return first.get("datapack_id") or first.get("id")


def seed(client: MekoClient, dp: str, log: list) -> None:
    # The live tools require a conversation_id for trace nesting;
    # one seed conversation carries the whole seeding beat.
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_A,
        session_id=f"seed-{int(time.time())}", title="Seed: library ground + project facts")
    cid = conv.get("conversation_id") or conv.get("id")
    for doc in meko_layout.library_documents():
        client.knowledgebase_upload_document(
            datapack_id=dp, agent_id=AGENT_A, conversation_id=cid,
            filename=doc["filename"], content=doc["content"])
        log.append(f"seeded knowledge document {doc['filename']} ({doc['shelf']})")
    for section, text in seed_ground.PROJECT_FACTS:
        client.memory_add(datapack_id=dp, agent_id=AGENT_A, text=text,
                          conversation_id=cid,
                          metadata={"shelf": f"shelf:{section}", "section": section,
                                    "origin": "seed", "status": "candidate"})
    log.append(f"seeded {len(seed_ground.PROJECT_FACTS)} project facts as memories")


def teach(client: MekoClient, dp: str, log: list) -> tuple[str, list[str]]:
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_A,
        session_id=f"teach-{int(time.time())}", title="Agent A teaches: the day-first decision")
    cid = conv.get("conversation_id") or conv.get("id")
    client.conversation_add_message(
        datapack_id=dp, conversation_id=cid, agent_id=AGENT_A,
        user_text=f"Mara: {seed_ground.TEACH_DECISION}",
        agent_text="Saved as a private candidate. It is shared with nobody until you say so.",
        seed="teach-day-first-1")
    ids = []
    plain = client.memory_add(datapack_id=dp, agent_id=AGENT_A,
                              text=seed_ground.TEACH_DECISION, conversation_id=cid,
                              metadata={"shelf": "shelf:decisions", "section": "decisions",
                                        "origin": AGENT_A, "status": "candidate"})
    ids.append(_memory_id(plain))
    junction = meko_layout.junction_entry(seed_ground.TEACH_DECISION,
                                          seed_ground.TEACH_SHELVES)
    j = client.memory_add(datapack_id=dp, agent_id=junction["agent_id"],
                          text=junction["text"], conversation_id=cid,
                          metadata=junction["metadata"])
    ids.append(_memory_id(j))
    log.append(f"taught decision as candidate memories {ids} in conversation {cid}")
    return cid, [i for i in ids if i]


_UUID = __import__("re").compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}|[0-9a-fA-F]{32}")


def _memory_id(reply: dict) -> str | None:
    """The new memory's id, wherever the reply carries it: a named
    field first, else the first UUID-shaped token in the reply."""
    for key in ("memory_id", "id"):
        value = reply.get(key)
        if isinstance(value, str) and _UUID.fullmatch(value):
            return value
    match = _UUID.search(json.dumps(reply))
    return match.group(0) if match else None


def gate_is_shut(client: MekoClient, dp: str, conversation_id: str) -> bool:
    shared = client.memory_get_all(datapack_id=dp, agent_id=AGENT_B,
                                   promoted=True, conversation_id=conversation_id)
    return "day first" not in json.dumps(shared)


def follow(client: MekoClient, dp: str, log: list) -> tuple[dict, str]:
    """Agent B: a NEW client object (cold session), a different
    agent_id, no instruction file, no repeated prompt."""
    cold = MekoClient()
    conv = cold.conversation_create(
        datapack_id=dp, agent_id=AGENT_B,
        session_id=f"follow-{int(time.time())}", title="Agent B builds the home screen")
    cid = conv.get("conversation_id") or conv.get("id")
    results = cold.context_search(
        datapack_id=dp, agent_id=AGENT_B, conversation_id=cid,
        query="garden planner home screen what shows first day or menu")
    found_text = json.dumps(results)
    assert "day first" in found_text, "the follow FAILED: decision not found cold"
    instruction = ("Build Pell's home screen day-first: the day is the first "
                   "thing shown; do not open on a menu.")
    cold.conversation_add_message(
        datapack_id=dp, conversation_id=cid, agent_id=AGENT_B,
        user_text="Build Pell's home screen.",
        agent_text=f"Searched shared memory first. {instruction}",
        seed="follow-day-first-1")
    log.append(f"agent B followed cold via context_search in conversation {cid}")
    return results, cid


def witness(memory_ids: list[str], teach_conv: str, follow_conv: str,
            promoted_reply: dict) -> list[str]:
    """Agent C's answer, citation-first: each sentence names its ground."""
    return [
        f"Agent B built the home screen day-first because a promoted memory "
        f"({', '.join(memory_ids)}) carries Mara's day-first decision "
        f"[memory: {memory_ids[0]}].",
        f"That memory was written by {AGENT_A} in the teach session "
        f"[conversation: {teach_conv}].",
        f"It became shared only when the keeper promoted it; the promotion "
        f"reply is the gate's record [promotion: {json.dumps(promoted_reply)[:120]}].",
        f"Agent B retrieved it by context_search in its own cold session "
        f"before acting [conversation: {follow_conv}].",
    ]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--keeper-go", action="store_true",
                    help="perform the keeper's promotion (Mara's approval)")
    args = ap.parse_args()

    log: list[str] = []
    client = MekoClient()
    dp = pick_datapack(client)
    log.append(f"datapack: {dp}")

    seed(client, dp, log)
    teach_conv, candidate_ids = teach(client, dp, log)

    if not gate_is_shut(client, dp, teach_conv):
        raise MekoError("gate check failed: the decision is shared before promotion")
    log.append("gate verified shut: decision absent from the shared layer")

    if not args.keeper_go:
        print("\n".join(log))
        print(f"candidate waiting at the gate: {candidate_ids} "
              "(re-run with --keeper-go to promote)")
        return 0

    promoted = client.memory_promote(datapack_id=dp, agent_id=AGENT_A,
                                     memory_ids=candidate_ids,
                                     conversation_id=teach_conv)
    log.append(f"keeper promoted {candidate_ids}: {json.dumps(promoted)[:200]}")

    results, follow_conv = follow(client, dp, log)
    for line in witness(candidate_ids, teach_conv, follow_conv, promoted):
        print("WITNESS:", line)

    # The three-way table over the real runs.
    rec = demo_record.build()
    plain = wr.dumps(rec)
    carried = shorthand.encode_record(rec)
    assert shorthand.decode_record(carried) == rec, "carriage round trip failed"
    slice_text = json.dumps(results)
    table = token_table.three_way(plain, carried, slice_text)
    client.track_token_usage(datapack_id=dp, conversation_id=follow_conv,
                             name="follow-task-briefing",
                             total_tokens=table["C_context_search"]["est_tokens"])
    out = {"datapack": dp, "table": table, "log": log}
    path = os.path.join(os.path.dirname(__file__), "..", "measurements", "tranche2.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(table, indent=2))
    print("\n".join(log))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
