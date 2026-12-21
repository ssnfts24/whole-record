"""The three-way token table (entry design v2, section V2).

Same feature task, three ways of briefing the agent:
  A. paste the plain record into the prompt
  B. paste the record carried in shorthand (decoded by the receiver)
  C. context_search pulling only the slice the task needs

Counting method, stated so anyone can reproduce it: estimated tokens
are the count of regex matches of ``\\w+|[^\\w\\s]`` over the text —
word runs plus individual punctuation marks. It is an estimator, not
a tokenizer; the same counter is applied to all three arms, so the
comparison is honest even where the absolute numbers are approximate.
Whatever the numbers come out as, they print — if shorthand loses on
the entry's small payloads, the table shows the loss.
"""

from __future__ import annotations

import re

_TOKEN = re.compile(r"\w+|[^\w\s]")


def count_tokens(text: str) -> int:
    return len(_TOKEN.findall(text))


def three_way(plain_record: str, carried_record: str, search_slice: str) -> dict:
    arms = {
        "A_paste_plain": plain_record,
        "B_paste_shorthand": carried_record,
        "C_context_search": search_slice,
    }
    table = {}
    for name, text in arms.items():
        table[name] = {"chars": len(text), "est_tokens": count_tokens(text)}
    base = table["A_paste_plain"]["est_tokens"] or 1
    for name, row in table.items():
        row["vs_paste_plain"] = round(base / row["est_tokens"], 2) if row["est_tokens"] else None
    return table
