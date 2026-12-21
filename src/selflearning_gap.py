"""Tranche 3 — one self-learning gap, named, closed, and proven.

Meko scores every ``context_search`` for relevance and keeps the
shortfalls as to-dos (``add_context``, ``clarify_prompts``,
``refresh_sources``, ``check_source_errors``). This script:

  1. reads ``selflearning_status`` for the entry's datapack,
  2. takes the first open to-do and lists its shortfall searches,
  3. closes ONE gap by the to-do's own kind — for ``add_context`` it
     stores a memory carrying the missing context the top shortfall
     search was reaching for (written from the entry's seed ground,
     never invented facts about the world); for other kinds it stops
     and reports, because their cures are a person's judgement, not a
     script's,
  4. replays the shortfall search with ``selflearning_verify`` and
     records the before/after outcome.

Everything it does is written to ``measurements/selflearning.json``.
Nothing here promotes: any memory it adds is a private candidate in
Agent A's namespace, behind the keeper's gate like every learning.

Usage:
  python3 src/selflearning_gap.py [--close]   # without --close it only reads
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

from meko_client import MekoClient  # noqa: E402
from proof_roundtrip import pick_datapack, AGENT_A  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--close", action="store_true",
                    help="actually close the first add_context gap")
    args = ap.parse_args()

    client = MekoClient()
    dp = pick_datapack(client)
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_A,
        session_id=f"t3-selflearn-{int(time.time())}",
        title="Tranche 3: self-learning gap")
    cid = conv.get("conversation_id") or conv.get("id")

    status = client.selflearning_status(datapack_id=dp, conversation_id=cid)
    out: dict = {"datapack": dp, "status": status}

    todos = (status.get("todos") or status.get("to_dos")
             or status.get("open_todos") or [])
    if not todos:
        out["verdict"] = "no open to-dos stand on this datapack"
        _write(out)
        print(json.dumps(out, indent=2))
        return 0

    # The live status list leads with setup to-dos already done; the
    # first OPEN one (state "todo") is the gap to work. Live to-dos
    # carry their step kind in "id" (add_context, clarify_prompts, …).
    todo = next((t for t in todos if t.get("state") == "todo"), todos[0])
    todo_id = todo.get("id") or todo.get("todo_id")
    _STEPS = ("add_context", "clarify_prompts", "refresh_sources",
              "check_source_errors")
    kind = (todo.get("kind") or todo.get("type")
            or (todo_id if todo_id in _STEPS else "unknown"))
    out["todo"] = {"id": todo_id, "kind": kind}

    shortfalls = client.selflearning_shortfalls(
        datapack_id=dp, todo_id=todo_id, conversation_id=cid)
    out["shortfalls"] = shortfalls
    searches = (shortfalls.get("searches") or shortfalls.get("results")
                or shortfalls.get("items") or [])
    if not searches:
        out["verdict"] = "to-do stands but names no shortfall search to close"
        _write(out)
        print(json.dumps(out, indent=2))
        return 0

    top = searches[0]
    query = top.get("query") or top.get("text") or ""
    log_id = top.get("log_id") or top.get("id")
    out["gap"] = {"query": query, "log_id": log_id}

    if not args.close:
        out["verdict"] = "read-only: re-run with --close to close this gap"
        _write(out)
        print(json.dumps(out, indent=2))
        return 0

    if kind != "add_context":
        out["verdict"] = (f"gap kind is {kind!r}, not add_context — its cure "
                          "is a keeper's judgement; named, not automated")
        _write(out)
        print(json.dumps(out, indent=2))
        return 0

    # The close: a memory that carries the context the search reached
    # for, tying the garden ground to the day-first decision's shelf —
    # drawn from the entry's own seed ground (seed_ground.py), stated
    # as the project's standing context, nothing invented beyond it.
    import seed_ground
    context_text = (
        "Project context for the market-garden planner: the garden's "
        "work is organised day-first — the day page is the home screen "
        "and the first thing shown. Standing ground: "
        + " ".join(text for _section, text in seed_ground.PROJECT_FACTS[:3])
    )
    added = client.memory_add(
        datapack_id=dp, agent_id=AGENT_A, text=context_text,
        conversation_id=cid,
        metadata={"shelf": "shelf:project", "section": "identity",
                  "origin": "selflearning-close", "status": "candidate"})
    out["context_memory_reply"] = added

    verify = client.selflearning_verify(datapack_id=dp, log_id=log_id,
                                        conversation_id=cid)
    out["verify"] = verify
    out["verdict"] = f"verify outcome: {verify.get('outcome', 'see verify body')}"
    _write(out)
    print(json.dumps(out, indent=2))
    return 0


def _write(out: dict) -> None:
    path = os.path.join(os.path.dirname(__file__), "..", "measurements",
                        "selflearning.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2)


if __name__ == "__main__":
    raise SystemExit(main())
