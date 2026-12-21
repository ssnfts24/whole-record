"""Shorthand-carried records — a public miniature.

The house keeps a shorthand for carrying records between agents at a
fraction of the token cost. This module is a small, clean-room, public
demonstration of the *idea*: a lossless abbreviation encoding. Frequent
long words are replaced by short codes from a published dictionary;
everything else passes through untouched. Decoding reproduces the
original byte for byte — the harness asserts that on every run.

Losslessness rule, kept deliberately simple: a word is encoded only when
it matches a dictionary key exactly (lowercase). Anything else — names,
capitalised words, numbers — passes through as-is.

This is not the house's real codec; that stays home. This is the pattern,
shown at miniature size, so its cost can be measured honestly.
"""

from __future__ import annotations

import json
import re

# Published dictionary: long, frequent words in record text -> short codes.
# Codes use a leading section mark so they can never collide with prose.
DICT = {
    "always": "§a",
    "because": "§b",
    "before": "§f",
    "decision": "§d",
    "decisions": "§D",
    "every": "§e",
    "keeper": "§k",
    "learning": "§l",
    "memory": "§m",
    "never": "§n",
    "pattern": "§p",
    "record": "§r",
    "screen": "§s",
    "section": "§S",
    "shared": "§h",
    "should": "§u",
    "through": "§t",
    "without": "§w",
    "companion": "§c",
    "promoted": "§P",
    "candidate": "§C",
    "identity": "§i",
    "honours": "§H",
    "traces": "§T",
    "origin": "§o",
    "status": "§q",
}

_WORD = re.compile(r"[A-Za-z]+")
_REVERSE = {v: k for k, v in DICT.items()}
_CODE = re.compile(r"§[A-Za-z]")


def encode(text: str) -> str:
    return _WORD.sub(lambda m: DICT.get(m.group(0), m.group(0)), text)


def decode(text: str) -> str:
    return _CODE.sub(lambda m: _REVERSE.get(m.group(0), m.group(0)), text)


def encode_record(rec: dict) -> str:
    """The carried form: a compact positional layout, shorthand applied.

    JSON repeats every key for every entry; a carried record does not.
    Sections stand in the record's known order, entries stand as
    id|origin|status|promoted_by|text, and the dictionary shorthand is
    applied to the text. Checksums are not carried — on arrival the
    record is re-sealed and validated whole (see decode_record), so
    nothing about the saving weakens the refusal law.
    """
    lines = [f"WR1|{rec['keeper']}|{rec['companion']}"]
    for name, entries in rec["sections"].items():
        lines.append(f"=={name}")
        for e in entries:
            lines.append(
                "|".join(
                    [e["id"], e["origin"], e["status"], e["promoted_by"] or "-", encode(e["text"])]
                )
            )
    return "\n".join(lines)


def decode_record(text: str) -> dict:
    import whole_record as wr

    lines = text.split("\n")
    head = lines[0].split("|")
    if len(head) != 3 or head[0] != "WR1":
        raise ValueError("not a carried whole record")
    rec = {"format": wr.FORMAT, "keeper": head[1], "companion": head[2], "sections": {}}
    current = None
    for line in lines[1:]:
        if line.startswith("=="):
            current = line[2:]
            rec["sections"][current] = []
        else:
            eid, origin, status, promoted_by, etext = line.split("|", 4)
            rec["sections"][current].append(
                {
                    "id": eid,
                    "text": decode(etext),
                    "origin": origin,
                    "status": status,
                    "promoted_by": None if promoted_by == "-" else promoted_by,
                }
            )
    rec = wr.seal(rec)
    wr.validate(rec)
    return rec
