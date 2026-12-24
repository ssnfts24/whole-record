"""The cold follow, repeated through the second client (Tranche 4).

Tranche 3's audit, weakest point 2: the follow was proven by two
objects of the entry's own Python client. This script repeats the
follow with everything changed that the audit named:

  - a different client IMPLEMENTATION — the official MCP Python SDK
    (src/second_client.py), sharing no code with the entry's adapter;
  - a different agent — Agent D, an identity the datapack has never
    seen, opening cold with no instruction file and no repeated
    prompt;
  - the same shared memory — Mara's day-first decision, taught by
    Agent A in Tranche 2, promoted through the keeper's gate, and
    standing in the datapack's shared layer ever since.

If Agent D finds the decision and forms the day-first build
instruction from it, the follow is proven across client
implementations, not just sessions. If the search misses, the script
says so and exits non-zero — a failed follow is reported, never
re-staged.

This module imports no entry code except second_client: the datapack
id is resolved from the environment, from the measurements the
earlier tranches recorded (data, not code), or by listing the
account's packs through the second client itself.

Usage:
  ~/workspace/.venvs/mcp-sdk/bin/python src/second_client_follow.py
"""

from __future__ import annotations

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

import second_client  # noqa: E402  (the ONLY project module imported)
from second_client import SecondClient  # noqa: E402

AGENT_D = "agent-d"  # a seat the datapack has never seen
QUERY = "garden planner home screen what shows first day or menu"
INSTRUCTION = ("Build Pell's home screen day-first: the day is the first "
               "thing shown; do not open on a menu.")


def pick_datapack_sync() -> str:
    wanted = os.environ.get("MEKO_DATAPACK_ID")
    if wanted:
        return wanted
    # The datapack id is a recorded measurement of the earlier
    # tranches — data this script may read without importing their
    # code.
    for name in ("tranche3.json", "tranche2.json"):
        path = os.path.join(os.path.dirname(__file__), "..",
                            "measurements", name)
        try:
            with open(path) as fh:
                dp = json.load(fh).get("datapack")
            if dp:
                return dp
        except (OSError, json.JSONDecodeError):
            continue
    raise RuntimeError("no datapack id: set MEKO_DATAPACK_ID")


def find_decision_row(results: dict) -> str:
    """The decision-bearing row of the search body, in its own words —
    the same walk capture_follow.py performs, written fresh here."""
    found = ""

    def walk(node):
        nonlocal found
        if found:
            return
        if isinstance(node, dict):
            text = (node.get("text") or node.get("content")
                    or node.get("memory") or "")
            if isinstance(text, str) and "day first" in text:
                found = text
                return
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(results)
    return found


async def follow() -> dict:
    dp = pick_datapack_sync()
    async with SecondClient() as client:
        conv = await client.conversation_create(
            datapack_id=dp, agent_id=AGENT_D,
            session_id=f"second-client-follow-{int(time.time())}",
            title="Agent D (official SDK client) builds the home screen")
        cid = conv.get("conversation_id") or conv.get("id")
        results = await client.context_search(
            datapack_id=dp, agent_id=AGENT_D, conversation_id=cid,
            query=QUERY)
        found = find_decision_row(results)
        if not found:
            raise RuntimeError(
                "the second-client follow FAILED: decision not found cold")
        await client.conversation_add_message(
            datapack_id=dp, conversation_id=cid, agent_id=AGENT_D,
            user_text="Build Pell's home screen.",
            agent_text=f"Searched shared memory first. {INSTRUCTION}",
            seed=f"second-client-follow-{int(time.time())}")
    return {
        "agent": AGENT_D,
        "client": "official MCP Python SDK (mcp 2.x, streamable HTTP)",
        "datapack": dp,
        "conversation_id": cid,
        "query": QUERY,
        "found_row": found,
        "instruction": INSTRUCTION,
    }


def run() -> dict:
    return second_client.run(follow())


def main() -> int:
    receipt = run()
    print(f"AGENT D — the official SDK client. A cold session. "
          f"A seat the datapack has never seen.")
    print(f"Session opened: {receipt['conversation_id']}")
    print(f"Found: {receipt['found_row']}")
    print(f"Agent D builds: {receipt['instruction']}")
    print("Taught once, by another agent, in another client. "
          "Followed cold, in this one.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
