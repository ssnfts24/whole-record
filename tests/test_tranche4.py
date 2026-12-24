"""Offline tests for Tranche 4's instruments.

Run: python3 tests/test_tranche4.py
(or under pytest, where available.)

Covered:
  - the second client shares no code with the entry's adapter, and
    the second-client follow imports no entry module but
    second_client (the independence the cure claims is structural,
    not a promise);
  - the live merge's row mapping is pure and exact: only the batch
    rows are carried, under whichever key the server used, and the
    two sides union without loss.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import merge_live  # noqa: E402
import whole_record as wr  # noqa: E402

SRC = os.path.join(os.path.dirname(__file__), "..", "src")


def _source(name: str) -> str:
    with open(os.path.join(SRC, name)) as fh:
        return fh.read()


def _imports(source: str) -> list[str]:
    """The modules a file actually imports (prose mentions of another
    module's name are documentation, not code sharing)."""
    out = []
    for line in source.splitlines():
        line = line.strip()
        if line.startswith("import "):
            out.append(line.split()[1].split(".")[0])
        elif line.startswith("from "):
            out.append(line.split()[1].split(".")[0])
    return out


def test_second_client_is_independent():
    src = _source("second_client.py")
    assert "meko_client" not in _imports(src), \
        "second_client must not import the entry's adapter"
    assert "mcp" in _imports(src), \
        "second_client must speak through the official MCP SDK"
    follow_imports = _imports(_source("second_client_follow.py"))
    for forbidden in ("meko_client", "proof_roundtrip", "meko_layout",
                      "seed_ground", "whole_record"):
        assert forbidden not in follow_imports, \
            f"the follow must not import {forbidden}"
    assert "second_client" in follow_imports


def test_merge_row_mapping_and_union():
    import json as _json
    rows_a = [
        {"memory": merge_live.FACT_A, "id": "x1"},
        {"memory": "An unrelated seed fact.", "id": "x2"},
        {"text": "A row under the text key, not wanted.", "id": "x3"},
        # The live memory_get_all shape: text inside `data`, a
        # JSON-encoded string — and the other side's fact, riding in
        # the same datapack-wide pull, must not cross sides.
        {"data": _json.dumps(merge_live.FACT_A), "agent_id": "agent-a",
         "id": "x4"},
        {"data": _json.dumps(merge_live.FACT_B), "agent_id": "agent-b",
         "id": "x5"},
    ]
    rows_b = [{"content": merge_live.FACT_B, "id": "y1"}]
    a = merge_live.rows_to_record(rows_a, "Mara", "Pell", "agent-a",
                                  {merge_live.FACT_A})
    b = merge_live.rows_to_record(rows_b, "Mara", "Pell", "agent-b",
                                  {merge_live.FACT_B})
    assert [e["text"] for e in a["sections"]["decisions"]] == [merge_live.FACT_A]
    assert [e["text"] for e in b["sections"]["decisions"]] == [merge_live.FACT_B]
    merged = wr.union_merge(a, b)
    texts = sorted(e["text"] for e in merged["sections"]["decisions"])
    assert texts == sorted([merge_live.FACT_A, merge_live.FACT_B])
    wr.validate(merged)


def test_merge_facts_are_distinct_candidates():
    assert merge_live.FACT_A != merge_live.FACT_B
    for fact in (merge_live.FACT_A, merge_live.FACT_B):
        assert fact and "Pell" not in fact.split()[0]  # plain statements
        assert len(fact) > 20


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    for name, fn in tests:
        fn()
        print(f"  {name}: ok")
    print(f"tranche4 tests: {len(tests)} passed")
