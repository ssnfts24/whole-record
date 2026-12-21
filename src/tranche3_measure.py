"""Tranche 3 — the token table's C arm, re-measured three ways.

Tranche 2 measured arm C as the whole JSON body of one
``context_search`` call (all three source buckets, trace and metadata
bulk included): 4,758 chars / 1,522 est. tokens — the search arm LOST
to paste-the-record (746). That measure stands in
``measurements/tranche2.json`` and is not edited.

This script re-runs the same cold follow query and counts arm C three
ways, so the entry can claim the honest one and show its working:

  C1  the whole body, all sources (the Tranche 2 method, re-run)
  C2  the whole body, narrowed at the call: force_source="memory"
      (Meko's documented narrowing — one source searched, one bucket
      returned)
  C3  the found rows only: the memory entries in C2's bucket whose
      text carries the decision — the payload an agent must actually
      read in order to act

Arms A (paste plain) and B (paste shorthand-carried) are recomputed
the same day with the same counter (``token_table.count_tokens``), so
every number in the printed table shares one method and one date.

Usage:
  python3 src/tranche3_measure.py            # writes measurements/tranche3.json
"""

from __future__ import annotations

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

import demo_record  # noqa: E402
import shorthand  # noqa: E402
import whole_record as wr  # noqa: E402
import token_table  # noqa: E402
from meko_client import MekoClient  # noqa: E402
from proof_roundtrip import pick_datapack, AGENT_B  # noqa: E402

QUERY = "garden planner home screen what shows first day or menu"
DECISION_MARK = "day first"


def _rows_with_decision(bucket) -> list:
    """Pull the decision-bearing rows out of a search bucket, whatever
    shape the bucket carries (list of dicts, or a dict of lists)."""
    rows = []

    def walk(node):
        if isinstance(node, dict):
            text = node.get("text") or node.get("content") or node.get("memory") or ""
            if isinstance(text, str) and DECISION_MARK in text:
                rows.append(node)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(bucket)
    return rows


def main() -> int:
    client = MekoClient()
    dp = pick_datapack(client)
    conv = client.conversation_create(
        datapack_id=dp, agent_id=AGENT_B,
        session_id=f"t3-measure-{int(time.time())}",
        title="Tranche 3: C arm re-measured")
    cid = conv.get("conversation_id") or conv.get("id")

    full = client.context_search(datapack_id=dp, agent_id=AGENT_B,
                                 conversation_id=cid, query=QUERY)
    narrowed = client.context_search(datapack_id=dp, agent_id=AGENT_B,
                                     conversation_id=cid, query=QUERY,
                                     force_source="memory")
    assert DECISION_MARK in json.dumps(narrowed), \
        "narrowed search did not find the decision — measure would be void"

    rows = _rows_with_decision(narrowed)
    assert rows, "no decision-bearing row in the narrowed bucket"

    rec = demo_record.build()
    plain = wr.dumps(rec)
    carried = shorthand.encode_record(rec)
    assert shorthand.decode_record(carried) == rec

    def arm(text: str) -> dict:
        return {"chars": len(text), "est_tokens": token_table.count_tokens(text)}

    table = {
        "A_paste_plain": arm(plain),
        "B_paste_shorthand": arm(carried),
        "C1_search_all_sources_whole_body": arm(json.dumps(full)),
        "C2_search_memory_only_whole_body": arm(json.dumps(narrowed)),
        "C3_search_memory_only_found_rows": arm(json.dumps(rows)),
    }
    base = table["A_paste_plain"]["est_tokens"] or 1
    for row in table.values():
        row["vs_paste_plain"] = round(base / row["est_tokens"], 2) if row["est_tokens"] else None

    out = {
        "datapack": dp,
        "query": QUERY,
        "method": ("one counter (token_table.count_tokens) for every arm; "
                   "C1 = Tranche 2's method re-run; C2 = force_source='memory' "
                   "whole body; C3 = decision-bearing rows of C2 only"),
        "tranche2_C_for_reference": {"chars": 4758, "est_tokens": 1522,
                                     "vs_paste_plain": 0.49},
        "table": table,
    }
    path = os.path.join(os.path.dirname(__file__), "..", "measurements", "tranche3.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(table, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
