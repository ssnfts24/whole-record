"""The measurement harness: three ways to brief an agent, counted honestly.

The same task — "build Pell's home screen" — briefed three ways:

  A. paste-the-record: the whole record, pasted into the prompt.
  B. shorthand-carried: the whole record, carried in the public shorthand
     miniature (src/shorthand.py), decoded on arrival.
  C. search: only the slice the task needs — the one standing decision
     about the home screen, plus the trace that proves who promoted it —
     as a context search over the shared view would return it.

Counts are ESTIMATED TOKENS from a transparent, reproducible counter
(a regex approximation of BPE tokenisation: word runs, numbers, and
single punctuation marks each count as one token). The counter is in
this file, the inputs are in this repo, and anyone can re-run it:
    python3 src/mites_measure.py
Only the numbers this script prints may be quoted for the entry.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import demo_record
import shorthand
import whole_record as wr

_TOKEN = re.compile(r"[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9]")


def est_tokens(text: str) -> int:
    return len(_TOKEN.findall(text))


def search_slice(rec: dict, needle: str) -> str:
    """The slice a context search returns for the home-screen task: the
    standing shared decision that matches, with its promotion trace."""
    view = wr.shared_view(rec)
    hits = [e for e in view["decisions"] if needle in e["text"]]
    traces = [t for t in view["traces"] if any(h["id"] in t["text"] for h in hits)]
    return json.dumps({"decisions": hits, "traces": traces}, indent=2, ensure_ascii=False)


def main() -> None:
    rec = demo_record.build()

    paste = wr.dumps(rec)
    carried = shorthand.encode_record(rec)
    assert shorthand.decode_record(carried) == rec, "shorthand must be lossless"
    sliced = search_slice(rec, "home screen")

    rows = [
        ("A. paste-the-record", paste),
        ("B. shorthand-carried", carried),
        ("C. search (task slice)", sliced),
    ]
    print(f"{'method':26} {'chars':>8} {'est. tokens':>12}")
    results = {}
    for name, text in rows:
        print(f"{name:26} {len(text):>8} {est_tokens(text):>12}")
        results[name] = {"chars": len(text), "est_tokens": est_tokens(text)}

    base = results["A. paste-the-record"]["est_tokens"]
    for name in ("B. shorthand-carried", "C. search (task slice)"):
        t = results[name]["est_tokens"]
        print(f"{name}: {t} vs paste {base}  ->  {base / t:.1f}x fewer est. tokens")

    out = Path(__file__).resolve().parent.parent / "measurements" / "tranche1.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
