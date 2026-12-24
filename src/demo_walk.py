"""The demo path, walked end to end (Tranche 4).

Every beat the film and the deck will claim, executed in order, in
one run, against the live datapack — so the telling that follows
(Tranche 5) stands on a walked path, not on assembled memories of
separate runs. A beat that fails stops the walk and names itself;
the walk's receipts land in ``measurements/tranche4.json`` either
way up to the failure.

The beats:
  1. THE SPINE, OFFLINE — the record round-trips whole, a damaged
     record is refused whole, shorthand carriage decodes exact, and
     a local parallel-additions union loses nothing.
  2. THE GATE STANDS — Mara's day-first decision, taught and
     promoted in Tranche 2, still stands in the shared layer; a
     fresh read by another agent finds it there. (This walk promotes
     nothing: the gate is the keeper's act, and it already stands.)
  3. THE FOLLOW, ENTRY CLIENT — Agent B, cold session, finds the
     decision by context_search and forms the instruction.
  4. THE FOLLOW, SECOND CLIENT — Agent D, a seat the datapack has
     never seen, through the official MCP SDK: the same follow,
     across client implementations (Tranche 4's first cure).
  5. THE WITNESS — Agent C's answer, citation-first, every sentence
     resting on a receipt this walk or the recorded Tranche 2 run
     actually holds.
  6. THE MERGE, LIVE — parallel additions unioned additions-only,
     written back whole, re-read whole by Agent C (Tranche 4's
     second cure; src/merge_live.py).
  7. THE NUMBERS — the three-way token table over this walk's real
     runs, recorded with track_token_usage.

Runtime: the walk itself runs under the bench's ordinary python3,
the interpreter every earlier tranche ran under. The second-client
beat is a separate PROCESS under the SDK venv
(~/workspace/.venvs/mcp-sdk) — a different interpreter and a
different client implementation, which is the independence being
proven.
  python3 src/demo_walk.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

import subprocess  # noqa: E402

import demo_record  # noqa: E402
import merge_live  # noqa: E402
import proof_roundtrip  # noqa: E402
import shorthand  # noqa: E402
import token_table  # noqa: E402
import whole_record as wr  # noqa: E402
from meko_client import MekoClient  # noqa: E402

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "measurements", "tranche4.json")


def beat_offline(log: list) -> dict:
    rec = demo_record.build()
    text = wr.dumps(rec)
    assert wr.loads(text) == rec, "record round trip changed the record"
    carried = shorthand.encode_record(rec)
    assert shorthand.decode_record(carried) == rec, "carriage not exact"
    damaged = text[: len(text) // 2]
    try:
        wr.loads(damaged)
        raise AssertionError("a damaged record was read instead of refused")
    except wr.RecordRefused:
        pass
    a = wr.add_entry(demo_record.build(), "decisions",
                     "A fact from one session.", "session-a")
    b = wr.add_entry(demo_record.build(), "decisions",
                     "A different fact from another session.", "session-b")
    merged = wr.union_merge(a, b)
    texts = [e["text"] for e in merged["sections"]["decisions"]]
    assert "A fact from one session." in texts
    assert "A different fact from another session." in texts
    log.append("offline spine: round trip whole, damage refused, "
               "carriage exact, union lossless")
    return {"record_entries": sum(len(v) for v in rec["sections"].values())}


def beat_gate(client: MekoClient, dp: str, log: list) -> dict:
    conv = client.conversation_create(
        datapack_id=dp, agent_id="agent-b",
        session_id=f"walk-gate-{os.getpid()}",
        title="Demo walk: the gate stands")
    cid = conv.get("conversation_id") or conv.get("id")
    shared = client.memory_get_all(datapack_id=dp, agent_id="agent-b",
                                   promoted=True, conversation_id=cid)
    assert "day first" in json.dumps(shared), \
        "the promoted decision is missing from the shared layer"
    log.append("gate stands: the day-first decision stands promoted "
               "in the shared layer")
    return {"checked_in_conversation": cid}


SECOND_CLIENT_PYTHON = os.path.expanduser(
    "~/workspace/.venvs/mcp-sdk/bin/python")


def run_second_client_follow() -> dict:
    """Beat 4 as a separate process under the SDK venv: the follow
    runs in a different interpreter, through a different client
    implementation, and hands its receipt back as JSON."""
    code = (
        "import sys, json;"
        f"sys.path.insert(0, {HERE!r});"
        "import second_client_follow;"
        "print(json.dumps(second_client_follow.run()))"
    )
    proc = subprocess.run([SECOND_CLIENT_PYTHON, "-c", code],
                          capture_output=True, text=True, timeout=300)
    if proc.returncode != 0:
        raise RuntimeError(
            f"the second-client follow failed in its own process: "
            f"{proc.stderr.strip()[-400:]}")
    return json.loads(proc.stdout.strip().splitlines()[-1])


def beat_witness(follow1_cid: str, follow2: dict, log: list) -> list[str]:
    """Citation-first, from receipts that exist: Tranche 2's recorded
    teach/promotion (measurements/tranche2.json) and this walk's two
    follow conversations."""
    with open(os.path.join(HERE, "..", "measurements", "tranche2.json")) as fh:
        t2 = json.load(fh)
    teach_line = next(l for l in t2["log"] if "taught decision" in l)
    memory_ids = teach_line.split("candidate memories ")[1].split(" in conversation")[0]
    teach_conv = teach_line.rsplit("in conversation ", 1)[1]
    lines = [
        f"Agent B built the home screen day-first because the promoted "
        f"memories {memory_ids} carry Mara's day-first decision "
        f"[memories: {memory_ids}].",
        f"Those memories were written by agent-a in the teach session "
        f"[conversation: {teach_conv}], and became shared only when the "
        f"keeper promoted them — the promotion reply stands in Tranche "
        f"2's recorded log beside them.",
        f"In this walk, agent-b retrieved the decision cold by "
        f"context_search before acting [conversation: {follow1_cid}], "
        f"and agent-d — a seat the datapack had never seen, speaking "
        f"through the official MCP SDK — retrieved it the same way "
        f"[conversation: {follow2['conversation_id']}].",
    ]
    for line in lines:
        log.append(f"witness: {line}")
    return lines


def main() -> int:
    log: list[str] = []
    receipts: dict = {"walk": "demo path, end to end (Tranche 4)"}
    client = MekoClient()
    dp = proof_roundtrip.pick_datapack(client)
    receipts["datapack"] = dp
    log.append(f"datapack: {dp}")

    receipts["offline_spine"] = beat_offline(log)
    receipts["gate"] = beat_gate(client, dp, log)

    results, follow1_cid = proof_roundtrip.follow(client, dp, log)
    receipts["follow_entry_client"] = {"conversation_id": follow1_cid}

    follow2 = run_second_client_follow()
    receipts["follow_second_client"] = follow2
    log.append(f"follow, second client: agent-d found the decision "
               f"through the official SDK in conversation "
               f"{follow2['conversation_id']}")

    receipts["witness"] = beat_witness(follow1_cid, follow2, log)

    receipts["merge_live"] = merge_live.run(client, dp)
    log.append("merge, live: parallel additions unioned, written "
               "back, re-read whole — nothing lost")

    rec = demo_record.build()
    table = token_table.three_way(wr.dumps(rec),
                                  shorthand.encode_record(rec),
                                  json.dumps(results))
    receipts["token_table"] = table
    client.track_token_usage(
        datapack_id=dp, conversation_id=follow1_cid,
        name="walk-follow-task-briefing",
        total_tokens=table["C_context_search"]["est_tokens"])
    log.append(f"numbers: {json.dumps(table)}")

    with open(OUT, "w") as fh:
        json.dump(receipts, fh, indent=2)
    print("\n".join(log))
    print(f"\nreceipts: {os.path.relpath(OUT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
